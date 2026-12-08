"""Finite trace equivalence for bounded effect contracts. Pure local math."""
from collections import Counter
from itertools import product
# P preparation, E effect, S stop, C close flag, N neutral
ALPHABET='PESCN'
OVER=(-1,0,0,False)
START=(0,0,0,False)

def step(q,a,k):
    n,p,s,c=q
    if n==-1:return OVER
    if a=='E':
        n+=1
        if n>k:return OVER
        if p==0:p=2
        if s==1:s=2
    elif a=='P' and p==0:p=1
    elif a=='S' and s==0:s=1
    elif a=='C':c=True
    elif a not in ALPHABET:raise ValueError(a)
    if n==k: # future E would overflow; seen-only flags no longer matter
        p=2 if p==2 else 1
        s=2 if s==2 else 0
    return n,p,s,c

def fold(trace,k):
    q=START
    for a in trace:q=step(q,a,k)
    return q

def sig(q):
    n,p,s,c=q
    return (-1,False,False,False) if n==-1 else (n,p==2,s==2,c)

def verdict(v,r):
    n,b,d,c=v;lo,hi,p,s=r
    if n==-1 or n>hi or (p and b) or (s and d) or (c and n<lo):return 1
    return 0 if c else 2

def rules(k):
    return [(lo,hi,p,s) for hi in range(k+1) for lo in range(hi+1) for p,s in product((False,True),repeat=2)]

def signatures(k):
    return [(-1,False,False,False)]+[(0,False,False,c) for c in (False,True)]+[(n,b,d,c) for n in range(1,k+1) for b,d,c in product((False,True),repeat=3)]

def query(h,r):
    out=[0,0,0]
    for v,m in h.items():out[verdict(v,r)]+=m
    return tuple(out)

def recover(k,answers,total):
    """Recover exact histogram using only original range/flag contracts."""
    h=Counter()
    for n in range(k+1):
        for closed in (False,True):
            good={}
            for p,s in product((False,True),repeat=2):
                if closed: good[p,s]=answers[n,n,p,s][0]
                else:good[p,s]=answers[0,n,p,s][2]-(answers[0,n-1,p,s][2] if n else 0)
            both=good[True,True]
            cells={(False,False):both,(False,True):good[True,False]-both,(True,False):good[False,True]-both,(True,True):good[False,False]-good[True,False]-good[False,True]+both}
            for (b,d),m in cells.items():
                if m:h[n,b,d,closed]=m
    left=total-sum(h.values())
    if left:h[-1,False,False,False]=left
    if any(v<0 for v in h.values()):raise ValueError('inconsistent answers')
    return h
