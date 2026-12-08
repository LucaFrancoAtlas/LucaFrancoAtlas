"""Finite exhaustive checks; reference uses raw event positions, not combine."""
import itertools as it, random, json, time, sys, platform, argparse, bisect
from pathlib import Path
import trace_algebra as a
import prior_kernel as prior

def require(ok,msg):
    if not ok:raise AssertionError(msg)

def reference(w,k):
    e=[i for i,x in enumerate(w) if x==69]; p=[i for i,x in enumerate(w) if x==80];s=[i for i,x in enumerate(w) if x==83]
    n=len(e)
    if n>k:return (-1,0,0,False)
    prep=2 if e and (not p or e[0]<p[0]) else int(bool(p))
    stop=2 if s and e and s[0]<e[-1] else int(bool(s))
    if n==k and stop==1:stop=0
    return n,prep,stop,67 in w

def raw_answer(w,r):
    lo,hi,p,s=r;n=w.count(b'E');f=w.find(b'E');l=w.rfind(b'E');prep=w.find(b'P');stop=w.find(b'S');c=b'C' in w
    if n>hi or (p and n and (prep<0 or f<prep)) or (s and n and stop>=0 and l>stop) or (c and n<lo):return 'VIOLATION'
    return 'VERIFIED' if c else 'UNKNOWN'

def reps(k):
    words=[b'E'*(k+1)]
    for p,s,c in it.product((b'',b'P'),(b'',b'S'),(b'',b'C')):words.append(p+s+c)
    for n in range(1,k+1):
        for p,s,c in it.product((b'',b'P'),range(3 if n<k else 2),(b'',b'C')):
            # s=0 absent, s=1 before effects, s=2 after effects
            words.append(p+(b'S' if s==1 else b'')+b'E'*n+(b'S' if s==2 else b'')+c)
    return {reference(w,k):w for w in words}

