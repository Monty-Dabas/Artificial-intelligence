"""Strict JSON observation contract, library exclusion and conditional common laws."""
import json
from hashlib import sha256
from pathlib import Path
from fractions import Fraction as F
from ..invariant.polynomial import require,unwire,degree,monomials,mono,lie,wire
from ..invariant.exact import columns_kernel
from ..invariant.source import canonical
from ..lab.engine import exact,keys,integer,unique
from .interval import iv,wire as iw
from .polytope import Region
from .model import Model
from .design import choose

def load(path):
    data=Path(path).read_bytes();require(len(data)<=262144,"input size budget")
    return json.loads(data,object_pairs_hook=unique)

def state(x,n):require(type(x) is list and len(x)==n,"state dimension");return tuple(iv(t) for t in x)

def parse(spec):
    keys(spec,("schema","dimension","contract","domain","models","traces"),("rate_reports","law_degree","design"))
    require(spec["schema"]=="recognition-observation-lab/1","schema")
    n=integer(spec["dimension"],1,3);d=integer(spec.get("law_degree",2),0,4)
    con=spec["contract"];keys(con,("kind","provenance","notes","units"))
    require(con["kind"] in ("exploratory","declared_hard_bounds"),"evidence mode")
    require(all(type(con[x]) is str and con[x].strip() and len(con[x])<=3000 for x in ("provenance","notes")),"provenance and explicit contract notes required")
    require(type(con["units"]) is list and len(con["units"])==n+1 and all(type(x) is str and x for x in con["units"]),"state and time unit labels required")
    domain=state(spec["domain"],n)
    require(type(spec["models"]) is list and 1<=len(spec["models"])<=12,"model budget")
    models={}
    for m in spec["models"]:
        keys(m,("id","basis","box"))
        tag=m["id"];require(type(tag) is str and tag and tag not in models and len(tag)<=60,"model id")
        require(type(m["basis"]) is list and 1<=len(m["basis"])<=4,"basis count")
        basis=[]
        for b in m["basis"]:
            require(type(b) is list and len(b)==n,"basis dimension")
            fields=[unwire(v,n) for v in b]
            require(all(degree(p)<=4 and len(p)<=40 for p in fields),"basis polynomial budget")
            basis.append(fields)
        box=state(m["box"],len(basis));models[tag]=Model(basis,box)
    require(type(spec["traces"]) is list and len(spec["traces"])<=12,"trace budget")
    traces=[];used=set();count=0
    for tr in spec["traces"]:
        keys(tr,("id","partition","samples"))
        require(type(tr["id"]) is str and tr["id"] and tr["id"] not in used,"trace id")
        used.add(tr["id"]);require(tr["partition"] in ("train","heldout"),"partition")
        require(type(tr["samples"]) is list and len(tr["samples"])>=2,"need two snapshots")
        samples=[]
        for s in tr["samples"]:
            keys(s,("t","state"));p=(exact(s["t"]),state(s["state"],n))
            require(not samples or p[0]>samples[-1][0],"strictly increasing time required")
            require(all(x[0]<=y[0]<=y[1]<=x[1] for x,y in zip(domain,p[1],strict=True)),"snapshot outside declared domain")
            samples.append(p)
        count+=len(samples);traces.append((tr["id"],tr["partition"],samples))
    reports=[]
    require(type(spec.get("rate_reports",[])) is list,"rate report list")
    for r in spec.get("rate_reports",[]):
        keys(r,("id","partition","state","rate"))
        require(type(r["id"]) is str and r["id"] and r["id"] not in used,"rate report id")
        used.add(r["id"]);require(r["partition"] in ("train","heldout"),"partition")
        s=state(r["state"],n);require(all(x[0]<=y[0]<=y[1]<=x[1] for x,y in zip(domain,s,strict=True)),"rate state outside domain")
        reports.append((r["id"],r["partition"],s,state(r["rate"],n)))
    require(count+len(reports)<=100 and (any(p=="train" for _,p,_ in traces) or any(p=="train" for _,p,_,_ in reports)),"measurement budget or no training data")
    return n,d,domain,models,traces,reports

def scalar_obstruction(samples):
    # A scalar autonomous continuous trajectory cannot reverse direction.
    up=down=None
    for i,(_,a) in enumerate(samples):
        for j in range(i+1,len(samples)):
            b=samples[j][1]
            if a[0][0]>b[0][1] and up is None:up=[i,j]
            if a[0][1]<b[0][0] and down is None:down=[i,j]
    return {"nondecreasing_conflict":up,"nonincreasing_conflict":down} if up is not None and down is not None else None

