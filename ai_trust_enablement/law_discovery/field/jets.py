"""Translation-invariant formal one-space-dimensional jet algebra."""
from functools import lru_cache
from fractions import Fraction as F
from ..invariant.polynomial import require,mono,var,add,mul,scale,diff,evaluate,wire

N=18
def u(j):
    require(0<=j<N,"jet order budget")
    return var(N,j)

def dx(p):
    z={}
    for i in range(N):
        q=diff(p,i)
        if q:
            require(i+1<N,"total derivative jet overflow")
            z=add(z,mul(u(i+1),q))
    return z

def dxn(p,n):
    for _ in range(n):p=dx(p)
    return p

def evolve(p,K):
    z={};derivative=K
    order=max((i for m in p for i,k in enumerate(m) if k),default=-1)
    for i in range(order+1):
        z=add(z,mul(diff(p,i),derivative))
        if i<order:derivative=dx(derivative)
    return z

def euler(p):
    z={}
    for i in range(N):
        q=diff(p,i)
        if q:z=add(z,dxn(q,i),(-1)**i)
    return z

@lru_cache(maxsize=128)
def weighted(w):
    """u_j has weight j+2: enumerate a homogeneous basis."""
    require(type(w) is int and 0<=w<=15,"weight budget")
    def visit(j,left,sofar):
        if j==N:
            if left==0:yield sofar
            return
        for k in range(left//(j+2),-1,-1):
            yield from visit(j+1,left-k*(j+2),sofar+(k,))
    return tuple(visit(0,w,()))

def basis(w,through=False):
    return tuple(m for d in range(1,w+1) for m in weighted(d)) if through else weighted(w)

def fixtures():
    return {"kdv":add(scale(mul(u(0),u(1)),6),u(3),-1),
            "heat":u(2),"airy":scale(u(3),-1),
            "burgers":add(scale(mul(u(0),u(1)),2),u(2)),
            "viscous_kdv":add(add(scale(mul(u(0),u(1)),6),u(3),-1),u(2),F(1,10**12))}

def compact(p):
    return [[[[i,k] for i,k in enumerate(m) if k],str(c)] for m,c in sorted(p.items())]

def witness(p):
    """Construct a jet where nonzero polynomial is nonzero, one variable at a time."""
    require(p,"zero polynomial has no witness")
    q=dict(p);pt=[]
    for i in range(N):
        d=max(m[i] for m in q)
        for a in range(d+1):
            r={}
            for m,c in q.items():
                if a==0 and m[i]:continue
                mi=list(m);mi[i]=0
                r=add(r,mono(mi,c*a**m[i]))
            if r:
                pt.append(a);q=r;break
        else:raise ValueError("univariate root bound violated")
    require(evaluate(p,pt)!=0,"bad witness")
    return tuple(pt)
