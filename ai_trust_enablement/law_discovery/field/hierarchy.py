"""Formal Riccati generator for the KdV conservation hierarchy."""
from fractions import Fraction as F
from ..invariant.polynomial import require,add,scale,mul
from .jets import u,dx,evolve,euler,fixtures

def riccati(count):
    require(type(count) is int and 1<=count<=17,"formal recurrence replay order budget")
    r={1:scale(u(0),F(1,2))}
    for n in range(1,count):
        z=dx(r[n])
        for i in range(1,n):z=add(z,mul(r[i],r[n-i]))
        r[n+1]=scale(z,F(-1,2))
    return r

def flux(r,n):return add(scale(mul(u(0),r[n]),2),r[n+2],-4)

def quadratic_symbol_mod_dx(p):
    """Two-variable symmetric symbol at (t,-t), grouped by power of t."""
    out={}
    for m,c in p.items():
        if sum(m)!=2:continue
        i,j=[i for i,k in enumerate(m) for _ in range(k)]
        d=i+j
        out[d]=out.get(d,F(0))+c*F((-1)**i+(-1)**j,2)
    return {d:c for d,c in out.items() if c}

def proportional(a,b):
    require(a and b,"zero signature")
    require(set(a)==set(b),"signature support mismatch")
    p=min(a);factor=a[p]/b[p]
    require(a==scale(b,factor),"signature mismatch")
    return factor
