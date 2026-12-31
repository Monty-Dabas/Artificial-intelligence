"""Exact replays: independent geometry baseline, analytic controls, public data pilot."""
import json,sys,random
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
from copy import deepcopy
from ..invariant.polynomial import require,add,scale,mul,var,constant,lie,wire,evaluate
from ..invariant.source import canonical
from ..uncertain.polytope import Feasible
from .audit import audit,parse
from .polytope import Region,dot
from .design import choose,ambiguity
from .fixtures import constant_motion,rotation,boxbod,bod_values
from .witness import grid_proposal,least_squares,check,flow,constant_minimax
from . import interval as I
ROOT=Path(__file__).parent
def digest(p):return sha256(p.read_bytes()).hexdigest()
def hash_result(r):return sha256(canonical(r).encode()).hexdigest()

def geometry_controls():
    rng=random.Random(31012026)
    count=0
    for n in (1,2,3,4):
        bb=tuple((F(-2),F(2)) for _ in range(n))
        for _ in range(8):
            r=Region(bb);rows=[]
            for j in range(4):
                a=tuple(F(rng.randrange(-2,3)) for _ in range(n))
                l,u=sorted((F(rng.randrange(-4,5)),F(rng.randrange(-4,5))))
                rows.append((a,l,u));r.slab(a,l,u,str(j))
                baseline=Feasible(bb,rows)
                require(r.vertices==baseline.vertices,"incremental clipping mismatch against exhaustive active sets")
                count+=1
    # Lower-dimensional polytope, redundant constraints, exact inconsistency.
    r=Region(((F(-1),F(1)),)*2);r.slab((F(1),F(1)),0,0,"equality")
    require(len(r.vertices)==2 and r.dimension()==1,"lower-dimensional clipping")
    for j in range(60):r.slab((F(1),F(0)),-2,2,"redundant"+str(j))
    require(len(r.vertices)==2,"redundant slabs altered polytope")
    r.slab((F(1),F(0)),0,0,"singleton");require(r.vertices==((F(0),F(0)),),"singleton lost")
    r.slab((F(1),F(0)),1,2,"contradict");require(not r.vertices,"inconsistency not excluded")
    return {"exhaustive_comparisons":count,"redundant_slabs":60,"lower_dimension_singleton_and_empty":True}

def design_controls():
    r=Region(((F(-2),F(2)),(F(-1),F(1))))
    r.slab((F(1),F(1)),F(-2),F(2),"coupled")
    q=(F(0),F(1))
    probes=[("irrelevant_high_gain",(F(100),F(0)),F(1,10)),("direct_target",(F(0),F(1)),F(1,10)),("mixed",(F(1),F(1)),F(1,10))]
    z=choose(r,q,probes)
    require(z["minimax_choice"]=="direct_target" and z["largest_raw_width_choice"]=="irrelevant_high_gain","target selection failed")
    require(next(p for p in z["probes"] if p["id"]=="direct_target")["worst_remaining_target_width"]=="1/5","noise floor")
    # Independent four-dimensional product-polytope optimization baseline.
    tests=[]
    for tag,row,e in probes+[("exact",(F(0),F(1)),F(0))]:
        v=Region(r.box+r.box)
        for a,b in r.rows:
            v.clip(a+(F(0),)*2,b,"left")
            v.clip((F(0),)*2+a,b,"right")
        v.slab(row+tuple(-x for x in row),-2*e,2*e,"shared")
        target=q+tuple(-x for x in q)
        expected=v.bounds(target)[1];result=ambiguity(r,q,row,e)
        require(F(result["worst_remaining_target_width"])==expected,"planar minimax mismatch against product polytope")
        tests.append({"id":tag,"product_optimum":str(expected)})
    z["product_baseline"]=tests
    return z

