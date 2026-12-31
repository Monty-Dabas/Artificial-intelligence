"""Source-bound raw jets and independent exact proof/contrast service."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json
from .polynomial import (require,mono,var,add,scale,diff,evaluate,lie,bracket,degree,
                         monomials,wire,unwire,prod_power)
ROOT=Path(__file__).parent

def canonical(obj):return json.dumps(obj,sort_keys=True,separators=(",",":"))+"\n"

def source_digest(n,field):
    return sha256(canonical({"dimension":n,"field":[wire(p) for p in field]}).encode()).hexdigest()

def load_source(path):
    def unique(items):
        d={}
        for k,v in items:
            require(k not in d,"duplicate field")
            d[k]=v
        return d
    raw=Path(path).read_bytes()
    require(len(raw)<=65536,"source length budget")
    data=json.loads(raw,object_pairs_hook=unique)
    require(set(data)=={"schema","dimension","field"} and data["schema"]=="exact-polynomial-vector-field/1","source profile")
    n=data["dimension"]
    require(type(n) is int and 1<=n<=4 and type(data["field"]) is list and len(data["field"])==n,"bad dimensions")
    return Source([unwire(p,n) for p in data["field"]])

def basis(n,d,kind,sink_degree=0):
    mon=monomials(n,d)
    if kind=="invariant":
        return tuple(("scalar",-1,a) for a in mon)
    if kind=="symmetry":
        return tuple(("vector",i,a) for a in mon for i in range(n))
    if kind=="balance":
        return tuple(("scalar",-1,a) for a in mon)+tuple(("sink",-1,tuple(2*k for k in a)) for a in monomials(n,sink_degree))
    raise ValueError("unknown problem")

def candidate_polys(n,bank,relation):
    """Decode a linear candidate in its declared typed trial space."""
    scal={};sink={};vec=[{} for _ in range(n)]
    for j,c in relation.items():
        kind,i,a=bank[j];p=mono(a,c)
        if kind=="scalar":scal=add(scal,p)
        elif kind=="sink":sink=add(sink,p)
        else:vec[i]=add(vec[i],p)
    return scal,sink,vec

class Source:
    def __init__(self,field):
        self.field=tuple(dict(p) for p in field);self.n=len(field)
        require(1<=self.n<=4,"source dimension budget")
        self.identity=source_digest(self.n,self.field)
        self.jac=tuple(tuple(diff(p,i) for i in range(self.n)) for p in self.field)

    def jet(self,point):
        require(len(point)==self.n and all(type(x) is int or isinstance(x,F) for x in point),"bad anchor")
        return ([evaluate(p,point) for p in self.field],[[evaluate(p,point) for p in row] for row in self.jac])

    def raw(self,kind,bank,point):
        """Full typed response using only point jets, not symbolic candidate residuals."""
        f,jac=self.jet(point)
        out=[]
        for typ,slot,a in bank:
            value=prod_power(point,a)
            gradient=[]
            for i,m in enumerate(a):
                if not m:gradient.append(F(0));continue
                e=list(a);e[i]-=1
                gradient.append(m*prod_power(point,e))
            df=sum((u*v for u,v in zip(f,gradient,strict=True)),F(0))
            if typ=="scalar":out.append((df,))
            elif typ=="sink":out.append((value,))
            else:out.append(tuple((df if j==slot else 0)-jac[j][slot]*value for j in range(self.n)))
        return out

    def symbolic_columns(self,kind,bank):
        out=[]
        for typ,slot,a in bank:
            p=mono(a)
            if typ=="scalar":out.append((lie(self.field,p),))
            elif typ=="sink":out.append((p,))
            else:
                g=[{} for _ in range(self.n)];g[slot]=p
                out.append(tuple(bracket(self.field,g)))
        return out

    def compare_field(self,pred):
        require(len(pred)==self.n,"field dimension")
        difference=[add(a,b,-1) for a,b in zip(self.field,pred,strict=True)]
        return self.contrast(difference)

    def contrast(self,polys):
        d=max(map(degree,polys),default=0)
        if not any(polys):return None
        # Degree-dependent simplex, proved unisolvent; not a global bound.
        return next(pt for pt in monomials(self.n,d) if any(evaluate(p,pt) for p in polys))

    def proof_service(self,kind,bank):
        columns=self.symbolic_columns(kind,bank)
        def prove(relation,seen):
            polys=[{} for _ in columns[0]]
            for j,c in relation.items():
                for i,p in enumerate(columns[j]):polys[i]=add(polys[i],p,c)
            point=self.contrast(polys)
            if point is not None:
                require(all(not any(evaluate(p,x) for p in polys) for x in seen),"raw/symbolic disagreement")
                require(point not in seen,"nonfresh witness")
            scal,sink,vec=candidate_polys(self.n,bank,relation)
            return point,{"status":"PROVED" if point is None else "NOT_ZERO",
                          "source_sha256":self.identity,
                          "relation":[[j,str(c)] for j,c in relation.items()],
                          "candidate":{"scalar":wire(scal),"sink":wire(sink),"vector":[wire(p) for p in vec]},
                          "residual":[wire(p) for p in polys],
                          "witness":list(point) if point is not None else None}
        return prove