def mathematical():
    rows=[]
    for k in (1,2,4,8,16,31,64):
        rp=reps(k);ss=list(rp);rs=a.rules(k);codec=a.Codec(k)
        require(set(ss)==set(a.states(k)) and len(ss)==12*k+5,'reachable classes')
        outputs={x:tuple(raw_answer(w,r) for r in rs) for x,w in rp.items()}
        require(len(set(outputs.values()))==8*k+3,'query classes')
        # Distinguishing basis suffices: singleton count and individual flags, plus E suffix.
        basis=[(0,j,False,False) for j in range(k+1)]+[(0,k,True,False),(0,k,False,True)]
        keys={x:tuple(raw_answer(w+s,r) for s in (b'',b'E') for r in basis) for x,w in rp.items()}
        require(len(set(keys.values()))==len(ss),'distinguishability')
        for x,w in rp.items():
            require(a.summarize(w,k)==x and prior.fold(w.decode(),k)==x,'prior compatibility')
            require(codec.decode(codec.encode(x))==x,'codec')
            require(tuple(a.answer(x,r,k) for r in rs)==outputs[x],'contracts')
            require(a.combine(a.IDENTITY,x,k)==a.combine(x,a.IDENTITY,k)==x,'identity')
        for x,y in it.product(ss,repeat=2):
            require(a.combine(x,y,k)==reference(rp[x]+rp[y],k),'pair product')
        # Associativity independently follows from pair products + representative congruence;
        # additionally enumerate triples for smaller K and sample the rest.
        rng=random.Random(920+k)
        triples=it.product(ss,repeat=3) if k<=4 else (tuple(rng.choices(ss,k=3)) for _ in range(20000))
        ntrip=0
        for x,y,z in triples:
            require(a.combine(a.combine(x,y,k),z,k)==a.combine(x,a.combine(y,z,k),k),'associativity');ntrip+=1
        rows.append(dict(K=k,states=len(ss),final_classes=len(set(outputs.values())),rules=len(rs),pair_products=len(ss)**2,distinguishable_pairs=len(ss)*(len(ss)-1)//2,associativity_checks=ntrip,all_rule_answers=len(ss)*len(rs)))
    return rows

def contexts():
    rng=random.Random(8227);count=0
    for k in (1,4,31,64):
        for _ in range(2000):
            words=[bytes(rng.choices(a.ALPHABET,k=rng.randrange(80))) for _ in range(3)]
            x,y,z=map(lambda w:reference(w,k),words)
            require(a.combine(a.combine(x,y,k),z,k)==reference(b''.join(words),k),'raw context')
            count+=1
    return count

def edits():
    rng=random.Random(218);checks=0
    for k in (1,4,31):
        for n in (0,1,7,31,64,257,1000):
            for block in (1,7,32,256):
                w=bytearray(rng.choices(a.ALPHABET,k=n));idx=a.TraceIndex(bytes(w),k,block)
                for _ in range(60):
                    if n:
                        j=rng.randrange(n);e=bytes([rng.choice(a.ALPHABET)]);w[j]=e[0];idx.update(j,e)
                    require(idx.summary()==reference(w,k),'edit');checks+=1
                    lo=rng.randrange(n+1);hi=rng.randrange(lo,n+1)
                    require(idx.interval(lo,hi)==reference(w[lo:hi],k),'interval');checks+=1
    return checks

def raw_scan_baseline(w,k):
    # Native byte operations, not a deliberately slow Python event loop.
    return a.scan(w,k)

class Positions:
    """Independent sorted-position index: equally incremental on point edits."""
    def __init__(self,w,k):
        self.data=bytearray(w);self.k=k;self.pos={x:[] for x in b'PESC'}
        for i,x in enumerate(w):
            if x in self.pos:self.pos[x].append(i)
    def update(self,i,e):
        old=self.data[i];new=e[0]
        if old==new:return
        if old in self.pos:
            v=self.pos[old];v.pop(bisect.bisect_left(v,i))
        if new in self.pos:bisect.insort(self.pos[new],i)
        self.data[i]=new
    def summary(self):
        e=self.pos[69];p=self.pos[80];s=self.pos[83];c=self.pos[67];n=len(e)
        if n>self.k:return a.OVER
        prep=2 if e and (not p or e[0]<p[0]) else int(bool(p))
        stop=2 if e and s and s[0]<e[-1] else int(bool(s))
        return n,prep,0 if n==self.k and stop==1 else stop,bool(c)

def benchmark(full):
    rows=[]
    for n in ((10000,100000,1000000) if full else (10000,)):
        for shape in ('sparse','dense'):
            for rep in range(3):
                rng=random.Random(667+n+rep);w=bytearray(b'N'*n)
                if shape=='dense':w=bytearray(rng.choices(a.ALPHABET,k=n))
                else:
                    for i in rng.sample(range(n),min(n,32)):w[i]=rng.choice(a.ALPHABET)
                changes=[(rng.randrange(n),bytes([rng.choice(a.ALPHABET)])) for _ in range(100 if full else 30)]
                raw=bytearray(w);start=time.perf_counter_ns();expected=[]
                for i,e in changes:raw[i]=e[0];expected.append(raw_scan_baseline(raw,31))
                raw_ms=(time.perf_counter_ns()-start)/1e6
                start=time.perf_counter_ns();idx=a.TraceIndex(bytes(w),31);build_ms=(time.perf_counter_ns()-start)/1e6
                start=time.perf_counter_ns();got=[]
                for i,e in changes:idx.update(i,e);got.append(idx.summary())
                tree_ms=(time.perf_counter_ns()-start)/1e6
                require(got==expected,'benchmark mismatch')
                start=time.perf_counter_ns();pos=Positions(w,31);pos_build=(time.perf_counter_ns()-start)/1e6
                start=time.perf_counter_ns();got2=[]
                for i,e in changes:pos.update(i,e);got2.append(pos.summary())
                pos_ms=(time.perf_counter_ns()-start)/1e6
                require(got2==expected,'positions benchmark mismatch')
                rows.append(dict(n=n,shape=shape,rep=rep,edits=len(changes),native_rescan_ms=raw_ms,index_build_ms=build_ms,index_edit_query_ms=tree_ms,index_total_ms=build_ms+tree_ms,positions_build_ms=pos_build,positions_edit_query_ms=pos_ms,positions_total_ms=pos_build+pos_ms))
    return rows

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',default='RESULTS.json');p.add_argument('--quick',action='store_true');args=p.parse_args();start=time.perf_counter();r={'scope':'synthetic finite words; no real MCP or security claim','python':sys.version,'platform':platform.platform(),'mode':'quick' if args.quick else 'full'}
    try:
        r['math']=mathematical();r['raw_context_checks']=contexts();r['edit_interval_checks']=edits();r['benchmark']=benchmark(not args.quick);r['status']='PASS_LOCAL_MATH'
    except BaseException:
        import traceback
        r['status']='FAIL';r['error']=traceback.format_exc();raise
    finally:
        r['seconds']=time.perf_counter()-start;Path(args.out).write_text(json.dumps(r,indent=2),encoding='utf-8')
