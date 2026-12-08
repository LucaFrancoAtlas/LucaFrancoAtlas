"""Final bounded local mathematics and performance acceptance. No external systems."""
import argparse, bisect, itertools as it, json, platform, random, statistics, sys, time, traceback, hashlib
from pathlib import Path
import trace_algebra as a
import verify_math as old

def require(v,msg):
    if not v: raise AssertionError(msg)

def oracle(w,k):
    # Separate sequential semantic evaluator, no calls to the candidate.
    count=0; first=None; seen_stop=False; late=False; close=False
    for e in w:
        if e==80 and first is None: first=80
        elif e==69:
            count+=1
            if first is None: first=69
            late |= seen_stop
        elif e==83: seen_stop=True
        elif e==67: close=True
    if count>k:return (-1,0,0,False)
    return (count,0 if first is None else 1 if first==80 else 2,2 if late else int(seen_stop and count<k),close)

def exact_algebra():
    rows=[]
    for k in (1,2,4,8,16,31,64):
        reps=old.reps(k); states=list(reps); ids={x:i for i,x in enumerate(states)}; n=len(states)
        require(n==12*k+5 and set(states)==set(a.states(k)), 'state set')
        for x,w in reps.items():require(oracle(w,k)==x,'representative')
        # Multiplication table checked against independent word semantics.
        tab=[ [ids[a.combine(x,y,k)] for y in states] for x in states ]
        for i,x in enumerate(states):
            for j,y in enumerate(states):
                require(states[tab[i][j]]==oracle(reps[x]+reps[y],k),'product')
        identity=ids[a.IDENTITY]; gens=[ids[oracle(bytes([e]),k)] for e in b'PESCN']
        for i in range(n):require(tab[identity][i]==i==tab[i][identity],'identity')
        # All states reachable via right multiplication by alphabet generators.
        reached={identity}; todo=[identity]
        for i in todo:
            for g in gens:
                j=tab[i][g]
                if j not in reached: reached.add(j);todo.append(j)
        require(len(reached)==n,'generation')
        # Exact certificate of associativity for ALL triples, by induction on a
        # generator word representing z. Not a sampled triple test.
        checks=0
        for i,ri in enumerate(tab):
            for j, rj in enumerate(tab):
                rij=tab[ri[j]]
                for g in gens:
                    require(rij[g]==ri[rj[g]],'generator associativity'); checks+=1
        # Suffices to separate every state with existing output or append E.
        basis=[(0,j,False,False) for j in range(k+1)]+[(0,k,True,False),(0,k,False,True)]
        keys=[tuple(old.raw_answer(w+s,r) for s in (b'',b'E') for r in basis) for w in reps.values()]
        require(len(set(keys))==n,'minimality')
        rows.append(dict(K=k,states=n,products=n*n,generator_associativity_checks=checks,triples_covered_by_induction=n**3,distinguishable_pairs=n*(n-1)//2))
        print('Algebra K=',k,'PASS',flush=True)
    return rows

def correctness():
    rng=random.Random(826061); count=0; nonover=0
    for k in (1,4,31,64,127):
        for n in (0,1,7,31,255,256,257,1023,4097):
            for b in (1,7,64,256,1024):
                w=bytearray(rng.choices(b'PSCN',k=n))
                for j in rng.sample(range(n),min(n,k//2)):w[j]=69
                idx=a.TraceIndex(bytes(w),k,b)
                for _ in range(24):
                    if n:
                        j=rng.randrange(n);e=rng.choice(b'PESCN');w[j]=e;idx.update(j,bytes([e]))
                    expected=oracle(w,k);require(idx.summary()==expected,'full');count+=1;nonover+=expected!=a.OVER
                    l=rng.randrange(n+1);r=rng.randrange(l,n+1)
                    expected=oracle(w[l:r],k);require(idx.interval(l,r)==expected,'range');count+=1;nonover+=expected!=a.OVER
    # Exhaustive short raw words and every split, independent reference.
    split=0
    for k in (1,2,4):
        for length in range(7):
            for t in it.product(b'PESCN',repeat=length):
                w=bytes(t); expected=oracle(w,k)
                require(a.summarize(w,k)==expected,'scan')
                for j in range(length+1):
                    require(a.combine(a.scan(w[:j],k),a.scan(w[j:],k),k)==expected,'split');split+=1
    return dict(edit_and_range=count,nonoverflow_checks=nonover,raw_split_checks=split)

class PositionIndex:
    def __init__(self,w,k):
        self.k=k;self.data=bytearray(w);self.pos={e:[] for e in b'PESC'}
        for i,e in enumerate(w):
            if e in self.pos:self.pos[e].append(i)
    def update(self,i,e):
        e=e[0];prev=self.data[i]
        if prev==e:return
        if prev in self.pos:
            p=self.pos[prev];p.pop(bisect.bisect_left(p,i))
        if e in self.pos:bisect.insort(self.pos[e],i)
        self.data[i]=e
    def interval(self,l,r):
        p=self.pos; e=p[69];i=bisect.bisect_left(e,l);j=bisect.bisect_left(e,r);n=j-i
        if n>self.k:return a.OVER
        def first(x):
            v=p[x];z=bisect.bisect_left(v,l);return v[z] if z<len(v) and v[z]<r else None
        prep=first(80);stop=first(83);close=first(67) is not None
        early=n>0 and (prep is None or e[i]<prep)
        late=n>0 and stop is not None and stop<e[j-1]
        return n,2 if early else int(prep is not None),2 if late else int(stop is not None and n<self.k),close

class Rescan:
    def __init__(self,w,k):self.data=bytearray(w);self.k=k
    def update(self,i,e):self.data[i]=e[0]
    def interval(self,l,r):
        w=self.data;k=self.k;n=w.count(b'E',l,r)
        if n>k:return a.OVER
        p=w.find(b'P',l,r);e=w.find(b'E',l,r);s=w.find(b'S',l,r)
        prep=2 if n and (p<0 or e<p) else int(p>=0)
        late=s>=0 and w.rfind(b'E',l,r)>s
        return n,prep,2 if late else int(s>=0 and n<k),w.find(b'C',l,r)>=0

class GenericTree:
    # Independent uncapped sufficient-statistics block tree. Strong comparison:
    # native bytes scanning, same block size, same asymptotic update complexity.
    ID=(0,0,False,False,False)
    def __init__(self,w,k,b=256):
        self.k=k;self.b=b;self.data=bytearray(w);self.size=1
        while self.size<(len(w)+b-1)//b:self.size*=2
        self.t=[self.ID]*(2*self.size)
        for i in range((len(w)+b-1)//b):self.t[self.size+i]=self.leaf(w[i*b:(i+1)*b])
        for i in range(self.size-1,0,-1):self.t[i]=self.join(self.t[2*i],self.t[2*i+1])
    @staticmethod
    def leaf(w):
        n=w.count(b'E');p=w.find(b'P');e=w.find(b'E');s=w.find(b'S')
        first=2 if e>=0 and (p<0 or e<p) else int(p>=0)
        return n,first,s>=0,s>=0 and w.rfind(b'E')>s,b'C' in w
    @staticmethod
    def join(x,y):
        n,p,s,v,c=x;m,q,t,z,d=y
        return n+m,p or q,s or t,v or z or (s and m>0),c or d
    def update(self,i,e):
        self.data[i]=e[0];j=i//self.b;u=self.size+j
        self.t[u]=self.leaf(self.data[j*self.b:(j+1)*self.b]);u//=2
        while u:self.t[u]=self.join(self.t[2*u],self.t[2*u+1]);u//=2
    def interval(self,l,r):
        b=self.b;left=(l+b-1)//b;right=r//b
        if left>=right:x=self.leaf(self.data[l:r])
        else:
            x=self.leaf(self.data[l:left*b]);z=self.leaf(self.data[right*b:r]);l=left+self.size;r=right+self.size
            while l<r:
                if l%2:x=self.join(x,self.t[l]);l+=1
                if r%2:r-=1;z=self.join(self.t[r],z)
                l//=2;r//=2
            x=self.join(x,z)
        n,p,s,v,c=x
        return a.OVER if n>self.k else (n,p,2 if v else int(s and n<self.k),c)

def benchmark(full):
    rows=[];methods={'atlas':a.TraceIndex,'generic_tree':GenericTree,'positions':PositionIndex,'rescan':Rescan}
    for n in ((10000,100000,1000000) if full else (10000,)):
        for shape in ('overflow','bounded_dense','bounded_sparse'):
            for rep in range(3 if full else 1):
                rng=random.Random(671+n+rep+len(shape));k=31
                if shape=='overflow':w=bytes(rng.choices(b'PESCN',k=n))
                else:
                    buf=bytearray(rng.choices(b'PSCN',k=n)) if shape=='bounded_dense' else bytearray(b'N'*n)
                    for i in rng.sample(range(n),min(n,20)):buf[i]=69
                    if shape=='bounded_sparse':
                        for i in rng.sample(range(n),min(n,20)):
                            if buf[i]!=69:buf[i]=rng.choice(b'PSC')
                    w=bytes(buf)
                # Nonoverflow traces retain count <=31 throughout: edit swaps
                # non-effect events, plus at most 5 additions of E.
                ops=[];working=bytearray(w)
                for j in range(100 if full else 20):
                    i=rng.randrange(n);e=rng.choice(b'PSCN' if shape!='overflow' else b'PESCN')
                    if shape!='overflow' and j<5:e=69
                    working[i]=e
                    if j%3==0:l,r=0,n
                    elif j%3==1:l=rng.randrange(n);r=min(n,l+256)
                    else:l=rng.randrange(n);r=rng.randrange(l,n+1)
                    ops.append((i,bytes([e]),l,r))
                expected=[];working=bytearray(w)
                # Ground truth uses independent sequential oracle (untimed).
                for i,e,l,r in ops:
                    working[i]=e[0];expected.append(oracle(working[l:r],k))
                nonover=sum(x!=a.OVER for x in expected)
                if shape!='overflow':require(nonover==len(ops),'bounded workload')
                names=list(methods);rng.shuffle(names);timings={}
                for name in names:
                    t=time.perf_counter_ns();obj=methods[name](w,k);u=time.perf_counter_ns()
                    got=[]
                    for i,e,l,r in ops:obj.update(i,e);got.append(obj.interval(l,r))
                    v=time.perf_counter_ns();require(got==expected,name+' benchmark')
                    timings[name]=dict(build_ms=(u-t)/1e6,update_query_ms=(v-u)/1e6,total_ms=(v-t)/1e6)
                    del obj
                rows.append(dict(n=n,shape=shape,rep=rep,nonoverflow=nonover,queries=len(ops),timings=timings))
            print('Benchmark',n,shape,'PASS',flush=True)
    summary=[]
    for n,shape in sorted({(x['n'],x['shape']) for x in rows}):
        vals=[x for x in rows if x['n']==n and x['shape']==shape]
        totals={m:statistics.median(x['timings'][m]['total_ms'] for x in vals) for m in methods}
        updates={m:statistics.median(x['timings'][m]['update_query_ms'] for x in vals) for m in methods}
        best=min(totals[m] for m in methods if m!='atlas')
        summary.append(dict(n=n,shape=shape,median_total_ms=totals,median_update_query_ms=updates,gain=1-totals['atlas']/best))
    return rows,summary

def main():
    p=argparse.ArgumentParser();p.add_argument('--out',required=True);p.add_argument('--quick',action='store_true');args=p.parse_args();t=time.perf_counter()
    r=dict(scope='local abstract finite words, no MCP or security claim',mode='quick' if args.quick else 'full',python=sys.version,platform=platform.platform(),protocol=dict(K='1,2,4,8,16,31,64',benchmark='100 point substitutions + mixed interval queries; 3 reps; randomized method order; includes build; excludes input generation and disk',gate='correctness mandatory; speed >=25% vs fastest of three baselines in both 1M nonoverflow scenarios; quick not eligible',lean='NOT RUN: no Lean compiler included; written proof only'),source_sha256={f:hashlib.sha256(Path(__file__).with_name(f).read_bytes()).hexdigest() for f in ('trace_algebra.py','prior_kernel.py','verify_math.py','final_test.py')})
    rc=1
    try:
        r['algebra']=exact_algebra();r['correctness']=correctness();r['previous_math']=old.mathematical();r['previous_contexts']=old.contexts();r['previous_edits']=old.edits()
        r['benchmark'],r['summary']=benchmark(not args.quick)
        r['performance_gate']='NOT_ELIGIBLE' if args.quick else ('PASS' if all(x['gain']>=.25 for x in r['summary'] if x['n']==1000000 and x['shape']!='overflow') else 'FAIL_ADVANTAGE')
        r['status']='PASS_LOCAL_MATH';rc=0
    except Exception:r['status']='FAIL';r['error']=traceback.format_exc();print(r['error'],flush=True)
    finally:r['seconds']=time.perf_counter()-t;Path(args.out).write_text(json.dumps(r,indent=2),encoding='utf-8')
    return rc
if __name__=='__main__':raise SystemExit(main())