def controlled():
    one=constant_motion();c=audit(one);require(c["models"]["constant"]["train"]["region"]["vertices"]==[["2"]],"constant motion not exactly identified")
    rot=rotation();r=audit(rot)
    require(r["models"]["radial_wrong"]["train"]["region"]["status"]=="EXCLUDED","wrong radial survives")
    require(r["models"]["rotation"]["train_laws"]["dimension_including_constant"]==2,"rotation invariant lost")
    require(r["models"]["off_orbit"]["train_laws"]["dimension_including_constant"]==1 and r["shared_training_laws"]["dimension_including_constant"]==1,"hidden off-orbit ambiguity suppressed")
    require(r["design"]["minimax_choice"]=="off_orbit_far","wrong off-trajectory probe")
    _,_,_,models,_,_=parse(rot)
    model=models["off_orbit"]
    x,y=var(2,0),var(2,1);R=add(mul(x,x),mul(y,y));R1=add(R,constant(2,1),-1)
    f0=model.field((F(1),F(0)));f1=model.field((F(1),F(1,10)))
    for i,v in enumerate((x,y)):
        require(add(f1[i],f0[i],-1)==scale(mul(R1,v),F(1,10)),"off-orbit witness mismatch")
    require(not lie(f0,R) and lie(f1,R)==scale(mul(R1,R),F(1,5)),"hidden radial residual")
    # Exact analytical circle trajectory is shared for all beta;
    # both explicit witnesses retained in training and holdout.
    from .polytope import Region
    from .audit import refine
    _,_,domain,_,tr,reps=parse(rot)
    reg=Region(model.box);refine(model,reg,tr,reps,"train",domain)
    require(reg.contains((F(1),F(0))) and reg.contains((F(1),F(1,10))),"true analytic witness excluded by training")
    refine(model,reg,tr,reps,"heldout",domain)
    require(reg.contains((F(1),F(0))) and reg.contains((F(1),F(1,10))),"true analytic witness excluded by holdout")
    # Exact direct rate at (0,1) isolates damping without inferring clock.
    damp=deepcopy(rot);damp["models"]=[m for m in damp["models"] if m["id"]=="damped"];damp.pop("design")
    damp["rate_reports"]=[{"id":"damping_probe","partition":"train","state":[[0,0],[1,1]],"rate":[["1/2","3/2"],[0,0]]}]
    a=audit(damp)
    require(a["models"]["damped"]["train_laws"]["dimension_including_constant"]==2,"zero damping target not recovered")
    require(a["models"]["damped"]["train"]["region"]["parameter_bounds"][1]==["0","0"],"damping not exactly fixed")
    require(a["models"]["damped"]["train"]["region"]["affine_dimension"]==1,"clock ambiguity lost")
    # Positive report uncertainty does not force zero damping.
    damp["rate_reports"][0]["rate"][1]=["-1/1000","1/1000"];noisy=audit(damp)
    require(noisy["models"]["damped"]["train_laws"]["dimension_including_constant"]==1,"uncertain damping wrongly admitted invariant")
    # Holdout is prospective relative to training constraints.
    changed=deepcopy(one);changed["traces"][1]["samples"][1]["state"]=[[5,5]]
    cc=audit(changed)
    require(cc["models"]["constant"]["train"]==c["models"]["constant"]["train"] and cc["models"]["constant"]["heldout_status"]=="EXCLUDED_BY_HELDOUT","holdout mutated training")
    # A scalar reversal cannot be produced by any autonomous Lipschitz model.
    reversal=deepcopy(one);reversal["traces"]=[{"id":"reverse","partition":"train","samples":[{"t":"0","state":[[0,0]]},{"t":"1","state":[[2,2]]},{"t":"2","state":[[1,1]]}]}]
    rv=audit(reversal);require(rv["models"]["constant"]["train"]["region"]["status"]=="EXCLUDED","scalar reversal admitted")
    # No margin is not evidence against a model.
    no=deepcopy(rot);no.pop("design");no["domain"]=[["-1","1"],["-1","1"]]
    un=audit(no)
    require(un["models"]["rotation"]["train"]["unprocessed"] and un["models"]["rotation"]["train"]["region"]["status"]=="OUTER_NONEMPTY","unprocessed tube wrongly excluded")
    # Direct uncertain point/rate report cannot exclude a true coefficient.
    rat=deepcopy(one);rat["traces"]=[];rat["rate_reports"]=[{"id":"r","partition":"train","state":[[-1,1]],"rate":[["19/10","21/10"]]}]
    rr=audit(rat)
    require(rr["models"]["constant"]["train"]["region"]["parameter_bounds"]==[["19/10","21/10"]],"rate interval lost")
    def summarize(v):
        z={"input_sha256":v["input_sha256"],"full_output_sha256":hash_result(v),"models":{k:{"train_region":m["train"]["region"],"heldout_region":m["heldout"]["region"],"heldout_status":m["heldout_status"],"train_laws":m["train_laws"]} for k,m in v["models"].items()},"shared_training_laws":v["shared_training_laws"]}
        if "design" in v:z["design"]=v["design"]
        return z
    return {"constant":summarize(c),"rotation":summarize(r),"off_orbit":{"annihilator":wire(R1),"off_orbit_residual":wire(lie(f1,R)),"shared_analytic_trajectory":True},
            "exact_target_probe":summarize(a),"uncertain_target_probe":summarize(noisy),"heldout_leakage_control":True,
            "scalar_reversal_refusal":True,"unprocessed_tube_refusal":True,"rate_interval_test":True}

