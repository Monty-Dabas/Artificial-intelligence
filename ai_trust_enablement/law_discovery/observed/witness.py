"""Validated witnesses for scalar affine flows and matched simple proposals."""
from fractions import Fraction as F
from functools import lru_cache
from ..invariant.polynomial import require
from ..invariant.exact import solve
from . import interval as I

@lru_cache(maxsize=1024)
def exp_interval(z,n=64):
    """Taylor partial sum + exact geometric majorant, reciprocal for z<0."""
    require(abs(z)<=32 and n>=64,"exponential witness budget")
    if z<0:
        a,b=exp_interval(-z,n);return 1/b,1/a
    term=F(1);s=term
    for j in range(1,n+1):
        term*=z/j;s+=term
    next_term=term*z/(n+1);ratio=z/(n+2)
    require(ratio<1,"tail ratio")
    return s,s+next_term/(1-ratio)

def flow(a,b,y0,t):
    require(t>=0,"negative witness time")
    if not b:return y0+a*t,y0+a*t
    e=exp_interval(b*t)
    # affine solution, directly checked by calculus in THEOREM.md
    return I.add(I.scale(e,y0+a/b),(-a/b,-a/b))

def check(a,b,y0,t0,samples):
    out=[]
    for t,band in samples:
        pred=flow(a,b,y0,t-t0)
        # Compact exact outward enclosure, not rounding to nearest.
        k=10**6;pred=(F((pred[0]*k).__floor__(),k),F((pred[1]*k).__ceil__(),k))
        out.append({"time":str(t),"prediction":I.wire(pred),"inside":I.contains(band,pred),
                    "disjoint":pred[1]<band[0] or pred[0]>band[1]})
    return out

def least_squares(samples,use_midpoint):
    """Conventional secant rate regression, same training snapshots only."""
    rows=[];y=[]
    for (t,x),(s,z) in zip(samples,samples[1:]):
        a,b=I.mid(x),I.mid(z)
        rows.append([F(1),(a+b)/2 if use_midpoint else a]);y.append((b-a)/(s-t))
    gram=[[sum(r[i]*r[j] for r in rows) for j in range(2)] for i in range(2)]
    rhs=[sum(r[i]*v for r,v in zip(rows,y,strict=True)) for i in range(2)]
    x,r=solve(gram,rhs,2);require(x is not None and r==2,"rank deficient baseline")
    return tuple(x)

def grid_proposal(samples):
    """Fixed predeclared rational search, training only, fixed first midpoint."""
    t0,band=samples[0];y0=I.mid(band)
    # Uniform prior-independent search grid stated in README.
    candidates=[]
    for b in (F(-i,10) for i in range(11)):
        for a in map(F,range(0,251,10)):
            err=sum((I.mid(flow(a,b,y0,t-t0))-I.mid(v))**2 for t,v in samples)
            candidates.append((err,a,b))
    _,a,b=min(candidates);return a,b,y0


def constant_minimax(values):
    """Exact minimum uniform observation half-width for constant-rate trajectory."""
    from .polytope import Region
    require(values,"empty observation list")
    t0=F(values[0][0])
    # Parameters (slope, initial state at first time, uniform error).
    r=Region(((F(0),F(250)),(F(0),F(400)),(F(0),F(100))))
    for t,y in values:
        dt=F(t)-t0;y=F(y)
        r.clip((dt,F(1),F(-1)),y,"upper:"+str(t))
        r.clip((-dt,F(-1),F(-1)),-y,"lower:"+str(t))
    require(r.vertices,"prior too small for any constant witness")
    a,y0,e=min(r.vertices,key=lambda v:(v[2],v[0],v[1]))
    require(all(abs(y0+a*(F(t)-t0)-F(y))<=e for t,y in values),"constant witness not inside")
    return {"minimum_uniform_half_width":str(e),"slope":str(a),"initial_state_at_day_1":str(y0),"predictions":[[t,str(y0+a*(F(t)-t0))] for t,y in values]}