def refine(model,region,traces,reports,partition,domain):
    measurements=[];unresolved=[]
    def apply(rows,label):
        for name,a,lo,hi,eps in rows:
            if not region.vertices:break
            measurements.append({"id":label+":"+name,"row":[str(q) for q in a],"interval":[str(lo),str(hi)],"added_error":str(eps)})
            region.slab(a,lo,hi,label+":"+name)
    for tag,part,samples in traces:
        if part!=partition or not region.vertices:continue
        if model.n==1:
            obstruction=scalar_obstruction(samples)
            if obstruction:
                measurements.append({"id":tag,"scalar_autonomy_contradiction":obstruction})
                region.slab((F(0),)*model.p,F(1),F(1),tag+":scalar_reversal")
                break
        for i,((t,x),(s,y)) in enumerate(zip(samples,samples[1:])):
            if not region.vertices:break
            try:rows,method,tube=model.trajectory_constraints(x,y,s-t,domain)
            except ValueError as e:
                if not str(e).startswith("domain-tube margin insufficient"):raise
                unresolved.append({"id":tag+":"+str(i),"reason":str(e)});continue
            measurements.append({"id":tag+":"+str(i),"tube_method":method,"tube":[iw(v) for v in tube]})
            apply(rows,tag+":"+str(i))
    for tag,part,s,r in reports:
        if part==partition and region.vertices:apply(model.rate_constraints(s,r),tag)
    return {"necessary_constraints":measurements,"unprocessed":unresolved,"region":region.report()}

def union_kernel(models,regions,n,d):
    mons=monomials(n,d);require(len(mons)<=80,"law basis budget")
    fields=[m.field(v) for k,m in models.items() for v in regions[k].vertices]
    if not fields:return {"status":"NO_COMPATIBLE_OUTER_MODELS","laws":[]}
    cols=[{(i,k):c for i,f in enumerate(fields) for k,c in lie(f,mono(m)).items()} for m in mons]
    _,rels=columns_kernel(cols)
    laws=[]
    for r in rels:
        p={mons[i]:F(c) for i,c in r.items()};require(all(not lie(f,p) for f in fields),"common law failed")
        laws.append(wire(p))
    return {"status":"CONDITIONAL_COMMON_LAWS","dimension_including_constant":len(laws),"laws":laws,
            "scope":"only named source library, declared interval contract and polynomial trial degree; no claim of an unrestricted physical law"}

def audit(spec):
    n,d,domain,models,traces,reports=parse(spec)
    result={};regions={}
    for tag,m in models.items():
        train=Region(m.box);a=refine(m,train,traces,reports,"train",domain)
        regions[tag]=train
        hold=train.copy();b=refine(m,hold,traces,reports,"heldout",domain)
        has_holdout=any(p=="heldout" for _,p,_ in traces) or any(p=="heldout" for _,p,_,_ in reports)
        valid=("NOT_EVALUATED_TRAIN_EXCLUDED" if not train.vertices else "NO_HELDOUT_REPORTS" if not has_holdout else
               "EXCLUDED_BY_HELDOUT" if not hold.vertices else "UNRESOLVED_HELDOUT_TUBE" if b["unprocessed"] else "NOT_EXCLUDED_BY_HELDOUT_NECESSARY_TEST")
        result[tag]={"training_status":"EXCLUDED" if not train.vertices else "OUTER_NONEMPTY_PARTIAL_TUBE" if a["unprocessed"] else "OUTER_NONEMPTY_NECESSARY_TEST","train":a,"heldout":b,"heldout_status":valid,"train_laws":m.invariants(train,d) if train.vertices else None}
    out={"schema":"recognition-observation-result/1","input_sha256":sha256(canonical(spec).encode()).hexdigest(),"contract":spec["contract"],
         "evidence_status":"EXPLORATORY_SCENARIO_NOT_HARD_BOUNDS" if spec["contract"]["kind"]=="exploratory" else "CONDITIONAL_ON_DECLARED_UNVERIFIED_HARD_BOUNDS",
         "models":result,"shared_training_laws":union_kernel(models,regions,n,d),"physical_law_certified":False,"release_authorized":False,
         "outer_set_warning":"nonempty necessary-condition outer sets do not imply that any true trajectory exists"}
    if "design" in spec:
        design=spec["design"];keys(design,("model_id","target","probes"))
        tag=design["model_id"];require(tag in models and regions[tag].vertices,"design requires nonempty training model")
        m=models[tag];q=tuple(map(exact,design["target"]));require(len(q)==m.p,"target dimension")
        probes=[];seen=set()
        for p in design["probes"]:
            keys(p,("id","state","component","noise_radius"));require(type(p["id"]) is str and p["id"] and p["id"] not in seen,"probe id")
            seen.add(p["id"]);x=tuple(map(exact,p["state"]));require(len(x)==n and all(l<=z<=u for z,(l,u) in zip(x,domain,strict=True)),"probe state outside domain")
            i=integer(p["component"],0,n-1)
            from ..invariant.polynomial import evaluate
            r=tuple(evaluate(b[i],x) for b in m.basis)
            e=exact(p["noise_radius"]);require(e>=0,"negative noise")
            probes.append((p["id"],r,e))
        out["design"]=choose(regions[tag],q,probes)
    return out
