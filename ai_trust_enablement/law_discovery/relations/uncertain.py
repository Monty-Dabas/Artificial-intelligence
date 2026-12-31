"""Data-only interval exclusion of normalized polynomial stationarity candidates."""
from itertools import combinations
from fractions import Fraction as F
from ..invariant.polynomial import require
from ..observed import interval as I
from ..observed.polytope import Region

def normalized_charts(traces,mons):
    """No constant monomial: nonconstant coefficients projectively normalized."""
    p=len(mons);require(1<=p<=4 and all(any(m) for m in mons) and len(set(mons))==p,"need 1..4 distinct nonconstant monomials")
    require(traces and all(v for v in traces.values()),"empty trace")
    pairs=[(k,a,b) for k,v in traces.items() for a,b in combinations(v,2)]
    require(len(pairs)<=200,"pair budget")
    rows=[]
    for tag,a,b in pairs:
        diff=[I.sub(I.prod_interval(b,m),I.prod_interval(a,m)) for m in mons]
        mid=tuple(I.mid(t) for t in diff);err=sum((I.rad(z) for z in diff),F(0))
        rows.append((tag,mid,err))
    out=[]
    for i in range(p):
        box=tuple((F(1),F(1)) if j==i else (F(-1),F(1)) for j in range(p))
        r=Region(box)
        for k,(tag,row,eps) in enumerate(rows):
            if not r.vertices:break
            r.slab(row,-eps,eps,tag+":"+str(k))
        out.append({"pivot":i,"region":r.report()})
    return {"status":"ALL_NONCONSTANT_CANDIDATES_EXCLUDED" if not any(c["region"]["vertices"] for c in out) else "NORMALIZED_OUTER_CANDIDATES_ONLY",
            "monomials":[list(m) for m in mons],"charts":out,"pair_count":len(pairs),"physical_law_certified":False,"release_authorized":False,
            "scope":"necessary interval constraints for stationary observed values in a projective coefficient library; no source model supplied"}

def fixed_candidate(traces,p):
    out={}
    for k,v in traces.items():
        ranges=[I.polynomial(p,x) for x in v];lo=max(t[0] for t in ranges);hi=min(t[1] for t in ranges)
        out[k]={"ranges":[I.wire(t) for t in ranges],"intersection":I.wire((lo,hi)) if lo<=hi else None,
                "status":"EXCLUDED" if lo>hi else "SAMPLE_CONSTANT_FOR_ALL_STATES_IN_BOXES" if all(z[0]==z[1]==lo for z in ranges) else "NOT_EXCLUDED"}
    return out
