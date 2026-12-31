"""Incremental exact bounded polytope clipping, including lower-dimensional sets."""
from itertools import product
from fractions import Fraction as F
from ..invariant.exact import columns_kernel
from ..invariant.polynomial import require

def dot(a,b):return sum((x*y for x,y in zip(a,b,strict=True)),F(0))
def rank(rows):
    return len(columns_kernel([{i:x for i,x in enumerate(r) if x} for r in rows])[0])
def wire(v):return [str(x) for x in v]

class Region:
    def __init__(self,box):
        self.box=tuple(box);self.n=len(box)
        require(1<=self.n<=4 and all(l<=h for l,h in box),"bad parameter box")
        self.rows=[];self.vertices=tuple(sorted(set(product(*box))))
        for i,(lo,hi) in enumerate(box):
            e=tuple(F(j==i) for j in range(self.n))
            self.rows.extend([(e,hi),(tuple(-x for x in e),-lo)])
        self.trace=[]
    def contains(self,p):
        return len(p)==self.n and all(dot(a,p)<=b for a,b in self.rows)
    def clip(self,a,b,label):
        a=tuple(a);require(len(a)==self.n and len(self.rows)<1024,"constraint budget")
        require(len(self.vertices)<=400,"vertex budget exhausted")
        before=self.vertices
        self.rows.append((a,b))
        inside=[];outside=[]
        for v in before:
            s=dot(a,v)-b
            (inside if s<=0 else outside).append((v,s))
        if not inside:
            self.vertices=()
            self.trace.append({"label":label,"before":len(before),"after":0,"exclusion_min":str(min((s for _,s in outside),default=0))})
            return
        if not outside:
            self.trace.append({"label":label,"before":len(before),"after":len(before)})
            return
        candidates={v for v,_ in inside}
        for u,s in inside:
            if s==0:continue
            for v,t in outside:
                # Intersect every crossing chord; the true new vertices
                # are among them, and extraneous chords are pruned by rank.
                p=tuple((t*x-s*y)/(t-s) for x,y in zip(u,v,strict=True))
                require(self.contains(p),"invalid intersection")
                candidates.add(p)
        self.vertices=tuple(sorted(p for p in candidates if rank([r for r,c in self.rows if dot(r,p)==c])==self.n))
        require(self.vertices,"nonempty clip lost all vertices")
        self.trace.append({"label":label,"before":len(before),"after":len(self.vertices)})
    def slab(self,a,lo,hi,label):
        require(lo<=hi,"reversed slab")
        self.clip(a,hi,label+":upper")
        if self.vertices:self.clip(tuple(-x for x in a),-lo,label+":lower")
    def bounds(self,row):
        require(self.vertices,"empty parameter set")
        vals=[dot(row,v) for v in self.vertices]
        return min(vals),max(vals)
    def dimension(self):
        require(self.vertices,"empty parameter set")
        return rank([[a-b for a,b in zip(v,self.vertices[0],strict=True)] for v in self.vertices[1:]])
    def copy(self):
        z=Region(self.box);z.vertices=self.vertices;z.rows=self.rows[:];z.trace=self.trace[:];return z
    def report(self):
        return {"status":"OUTER_NONEMPTY" if self.vertices else "EXCLUDED",
                "vertices":[wire(v) for v in self.vertices],"trace":self.trace,
                "affine_dimension":self.dimension() if self.vertices else None,
                "parameter_bounds":[wire(self.bounds(tuple(F(i==j) for j in range(self.n)))) for i in range(self.n)] if self.vertices else []}
