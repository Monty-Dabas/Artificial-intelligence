"""Replay existing observed fixtures and exact streaming/batch comparisons."""
from fractions import Fraction as F
from itertools import product
from hashlib import sha256
import json
from pathlib import Path
from .streaming import StreamingRelations
from .fixtures import examples
from .exact import audit, evaluate_rows, diff
from ..invariant.polynomial import require

def compare(tr,n,d):
    stream=StreamingRelations(n,d)
    for name,points in tr.items():
        for p in points:
            stream.observe(name,p)
    result=stream.report()
    batch=audit(tr,n,d)
    for k in ("sample_stationary_dimension","sample_blind_dimension","trace_separating_quotient_dimension"):
        require(result[k]==batch[k],"dimension mismatch")
    w=len(stream.mons)
    for rows in tr.values():
        evals=evaluate_rows(stream.mons,rows)
        for e in evals:
            require(not any(stream.E.reduce(e)),"lost evaluation row")
        for e in evals[1:]:
            require(not any(stream.D.reduce(diff(e,evals[0]))),"lost difference row")
    # Every retained basis is constructed by elementary operations on input rows;
    # identical row spans plus exact ranks imply identical kernels.
    require(result["basis_rows"]<=result["full_rows"] and result["basis_rows"]<=2*w,"row budget")
    return {k:result[k] for k in ("full_rows","basis_rows","anchor_rows","sample_stationary_dimension","sample_blind_dimension","trace_separating_quotient_dimension")}

def build():
    outputs={}
    for name,v in examples().items():
        if v["mode"]!="exact_points":continue
        tr={k:[tuple(map(F,p)) for p in pts] for k,pts in sorted(v["traces"].items())}
        outputs[name]=compare(tr,v["dimension"],v["degree"])
        if v.get("heldout"):
            joined={k:pts+[tuple(map(F,p)) for p in v["heldout"].get(k,[])] for k,pts in tr.items()}
            outputs[name+"_heldout"]=compare(joined,v["dimension"],v["degree"])
    grid=list(product(range(2),repeat=2))
    checks=0
    for a,b,c in product(grid,repeat=3):
        for d in (1,2):
            compare({"a":[a,b],"b":[c]},2,d)
            checks+=1
    # Same evaluation span need not identify chronology or multiplicity.
    x=compare({"a":[(0,),(1,),(1,)]},1,1)
    y=compare({"a":[(0,),(1,),(0,)]},1,1)
    require(x==y,"alias control")
    # An observation outside the stationary span removes a candidate.
    before=compare({"a":[(0,0),(1,0)]},2,1)
    after=compare({"a":[(0,0),(1,0),(0,1)]},2,1)
    require(after["sample_stationary_dimension"]==before["sample_stationary_dimension"]-1,"rank loss control")
    try:StreamingRelations(1,1).observe("a",(0.5,))
    except ValueError:pass
    else:raise ValueError("float accepted")
    return {"schema":"orq-streaming/1","existing_fixture_results":outputs,
            "matched_synthetic_cases":checks,"negative_controls":3,
            "source_sha256":{p:sha256(Path(__file__).with_name(p).read_bytes()).hexdigest() for p in ("streaming.py","exact.py","fixtures.py","streaming_replay.py")},
            "physical_law_certified":False,"release_authorized":False}
if __name__=="__main__":
    print(json.dumps(build(),sort_keys=True,indent=2))
