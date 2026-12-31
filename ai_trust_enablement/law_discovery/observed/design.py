"""Exact one-measurement minimax target ambiguity via a planar difference hull."""
from fractions import Fraction as F
from ..invariant.polynomial import require
from .polytope import dot,wire

def cross(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])

def hull(points):
    # points: (measurement difference, target difference, witness plus, minus)
    unique={}
    for p in points:unique.setdefault(p[:2],p)
    p=sorted(unique.values(),key=lambda v:v[:2])
    if len(p)<=1:return p
    def half(seq):
        z=[]
        for q in seq:
            while len(z)>=2 and cross(z[-2],z[-1],q)<=0:z.pop()
            z.append(q)
        return z
    return half(p)[:-1]+half(reversed(p))[:-1]

def interp(a,b,x):
    s=(x-a[0])/(b[0]-a[0])
    v=tuple(r+s*(t-r) for r,t in zip(a[2],b[2],strict=True))
    w=tuple(r+s*(t-r) for r,t in zip(a[3],b[3],strict=True))
    return x,a[1]+s*(b[1]-a[1]),v,w

def cut(p,b,upper):
    if not p:return []
    out=[]
    def ok(q):return q[0]<=b if upper else q[0]>=b
    for a,c in zip(p,p[1:]+p[:1],strict=True):
        if ok(a):out.append(a)
        if ok(a)!=ok(c):out.append(interp(a,c,b))
    return hull(out)

def ambiguity(region,q,r,e):
    require(region.vertices and e>=0 and len(q)==len(r)==region.n,"bad design input")
    require(len(region.vertices)<=150,"design vertex budget")
    # Exact affine image of P × P is the convex hull of all vertex pairs.
    pts=[]
    for a in region.vertices:
        for b in region.vertices:
            d=tuple(x-y for x,y in zip(a,b,strict=True))
            pts.append((dot(r,d),dot(q,d),a,b))
    poly=cut(cut(hull(pts),2*e,True),-2*e,False)
    require(poly,"zero difference must remain feasible")
    z=max(poly,key=lambda v:v[1])
    a,b=z[2:]
    require(region.contains(a) and region.contains(b),"invalid design witness")
    d=tuple(x-y for x,y in zip(a,b,strict=True))
    require(abs(dot(r,d))<=2*e and dot(q,d)==z[1],"wrong design witness")
    report=(dot(r,a)+dot(r,b))/2
    require(abs(report-dot(r,a))<=e and abs(report-dot(r,b))<=e,"nonshared report")
    return {"worst_remaining_target_width":str(z[1]),"measurement_row":wire(r),"noise_radius":str(e),
            "witness_plus":wire(a),"witness_minus":wire(b),"shared_report":str(report)}

def choose(region,q,probes):
    require(probes and len(probes)<=32,"probe count budget")
    candidates=[]
    lo,hi=region.bounds(q)
    for tag,r,e in probes:
        z=ambiguity(region,q,r,e);a,b=region.bounds(r)
        z.update(id=tag,raw_response_width=str(b-a));candidates.append(z)
    winner=min(candidates,key=lambda v:F(v["worst_remaining_target_width"]))
    widest=max(candidates,key=lambda v:F(v["raw_response_width"]))
    return {"target_row":wire(q),"prior_target_width":str(hi-lo),"minimax_choice":winner["id"],"largest_raw_width_choice":widest["id"],
            "probes":candidates,"scope":"one future direct scalar rate measurement with bounded additive error; not a measured experimental result"}
