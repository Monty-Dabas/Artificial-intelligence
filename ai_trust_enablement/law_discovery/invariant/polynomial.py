"""Small exact multivariate polynomial library; no third-party CAS."""
from fractions import Fraction as F
from itertools import product
from math import comb
from functools import lru_cache

def require(ok,msg):
    if not ok: raise ValueError(msg)

@lru_cache(maxsize=128)
def monomials(n,d):
    require(type(n) is int and 1<=n<=4 and type(d) is int and 0<=d<=18,"monomial resource budget")
    # Total-degree order: simplex lattice is unisolvent in this order.
    def layer(k,left,prefix):
        if k==1:
            yield prefix+(left,)
        else:
            for i in range(left,-1,-1):
                yield from layer(k-1,left-i,prefix+(i,))
    return tuple(a for m in range(d+1) for a in layer(n,m,()))

def constant(n,c):
    return {(0,)*n:F(c)} if c else {}

def mono(a,c=1):
    return {tuple(a):F(c)} if c else {}

def var(n,i):
    return mono(tuple(int(k==i) for k in range(n)))

def add(a,b,k=1):
    out=dict(a)
    for m,v in b.items():
        out[m]=out.get(m,F(0))+F(k)*v
        if not out[m]:del out[m]
    return out

def scale(a,c):
    return {m:F(c)*v for m,v in a.items() if c*v}

def mul(a,b):
    out={}
    for m,u in a.items():
        for n,v in b.items():
            key=tuple(x+y for x,y in zip(m,n,strict=True))
            require(sum(key)<=64,"product degree resource budget")
            out[key]=out.get(key,F(0))+u*v
    return {m:v for m,v in out.items() if v}

def power(a,k,n):
    require(type(k) is int and 0<=k<=64,"power budget")
    out=constant(n,1)
    while k:
        if k&1:out=mul(out,a)
        k//=2
        if k:a=mul(a,a)
    return out

def diff(a,i):
    out={}
    for m,v in a.items():
        if m[i]:
            k=list(m);k[i]-=1;out[tuple(k)]=v*m[i]
    return out

def integ(a,i):
    out={}
    for m,v in a.items():
        k=list(m);k[i]+=1;out[tuple(k)]=v/k[i]
    return out

def evaluate(a,x):
    return sum((v*prod_power(x,m) for m,v in a.items()),F(0))

def prod_power(x,m):
    out=F(1)
    for xi,k in zip(x,m,strict=True):out*=F(xi)**k
    return out

def compose(a,chart):
    n=len(chart)
    out={}
    for m,c in a.items():
        t=constant(n,c)
        for q,k in zip(chart,m,strict=True):
            if k:t=mul(t,power(q,k,n))
        out=add(out,t)
    return out

def degree(a):
    return max((sum(m) for m in a),default=0)

def wire(a):
    return [[list(m),str(c)] for m,c in sorted(a.items(),key=lambda p:(sum(p[0]),p[0]))]

def unwire(a,n):
    require(type(a) is list and len(a)<=4096,"polynomial size")
    out={}
    for m,c in a:
        require(type(m) is list and len(m)==n and all(type(k) is int and k>=0 for k in m) and sum(m)<=32,"invalid exponent")
        require(type(c) in (str,int),"exact coefficient required")
        m=tuple(m);v=F(c)
        require(v and m not in out and abs(v.numerator).bit_length()<=512 and v.denominator.bit_length()<=512,"noncanonical coefficient")
        out[m]=v
    return out

def lie(f,p):
    out={}
    for i,fi in enumerate(f):out=add(out,mul(fi,diff(p,i)))
    return out

def bracket(f,g):
    return [add(lie(f,gi),lie(g,fi),-1) for fi,gi in zip(f,g,strict=True)]

def divergence(f):
    out={}
    for i,fi in enumerate(f):out=add(out,diff(fi,i))
    return out

def cross(a,b):
    require(len(a)==len(b)==3,"cross product dimension")
    return [add(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3]),-1) for i in range(3)]

def gradient(p,n):
    return [diff(p,i) for i in range(n)]

def push(f,chart,inverse):
    """Push vector field via exact polynomial coordinate isomorphism."""
    n=len(f)
    require(len(chart)==len(inverse)==n,"chart dimension")
    require(all(compose(chart[i],inverse)==var(n,i) and compose(inverse[i],chart)==var(n,i) for i in range(n)),"not a polynomial chart isomorphism")
    return [compose(lie(f,ci),inverse) for ci in chart]