def pilot():
    values=bod_values();require(values==[(1,109),(2,149),(3,149),(5,191),(7,213),(10,224)],"NIST table transcription mismatch")
    reports={}
    for e in (0,5,10,20,30):
        r=audit(boxbod(F(e)));require(not r["physical_law_certified"] and r["evidence_status"]=="EXPLORATORY_SCENARIO_NOT_HARD_BOUNDS","empirical proof overclaim")
        reports[str(e)]={"input_sha256":r["input_sha256"],"result_sha256":hash_result(r),
                         "models":{k:{"train":v["train"]["region"]["status"],"holdout":v["heldout_status"],"train_parameter_bounds":v["train"]["region"]["parameter_bounds"]} for k,v in r["models"].items()}}
    require(reports["10"]["models"]["constant"]["train"]=="OUTER_NONEMPTY" and reports["10"]["models"]["constant"]["holdout"]=="EXCLUDED_BY_HELDOUT","heldout discrimination mismatch")
    train=[(F(t),(F(y),F(y))) for t,y in values[:4]]
    a,b,y0=grid_proposal(train)
    require((a,b,y0)==(F(50),F(-1,5),F(109)),"grid proposal drift")
    # All proposals use train only. Error radius 20 is an exploratory
    # scenario, explicitly NOT sourced from NIST metrology.
    samples=[(F(t),(F(y-20),F(y+20))) for t,y in values]
    results={}
    for tag,(p,q) in (("left_secant_OLS",least_squares(train,False)),("midpoint_secant_OLS",least_squares(train,True)),("fixed_grid_proposal",(a,b))):
        checks=check(p,q,y0,F(1),samples)
        results[tag]={"a_b":[str(p),str(q)],"initial_state":str(y0),"train_inside":all(x["inside"] for x in checks[:4]),"heldout_inside":all(x["inside"] for x in checks[4:]),"checks":checks}
    require(results["fixed_grid_proposal"]["train_inside"] and results["fixed_grid_proposal"]["heldout_inside"],"conditional trajectory witness no longer valid")
    require(not results["midpoint_secant_OLS"]["heldout_inside"],"baseline control changed")
    thresholds={"train":constant_minimax(values[:4]),"all":constant_minimax(values)}
    require(F(thresholds["train"]["minimum_uniform_half_width"])<=10<F(thresholds["all"]["minimum_uniform_half_width"])<=20,"constant minimax gate")
    dual_train=abs(F(149)-F(109+149,2))/2
    dual_all=abs(F(191)-F(5*109+4*224,9))/2
    require(dual_train==F(thresholds["train"]["minimum_uniform_half_width"]) and dual_all==F(thresholds["all"]["minimum_uniform_half_width"]),"interpolation lower bound does not match primal witness")
    thresholds["train"]["independent_interpolation_lower_bound"]=str(dual_train)
    thresholds["all"]["independent_interpolation_lower_bound"]=str(dual_all)
    return {"constant_rate_exact_minimax":thresholds,"provenance":"NIST/ITL StRD observed BoxBOD.dat, six published values","source_url":"https://www.itl.nist.gov/div898/strd/nls/data/LINKS/DATA/BoxBOD.dat",
            "sensitivity":reports,"train_days":[1,2,3,5],"heldout_days":[7,10],
            "witness_band_radius":"20 (hypothetical, not metrological)","proposals":results,
            "interpretation":"only compatibility under a chosen exploratory scalar-autonomous scenario; no physical law or validated uncertainty"}

def build():
    c=controlled();p=pilot();g=geometry_controls();d=design_controls()
    examples=json.loads((ROOT/"EXAMPLES.json").read_text());require(examples=={"constant":constant_motion(),"rotation":rotation(),"boxbod":boxbod(F(20))},"example fixture drift")
    bad=deepcopy(constant_motion());bad["traces"][0]["samples"][0]["t"]=0.0
    try:audit(bad)
    except ValueError:pass
    else:raise ValueError("float input admitted")
    return {"schema":"observation-first-replay/1","implementation_sha256":{k:digest(ROOT/k) for k in ("interval.py","polytope.py","model.py","design.py","audit.py","cli.py","witness.py","fixtures.py","replay.py","BOXBOD.csv","EXAMPLES.json")},
            "geometry":g,"design":d,"controlled":c,"public_measurement_pilot":p,"binary_float_refused":True,"physical_law_certified":False,"release_authorized":False}
if __name__=="__main__":
    p=ROOT/"CERTIFICATE.json";s=json.dumps(build(),sort_keys=True,indent=2)+"\n"
    if "--write" in sys.argv:p.write_text(s)
    else:
        require(s==p.read_text(),"certificate mismatch")
        r=json.loads(s);print(json.dumps({"status":"PASS","sha256":digest(p),"geometry_comparisons":r["geometry"]["exhaustive_comparisons"],"minimax_choice":r["design"]["minimax_choice"],"public_pilot":r["public_measurement_pilot"]["proposals"]["fixed_grid_proposal"]["heldout_inside"]},sort_keys=True))
