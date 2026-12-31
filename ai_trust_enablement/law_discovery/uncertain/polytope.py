"""Bounded rational parameter models; exact vertices and affine extrema."""
from fractions import Fraction as F
from itertools import combinations
from ..invariant.exact import solve,columns_kernel
from ..invariant.polynomial import require

def q(x):
    require(type(x) in (int,str) or isinstance(x,F),"exact rational required")
    return F(x)

def dot(a,b):return sum((u*v for u,v in zip(a,b,strict=True)),F(0))

class Feasible:
    def __init__(self,box,observations=()):
        self.box=tuple((q(a),q(b)) for a,b in box);self.n=len(self.box)
        require(1<=self.n<=4 and all(a<=b for a,b in self.box),"invalid box")
        rows=[]
        for i,(lo,hi) in enumerate(self.box):
            e=tuple(F(j==i) for j in range(self.n))
            rows.extend([(e,hi),(tuple(-v for v in e),-lo)])
        self.observations=[]
        for row,lo,hi in observations:
            a=tuple(map(q,row));lo,hi=q(lo),q(hi)
            require(len(a)==self.n and lo<=hi,"invalid observation")
            rows.extend([(a,hi),(tuple(-v for v in a),-lo)])
            self.observations.append((a,lo,hi))
        require(len(rows)<=40,"active set budget")
        self.rows=tuple(rows)
        result=set()
        for ids in combinations(range(len(rows)),self.n):
            x,rank=solve([rows[i][0] for i in ids],[rows[i][1] for i in ids],self.n)
            if rank==self.n and x is not None and self.contains(x):result.add(tuple(x))
        self.vertices=tuple(sorted(result))
        self.status="FEASIBLE" if result else "INCONSISTENT"
    def contains(self,p):
        return len(p)==self.n and all(dot(a,p)<=b for a,b in self.rows)
    def refine(self,row,lo,hi):
        return Feasible(self.box,[*self.observations,(row,lo,hi)])
    def bounds(self,a,b=0):
        require(self.vertices,"inconsistent source; law not admitted")
        a=tuple(map(q,a));b=q(b);require(len(a)==self.n,"invalid affine functional")
        vals=[dot(a,v)+b for v in self.vertices]
        i,j=vals.index(min(vals)),vals.index(max(vals))
        return vals[i],vals[j],self.vertices[i],self.vertices[j]
    def affine_dimension(self):
        require(self.vertices,"empty affine hull")
        base=self.vertices[0]
        cols=[{j:v[j]-base[j] for j in range(self.n) if v[j]!=base[j]} for v in self.vertices[1:]]
        return len(columns_kernel(cols)[0])

def rank_rows(rows):
    return len(columns_kernel([{i:q(v) for i,v in enumerate(a) if v} for a in rows])[0])

def best_probe(region,candidates):
    """Largest predicted response width in the supplied finite probe bank."""
    require(candidates,"no candidate probes")
    scored=[]
    for probe,row in candidates:
        lo,hi,_,_=region.bounds(row)
        scored.append((hi-lo,tuple(probe),tuple(row),lo,hi))
    # Stable first-probe tie-break, independently recorded.
    return max(scored,key=lambda e:e[0])
