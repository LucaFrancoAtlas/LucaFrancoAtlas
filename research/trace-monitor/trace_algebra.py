"""Bounded effect contracts. Pure local finite-word mathematics."""
from itertools import product
ALPHABET=b'PESCN'
IDENTITY=(0,0,0,False)
OVER=(-1,0,0,False)

def check_k(k):
    if type(k) is not int or k<1: raise ValueError('K must be a positive integer')

def states(k):
    check_k(k)
    yield OVER
    for p,s,c in product(range(2),range(2),(False,True)):
        yield 0,p,s,c
    for n in range(1,k):
        for p,s,c in product((1,2),range(3),(False,True)):
            yield n,p,s,c
    for p,s,c in product((1,2),(0,2),(False,True)):
        yield k,p,s,c

def summarize(w,k):
    """Independent direct scan using byte string primitives, no monoid fold."""
    check_k(k)
    if not isinstance(w,bytes) or set(w)-set(ALPHABET): raise ValueError('invalid word')
    return scan(w,k)

def scan(w,k):
    """Internal scan, inputs already validated."""
    n=w.count(b'E')
    if n>k:return OVER
    p=w.find(b'P'); s=w.find(b'S'); first=w.find(b'E'); last=w.rfind(b'E')
    prep=2 if n and (p<0 or first<p) else int(p>=0)
    stop=2 if s>=0 and last>s else int(s>=0)
    return n,prep,0 if n==k and stop==1 else stop,b'C' in w

def combine(a,b,k):
    """Ordered product on canonical states for the same K."""
    n,p,s,c=a; m,q,t,d=b
    if n<0 or m<0 or n+m>k:return OVER
    stop=2 if s==2 or t==2 or (s==1 and m>0) else max(s,t)
    if n+m==k and stop==1:stop=0
    return n+m,p or q,stop,c or d

def answer(x,r,k):
    lo,hi,p,s=r
    if not (type(lo) is int and type(hi) is int and 0<=lo<=hi<=k and type(p) is bool and type(s) is bool): raise ValueError('invalid contract')
    n,b,d,c=x
    if n<0 or n>hi or (p and b==2) or (s and d==2) or (c and n<lo):return 'VIOLATION'
    return 'VERIFIED' if c else 'UNKNOWN'

def rules(k):
    return [(lo,hi,p,s) for hi in range(k+1) for lo in range(hi+1) for p,s in product((False,True),repeat=2)]

class Codec:
    def __init__(self,k):
        self.values=tuple(states(k));self.ids={x:i for i,x in enumerate(self.values)}
        self.k=k
    def encode(self,x): return self.ids[x]
    def decode(self,i):
        if type(i) is not int or not 0<=i<len(self.values):raise ValueError('invalid state id')
        return self.values[i]

class TraceIndex:
    """Fixed-position substitutions and ordered interval queries. Retains raw bytes."""
    def __init__(self,w,k,block=256):
        check_k(k)
        if type(block) is not int or block<1:raise ValueError('block')
        if not isinstance(w,bytes) or set(w)-set(ALPHABET):raise ValueError('invalid word')
        self.k=k;self.block=block;self.data=bytearray(w)
        count=(len(w)+block-1)//block; size=1
        while size<count:size*=2
        self.size=size;self.tree=[IDENTITY]*(2*size)
        for i in range(count):self.tree[size+i]=scan(w[i*block:(i+1)*block],k)
        for i in range(size-1,0,-1):self.tree[i]=combine(self.tree[2*i],self.tree[2*i+1],k)
    def update(self,i,event):
        if type(i) is not int or not 0<=i<len(self.data):raise IndexError(i)
        if not isinstance(event,bytes) or len(event)!=1 or event not in ALPHABET:raise ValueError('event')
        self.data[i]=event[0];j=i//self.block;u=self.size+j
        self.tree[u]=scan(bytes(self.data[j*self.block:(j+1)*self.block]),self.k)
        u//=2
        while u:
            self.tree[u]=combine(self.tree[2*u],self.tree[2*u+1],self.k);u//=2
    def summary(self):return self.tree[1]
    def interval(self,lo,hi):
        if type(lo) is not int or type(hi) is not int or not 0<=lo<=hi<=len(self.data):raise ValueError('interval')
        if lo==hi:return IDENTITY
        b=self.block;k=self.k
        left=(lo+b-1)//b;right=hi//b
        if left>=right:return scan(bytes(self.data[lo:hi]),k)
        a=scan(bytes(self.data[lo:left*b]),k);z=scan(bytes(self.data[right*b:hi]),k)
        l=left+self.size;r=right+self.size
        while l<r:
            if l%2:a=combine(a,self.tree[l],k);l+=1
            if r%2:r-=1;z=combine(self.tree[r],z,k)
            l//=2;r//=2
        return combine(a,z,k)
