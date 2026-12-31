"""Deterministic exact source-free relation certificates; no asserts."""
import json,sys
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
from copy import deepcopy
from itertools import product
from ..invariant.polynomial import require,unwire,evaluate,monomials,prod_power,mul,add,var,constant
from ..invariant.exact import solve
from .fixtures import examples,circle
from .exact import audit,innovation
from .cli import run
ROOT=Path(__file__).parent
def digest(p):return sha256(p.read_bytes()).hexdigest()
def check(v,msg):require(v,msg)
def dims(r):
    return [r[k] for k in ("sample_stationary_dimension","sample_blind_dimension","trace_separating_quotient_dimension")]
def verify_basis(tr,n,d,r):
    mons=monomials(n,d);w=len(mons)
    E=[[prod_power(p,m) for m in mons] for v in tr.values() for p in v]
    D=[[prod_power(p,m)-prod_power(v[0],m) for m in mons] for v in tr.values() for p in v[1:]]
    _,rd=solve(D,[0]*len(D),w);_,re=solve(E,[0]*len(E),w)
    check(dims(r)==[w-rd,w-re,re-rd-1],"independent row ranks disagree")
    for q in r["sample_stationary_basis"]:
        p=unwire(q,n)
        check(all(len({evaluate(p,x) for x in v})==1 for v in tr.values()),"invalid stationary basis")
    for q in r["sample_blind_basis"]:
        p=unwire(q,n)
        check(all(evaluate(p,x)==0 for v in tr.values() for x in v),"invalid blind basis")
    for a in r["trace_separating_representatives"]:
        p=unwire(a["polynomial"],n);anchors=[evaluate(p,v[0]) for v in tr.values()]
        check([str(q-anchors[0]) for q in anchors[1:]]==a["anchor_signature"],"signature mismatch")
def build():
    ex=examples();check(json.loads((ROOT/"EXAMPLES.json").read_text())==ex,"fixture drift")
    r={k:run(v) for k,v in ex.items()}
    check(dims(r["circles"])==[2,0,1],"two-circle quotient mismatch")
    one=run({**ex["circles"],"traces":{"circle_1":circle(1)}})
    check(dims(one)==[2,1,0],"single circle blindness not removed")
    check(r["lift"]["heldout"]["representative_lifts"][0]["status"]=="REPRESENTATIVE_FAILS_CLASS_SURVIVES","lift missing")
    a=deepcopy(ex["lift"]);a["heldout"]["a"].append([0,1])
    excluded=run(a)
    check(excluded["heldout"]["representative_lifts"][0]["status"]=="CLASS_EXCLUDED_IN_JOINT_TRIAL","class not excluded")
    check(excluded["heldout"]["surviving_training_quotient_rank"]==0,"rank mismatch")
    # independently check lifted coefficient witness on all points and old anchors
    z=unwire(r["lift"]["heldout"]["representative_lifts"][0]["lift"],2)
    check(evaluate(z,[0,0])==evaluate(z,[1,1]) and evaluate(z,[1,0])==evaluate(z,[2,1]) and evaluate(z,[1,0])-evaluate(z,[0,0])==1,"invalid lift")
    check(r["noise"]["status"]=="ALL_NONCONSTANT_CANDIDATES_EXCLUDED" and r["noise"]["fixed_candidate"]["a"]["status"]=="EXCLUDED","uncertain negative control")
    check(r["exact_boxes"]["status"]=="NORMALIZED_OUTER_CANDIDATES_ONLY" and r["exact_boxes"]["fixed_candidate"]["circle_1"]["status"]=="SAMPLE_CONSTANT_FOR_ALL_STATES_IN_BOXES","box candidate mismatch")
    check(dims(r["boxbod"])==[7,6,0],"NIST training interpolation control")
    check(r["boxbod"]["heldout"]["joint_stationary_dimension"]==5 and r["boxbod"]["heldout"]["joint_sample_blind_dimension"]==4,"NIST heldout interpolation control")
    t={"a":[(0,0)],"b":[(1,0)]};u={"a":[(0,0),(0,1)],"b":[(1,0)]}
    updates=[innovation(t,"a",(0,1),2,1),innovation(u,"a",(1,0),2,1),innovation(t,"c",(0,1),2,1)]
    check([list(v.values())[:3] for v in updates]==[[-1,-1,0],[-1,0,-1],[0,-1,1]],"innovation cases")
    x=var(1,0);h=constant(1,1)
    for v in range(3):h=mul(h,add(x,constant(1,-v)))
    check(all(evaluate(h,[v])==0 for v in range(3)) and evaluate(h,[3])==6,"finite interpolation counterexample")
    # Exhaustive 2-point grouped controls over a 2x2 coordinate grid and both degrees.
    grid=list(product(range(2),repeat=2));count=0
    for a,b,c in product(grid,repeat=3):
        tr={"a":[a,b],"b":[c]}
        for d in (1,2):
            q=audit(tr,2,d);verify_basis(tr,2,d,q)
            for new in grid:innovation(tr,"a",new,2,d);innovation(tr,"c",new,2,d)
            count+=1
    for k in ("circles","lift","boxbod"):
        v=ex[k];tr={j:[tuple(map(F,x)) for x in p] for j,p in sorted(v["traces"].items())}
        verify_basis(tr,v["dimension"],v["degree"],r[k])
    for q in r.values():check(not q["physical_law_certified"] and not q["release_authorized"],"overclaim")
    # Rational zero-width charts should retain (1,1) exactly, independent of chart.
    for q in r["exact_boxes"]["charts"]:
        check(q["region"]["parameter_bounds"]==[["1","1"],["1","1"]],"projective chart lost exact witness")
    bad=deepcopy(ex["lift"]);bad["traces"]["a"][0][0]=0.0
    try:run(bad)
    except ValueError:pass
    else:raise ValueError("accepted float")
    return {"schema":"source-free-relations-replay/1","implementation_sha256":{k:digest(ROOT/k) for k in ("exact.py","uncertain.py","cli.py","fixtures.py","replay.py","EXAMPLES.json")},"examples":r,"single_circle":one,"excluded_lift":excluded,"rank_updates":updates,
            "independent_rank_cases":count,"finite_interpolation_counterexample":{"sample_values":[0,0,0],"off_sample_value":6},"float_refused":True,"physical_law_certified":False,"release_authorized":False}
if __name__=="__main__":
    p=ROOT/"CERTIFICATE.json";v=build();s=json.dumps(v,sort_keys=True,indent=2)+"\n"
    if "--write" in sys.argv:p.write_text(s)
    else:
        require(p.read_text()==s,"certificate mismatch")
        print(json.dumps({"status":"PASS","sha256":digest(p),"independent_rank_cases":v["independent_rank_cases"],"two_circle_dimensions":dims(v["examples"]["circles"]),"single_circle_dimensions":dims(v["single_circle"])},sort_keys=True))
