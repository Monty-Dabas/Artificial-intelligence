"""Exact uncertainty, observational design and law-admission controls."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import json,sys
from ..invariant.polynomial import require,mono,var,add,mul,scale,lie,wire
from .polytope import Feasible,dot,rank_rows,best_probe
from .discover import field,storage,probe_row,robust_kernel,coefficient_bounds,storage_status,residual_bound_on_box

ROOT=Path(__file__).parent
def digest(p):return sha256(p.read_bytes()).hexdigest()
def vec(a):return [str(v) for v in a]
def record(p):
    return {"status":p.status,"vertices":[vec(v) for v in p.vertices],
            "affine_dimension":p.affine_dimension() if p.vertices else None}
def measure(region,point,true,epsilon=0):
    row=probe_row(point);v=dot(row,true)
    return region.refine(row,v-epsilon,v+epsilon)

def build():
    # Verify the full symbolic parameter identity, not just vertices:
    x,y,k,a,g=[var(5,i) for i in range(5)]
    E=add(add(mul(y,y),mul(k,mul(x,x))),scale(mul(a,mul(mul(x,x),mul(x,x))),F(1,2)))
    system=[y,scale(add(add(mul(k,x),mul(a,mul(x,mul(x,x)))),mul(g,y)),-1),{},{},{}]
    require(lie(system,E)==scale(mul(g,mul(y,y)),-2),"parametric identity failed")

    true=(F(1),F(1),F(0));prior=Feasible([(0,2),(0,2),(-1,1)])
    bank=[((1,0),probe_row((1,0))),((-1,0),probe_row((-1,0))),((2,0),probe_row((2,0))),((0,2),probe_row((0,2)))]
    require(rank_rows([r for _,r in bank])==3,"candidate bank blind")
    p=prior;trace=[]
    while p.affine_dimension():
        width,pt,row,lo,hi=best_probe(p,bank)
        require(width>0,"no resolving probe")
        r=measure(p,pt,true)
        require(r.affine_dimension()<p.affine_dimension() and all(p.contains(v) for v in r.vertices),"invalid refinement")
        trace.append({"probe":list(pt),"response_width":str(width),"response_interval":[str(lo),str(hi)],
                      "actual_report":str(dot(row,true)),"before":record(p),"after":record(r)})
        p=r
    require(p.vertices==(true,) and len(trace)==3,"exact adaptive reconstruction")
    fixed=prior;fixed_trace=[]
    for pt,row in bank:
        nxt=measure(fixed,pt,true)
        fixed_trace.append({"probe":list(pt),"dimension_before":fixed.affine_dimension(),"dimension_after":nxt.affine_dimension()})
        fixed=nxt
        if fixed.vertices==(true,):break
    require(len(fixed_trace)==4 and fixed.vertices==p.vertices,"matched fixed baseline")

    designed=prior
    for pt in ((1,0),(2,0),(0,2)):designed=measure(designed,pt,true)
    require(designed.vertices==p.vertices,"rank-aware fixed design differs")
    # Target-specific recognition: damping zero is enough to certify the
    # parametric conservation family, even with the potential unidentified.
    target_only=measure(prior,(0,2),true)
    require(target_only.affine_dimension()==2 and storage_status(target_only)["status"]=="CONSERVATIVE_FAMILY",
            "target-specific adaptive recognition failed")
    require(robust_kernel(target_only,4)["dimension"]==1,"parametric family mistaken for fixed law")

    # A negative probe budget with exact observations leaves genuine ambiguity.
    blind=measure(measure(prior,(1,0),true),(-1,0),true)
    require(blind.affine_dimension()==2,"dependent probes wrongly identified source")
    # Noiseless source known versus arbitrarily small uncertainty in damping.
    tiny=F(1,10**12)
    exact=Feasible([(1,1),(1,1),(0,0)])
    ambiguous=Feasible([(1,1),(1,1),(-tiny,tiny)])
    dissipative=Feasible([(1,1),(1,1),(tiny,2*tiny)])
    degrees=(2,4,8)
    known={str(d):robust_kernel(exact,d) for d in degrees}
    uncertain={str(d):robust_kernel(ambiguous,d) for d in degrees}
    require([known[str(d)]["dimension"] for d in degrees]==[1,2,3],"known invariant dimensions")
    require(all(k["dimension"]==1 for k in uncertain.values()),"tiny uncertainty was mistaken for exactness")
    e=storage(true);bounds=coefficient_bounds(ambiguous,e)
    require(bounds==[{"power":[0,2],"min":str(-2*tiny),"max":str(2*tiny),
                      "min_at":["1","1",str(tiny)],"max_at":["1","1",str(-tiny)]}],"residual bounds")
    box=[(-2,2),(-3,3)]
    bound=residual_bound_on_box(bounds,box);require(bound==18*tiny,"state box bound")
    require(storage_status(ambiguous)["status"]=="SIGN_UNRESOLVED","uncertain sign wrongly admitted")
    require(storage_status(dissipative)["status"]=="STRICT_LOSS_WHEN_Y_NONZERO","dissipation missed")
    require(storage_status(exact)["status"]=="CONSERVATIVE_FAMILY","exact conservative member")

    # Interval reports: preserve all feasible parameters, do not fit and silently round.
    noisy=prior;noisy_trace=[];used=set();err=F(1,100)
    for _ in range(len(bank)):
        width,pt,row,lo,hi=best_probe(noisy,[(pt,r) for pt,r in bank if pt not in used])
        used.add(pt);next_=measure(noisy,pt,true,err)
        require(next_.contains(true) and all(noisy.contains(v) for v in next_.vertices),"unsound noisy refinement")
        noisy_trace.append({"probe":list(pt),"width":str(width),"state":record(next_)})
        noisy=next_
    require(noisy.affine_dimension()==3 and len(noisy.vertices)>1,"noise was converted to exact")
    noisy_bounds=coefficient_bounds(noisy,e)
    require(noisy_bounds and robust_kernel(noisy,4)["dimension"]==1,"nominal law admitted for entire set")
    # False input reports contradict the prior even if active rows are dependent.
    invalid=prior.refine((1,0,0),3,3)
    require(invalid.status=="INCONSISTENT","contradiction not refused")
    try:robust_kernel(invalid,4)
    except ValueError:refused=True
    else:raise ValueError("empty model made a vacuous exact law")
    try:prior.refine((1,0,0),0.1,1)
    except ValueError:float_refused=True
    else:raise ValueError("inexact measurement accepted")
    return {"schema":"uncertain-recognition-laws/1","implementation_sha256":{k:digest(ROOT/k) for k in ("polytope.py","discover.py","replay.py","cli.py")},
        "source_family":"dx=y; dy=-k*x-a*x^3-g*y", "parametric_identity":wire(lie(system,E)),
        "adaptive_noise_free":{"prior":record(prior),"trace":trace,"final":record(p),"queries":len(trace)},
        "fixed_noise_free":{"trace":fixed_trace,"queries":len(fixed_trace),"rank_aware_queries":3,"rank_aware_final":record(designed)},
        "target_only":{"queries":1,"probe":[0,2],"region":record(target_only),"storage":storage_status(target_only),"fixed_laws":robust_kernel(target_only,4)},
        "blind_exact":record(blind),"known":known,"tiny_ambiguous":uncertain,
        "tiny_ambiguity":{"epsilon":str(tiny),"coefficient_bounds":bounds,"box":[vec(x) for x in box],"absolute_residual_bound":str(bound),"storage":storage_status(ambiguous)},
        "strict_loss":storage_status(dissipative),"conservative":storage_status(exact),
        "noisy":{"error_each":str(err),"trace":noisy_trace,"final":record(noisy),"nominal_energy_residual":noisy_bounds,"common_laws":robust_kernel(noisy,4)},
        "negative_controls":{"inconsistent":record(invalid),"inconsistent_refused":refused,"float_refused":float_refused},
        "release_authorized":False}

if __name__=="__main__":
    p=ROOT/"CERTIFICATE.json";out=json.dumps(build(),sort_keys=True,indent=2)+"\n"
    if "--write" in sys.argv:p.write_text(out)
    else:
        require(p.read_text()==out,"certificate mismatch")
        r=json.loads(out)
        print(json.dumps({"status":"PASS","sha256":digest(p),"adaptive_queries":r["adaptive_noise_free"]["queries"],"fixed_queries":r["fixed_noise_free"]["queries"],"noisy_dimension":r["noisy"]["final"]["affine_dimension"],"tiny_ambiguity":r["tiny_ambiguity"]["storage"],"common_invariants":{d:k["dimension"] for d,k in r["tiny_ambiguous"].items()}},sort_keys=True))
