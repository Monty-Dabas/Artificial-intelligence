"""Typed, bounded, user-supplied mathematical source dispatch; no executable input."""
import json
from hashlib import sha256
from fractions import Fraction as F
from pathlib import Path
from ..invariant.polynomial import require,unwire,degree,wire,scale,mono,evaluate
from ..invariant.source import Source,basis,canonical
from ..invariant.discover import discover,learn_field
from ..rational.exterior import WedgeSource,discover as wedge_discover,search_ratios
from ..field.jets import N,compact
from ..field.discover import Source as FieldSource,discover as field_discover,classify as field_classify,generator_source,learn_generator
from ..integrability.discriminator import classify as classify_gkdv,source as gkdv_source,learn_function
from ..uncertain.polytope import Feasible
from ..uncertain.discover import probe_row,robust_kernel,storage_status

def unique(items):
    d={}
    for k,v in items:
        require(k not in d,"duplicate JSON key")
        d[k]=v
    return d

def load(path):
    data=Path(path).read_bytes();require(len(data)<=65536,"input size budget")
    return json.loads(data,object_pairs_hook=unique)

def integer(x,lo,hi):
    require(type(x) is int and lo<=x<=hi,"invalid integer or budget")
    return x

def exact(x):
    require(type(x) in (int,str) and len(str(x))<=200,"exact rational coefficient required")
    v=F(x)
    require(abs(v.numerator).bit_length()<=512 and v.denominator.bit_length()<=512,"rational resource budget")
    return v

def keys(x,required,optional=()):
    require(type(x) is dict and set(required)<=set(x)<=set(required)|set(optional),"unknown or missing profile field")

def jet_poly(terms):
    require(type(terms) is list and len(terms)<=128,"jet term budget")
    out={}
    for record in terms:
        require(type(record) is list and len(record)==2,"invalid jet term")
        slots,c=record
        require(type(slots) is list and len(slots)<=N,"bad slot list")
        m=[0]*N;used=set()
        for j,k in slots:
            j=integer(j,0,N-1);k=integer(k,1,12)
            require(j not in used,"duplicate jet slot")
            used.add(j);m[j]=k
        m=tuple(m);v=exact(c)
        require(v and m not in out,"zero or duplicate polynomial term")
        out[m]=v
    return out

def ops(value,allowed):
    require(type(value) is list and value and all(type(x) is str and x in allowed for x in value) and len(set(value))==len(value),"invalid operation list")
    return value

def ode(spec,raw):
    keys(spec,("schema","kind","dimension","field","operations"),("degree","sink_degree","mode"))
    n=integer(spec["dimension"],1,4)
    require(type(spec["field"]) is list and len(spec["field"])==n,"dimension mismatch")
    f=[unwire(v,n) for v in spec["field"]]
    require(all(degree(p)<=6 for p in f),"source degree budget")
    src=Source(f);d=integer(spec.get("degree",4),0,6);sink=integer(spec.get("sink_degree",0),0,3)
    result={}
    for op in ops(spec["operations"],{"field","invariant","symmetry","balance","rational"}):
        if op=="field":result[op]=learn_field(n,lambda p:src.jet(p)[0],None if raw else src.compare_field,d)
        elif op=="rational":
            s=WedgeSource(src,d)
            r=wedge_discover(n,d,s.raw,None if raw else s.proof)
            if not raw:r["ratio_search"]=search_ratios(src,s.mons,s.pairs,r["wedge_laws"])
            result[op]=r
        else:
            bank=basis(n,d,op,sink)
            result[op]=discover(n,d,op,src.raw,None if raw else src.proof_service(op,bank),sink)
    return {"source_sha256":src.identity,"results":result}

