"""Exact adaptive Euler-residual discovery of local density/flux laws."""
from fractions import Fraction as F
from hashlib import sha256
from ..invariant.source import canonical
from ..invariant.polynomial import require,mono,add,scale,evaluate
from ..invariant.exact import columns_kernel
from .jets import N,basis,dx,evolve,euler,compact,witness

def linear_combination(columns,rel):
    z={}
    for i,c in rel.items():z=add(z,columns[i],c)
    return z

class Source:
    def __init__(self,K,w,through=False):
        self.K=K;self.w=w;self.through=through;self.mons=basis(w,through)
        require(0<len(self.mons)<=160,"density candidate budget")
        self.densities=[mono(m) for m in self.mons]
        self.actions=[evolve(p,K) for p in self.densities]
        self.residuals=[euler(p) for p in self.actions]
        self.identity=sha256(canonical({"source":compact(K),"jet_variables":N}).encode()).hexdigest()
    def raw(self,point):
        # Declared synthetic formal-jet report, not a physical sensor.
        return [evaluate(p,point) for p in self.residuals]
    def proof(self,relation,seen):
        r=linear_combination(self.residuals,relation)
        if r:
            pt=witness(r)
            require(pt not in seen and all(not evaluate(r,p) for p in seen),"observed source mismatch")
        else:pt=None
        return pt,{"relation":[[i,str(c)] for i,c in relation.items()],"source_sha256":self.identity,"residual":compact(r)}

def discover(width,raw,proof=None):
    cols=[{} for _ in range(width)];seen=[];trace=[];memo={}
    def acquire(pt):
        require(pt not in seen,"duplicated observation")
        values=raw(pt)
        require(len(values)==width and all(type(x) is int or isinstance(x,F) for x in values),"invalid raw jet response")
        for i,x in enumerate(values):
            if x:cols[i][len(seen)]=F(x)
        seen.append(pt)
    acquire((0,)*N)
    if proof is None:return {"status":"PROVISIONAL","points":seen,"relations":[]}
    while True:
        ind,rels=columns_kernel(cols)
        changed=False
        for rel in rels:
            key=tuple(rel.items())
            if key in memo:continue
            pt,p=proof(rel,tuple(seen))
            require(p["relation"]==[[i,str(c)] for i,c in rel.items()],"misbound proof")
            if pt is None:
                require(not p["residual"],"bad exact proof")
                memo[key]=p
            else:
                require(p["residual"],"missing nonzero residual")
                acquire(pt)
                v=sum((c*cols[i].get(len(seen)-1,0) for i,c in rel.items()),F(0))
                after=len(columns_kernel(cols)[0]);require(v and after>len(ind),"no rank increase")
                trace.append({"rank_before":len(ind),"rank_after":after,"point":pt,"contrast":str(v),"proof":p})
                changed=True;break
        if not changed:break
    return {"status":"EXACT_DENSITY_KERNEL","points":seen,"rank":len(ind),"independent":ind,
            "relations":[memo[tuple(r.items())] for r in rels],"trace":trace}

def decode(p):
    return {int(i):F(c) for i,c in p["relation"]}

def flux(p,K,w):
    """Solve D_x J = D_t rho in a finite weight-complete flux bank."""
    target=evolve(p,K)
    if not target:return {}
    # Source terms in the specified fixtures increase density weight by <=3.
    candidates=[mono(m) for m in basis(w+2,True)]
    cols=[dx(q) for q in candidates]
    ind,rels=columns_kernel(cols+[target])
    require(len(cols) not in ind,"Euler zero but exact flux not recovered")
    r=next(r for r in rels if len(cols) in r)
    J=linear_combination(candidates,{i:-F(c)/r[len(cols)] for i,c in r.items() if i!=len(cols)})
    require(dx(J)==target,"flux identity failed")
    return J

def classify(src,report):
    require(report["status"]=="EXACT_DENSITY_KERNEL","source proof required")
    laws=[linear_combination(src.densities,decode(p)) for p in report["relations"]]
    signatures=[euler(p) for p in laws]
    inds,_=columns_kernel(signatures)
    selected=[]
    for i in inds:
        p=laws[i];J=flux(p,src.K,src.w)
        selected.append({"density":compact(p),"flux":compact(J),"variational_signature":compact(signatures[i]),
                         "source_sha256":src.identity})
    return {"kernel_dimension":len(laws),"nontrivial_dimension":len(inds),
            "trivial_dimension":len(laws)-len(inds),"laws":selected}

def learn_generator(raw,compare,max_weight=6):
    """Recover an unknown weighted differential polynomial from exact jet values."""
    from ..invariant.exact import solve
    from .jets import weighted
    require(type(max_weight) is int and 2<=max_weight<=12,"generator weight budget")
    points=[];values=[];trace=[]
    def acquire(pt):
        require(pt not in points,"repeated jet")
        value=raw(pt);require(type(value) is int or isinstance(value,F),"raw field response must be exact")
        points.append(pt);values.append(F(value))
    acquire((0,)*N)
    if compare is None:return {"status":"PROVISIONAL","points":points,"field":None}
    for w in range(max_weight+1):
        candidates=[mono(m) for d in range(w+1) for m in weighted(d)]
        if not candidates:continue
        while True:
            a=[[evaluate(c,p) for c in candidates] for p in points]
            coeff,rank=solve(a,values,len(candidates))
            if coeff is None:
                trace.append({"weight":w,"status":"INCONSISTENT_TRIAL","observations":len(points)})
                break
            if rank<len(candidates):
                _,relations=columns_kernel([{i:v for i,v in enumerate(col) if v} for col in zip(*a,strict=True)])
                require(relations,"missing trial nullspace")
                p=linear_combination(candidates,relations[0]);pt=witness(p)
                acquire(pt);continue
            K=linear_combination(candidates,{i:c for i,c in enumerate(coeff) if c})
            pt,proof=compare(K,tuple(points))
            if pt is None:
                require(not proof["residual"],"generator proof not exact")
                return {"status":"EXACT_GENERATOR","weight":w,"field":compact(K),"points":points,
                        "reports":[str(v) for v in values],"trace":trace,"proof":proof}
            require(proof["residual"],"generator contrast missing")
            expected=evaluate(K,pt);acquire(pt)
            require(expected!=values[-1],"generator contrast not witnessed")
            trace.append({"weight":w,"status":"EXACT_CONTRAST","point":pt,"candidate":compact(K),"proof":proof})
    return {"status":"WEIGHT_BUDGET_EXHAUSTED","points":points,"trace":trace,"field":None}

def generator_source(K):
    def raw(pt):return evaluate(K,pt)
    def compare(candidate,seen):
        r=add(K,candidate,-1)
        if r:
            pt=witness(r)
            require(pt not in seen and all(evaluate(r,p)==0 for p in seen),"generator source mismatch")
        else:pt=None
        return pt,{"residual":compact(r),"source_sha256":sha256(canonical(compact(K)).encode()).hexdigest()}
    return raw,compare