def pde(spec,raw):
    keys(spec,("schema","kind","generator","operations"),("weight","through","mode"))
    K=jet_poly(spec["generator"])
    require(K and all(0<sum(m) and sum((i+2)*v for i,v in enumerate(m))<=5 for m in K),"PDE source must have weights 1..5, no constant")
    w=integer(spec.get("weight",8),2,12);through=spec.get("through",False);require(type(through) is bool,"invalid through flag")
    result={}
    for op in ops(spec["operations"],{"field","density"}):
        if op=="field":
            a,b=generator_source(K);result[op]=learn_generator(a,None if raw else b,min(w,12))
        else:
            s=FieldSource(K,w,through);r=field_discover(len(s.mons),s.raw,None if raw else s.proof)
            if not raw:r["quotient"]=field_classify(s,r)
            result[op]=r
    return {"source_sha256":sha256(canonical({"jet_variables":N,"source":compact(K)}).encode()).hexdigest(),"results":result}

def gkdv(spec,raw):
    keys(spec,("schema","kind","nonlinearity"),("dispersion","mode"))
    f=jet_poly(spec["nonlinearity"])
    require(degree(f)<=8 and all(not any(m[1:]) for m in f),"need polynomial in u0 of degree <=8")
    b=exact(spec.get("dispersion",1));require(b,"nonzero dispersion required")
    normalized=scale(f,1/b)
    def report(x):return evaluate(normalized,(x,)+(0,)*(N-1))
    from ..invariant.polynomial import add
    def compare(p,seen):
        r=add(normalized,p,-1)
        if not r:return None,{"residual":[]}
        x=next(x for x in range(degree(r)+1) if evaluate(r,(x,)+(0,)*(N-1)))
        require(x not in seen,"source report mismatch")
        return x,{"residual":compact(r)}
    learned=learn_function(report,None if raw else compare,8)
    result=({"recognition":learned[0],"normalized_classification":classify_gkdv(learned[1])} if isinstance(learned,tuple) else {"recognition":learned})
    return {"source_sha256":sha256(canonical({"dispersion":str(b),"nonlinearity":compact(f)}).encode()).hexdigest(),
            "dispersion":str(b),"flux_scaling":"multiply normalized flux by dispersion for actual source","results":result}

def uncertain(spec,raw):
    keys(spec,("schema","kind","box","observations"),("degree","mode"))
    require(not raw,"uncertain source requires declared interval evidence")
    require(type(spec["box"]) is list and len(spec["box"])==3,"three parameter bounds required")
    require(all(type(row) is list and len(row)==2 for row in spec["box"]),"box rows must be rational pairs")
    box=[[exact(x) for x in row] for row in spec["box"]]
    require(type(spec["observations"]) is list and len(spec["observations"])<=12,"report budget")
    reports=[]
    for row in spec["observations"]:
        keys(row,("point","lo","hi"));p=row["point"]
        require(type(p) is list and len(p)==2,"invalid probe")
        reports.append((probe_row([exact(x) for x in p]),exact(row["lo"]),exact(row["hi"])))
    region=Feasible(box,reports)
    result={"status":region.status,"vertices":[[str(x) for x in v] for v in region.vertices]}
    if region.vertices:
        result.update(affine_dimension=region.affine_dimension(),common_laws=robust_kernel(region,integer(spec.get("degree",4),0,6)),parametric_storage=storage_status(region))
    return {"source_sha256":sha256(canonical({"box":[[str(x) for x in r] for r in box],"reports":[[[str(x) for x in v],str(l),str(h)] for v,l,h in reports]}).encode()).hexdigest(),"results":result}

def audit(spec):
    require(type(spec) is dict and spec.get("schema")=="recognition-law-lab/1","invalid profile schema")
    kind=spec.get("kind");mode=spec.get("mode","declared_exact")
    require(type(mode) is str and mode in ("declared_exact","raw_only"),"evidence mode")
    table={"ode":ode,"pde":pde,"generalized_kdv":gkdv,"uncertain_oscillator":uncertain}
    require(type(kind) is str and kind in table,"unsupported source profile")
    result=table[kind](spec,mode=="raw_only")
    return dict(result,schema="recognition-law-lab-result/1",input_sha256=sha256(canonical(spec).encode()).hexdigest(),kind=kind,mode=mode,
          evidence_basis="declared mathematical source; not authenticated experimental evidence",release_authorized=False)
