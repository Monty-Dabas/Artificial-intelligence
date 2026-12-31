"""Replay non-fixture user source profiles and strict refusal controls."""
import json,sys
from hashlib import sha256
from pathlib import Path
from fractions import Fraction as F
from ..invariant.polynomial import require
from ..invariant.source import canonical
from .engine import audit,load
ROOT=Path(__file__).parent
def ds(p):return sha256(p.read_bytes()).hexdigest()
def build():
    spec=load(ROOT/"EXAMPLES.json")
    r={k:audit(v) for k,v in spec.items()}
    o=r["ode"]["results"]
    require(o["field"]["status"]=="EXACT_SOURCE_FIELD" and o["invariant"]["law_count"]==1,"user ODE recovery")
    require(any(x["status"]=="PROVED_RATIONAL_INVARIANT" for x in o["rational"]["ratio_search"]["candidate_basis_ratios"]),"user ratio missing")
    p=r["pde"]["results"]
    require(p["field"]["status"]=="EXACT_GENERATOR" and p["density"]["quotient"]["nontrivial_dimension"]==1,"user PDE recovery")
    g=r["generalized_kdv"]["results"]
    require(g["normalized_classification"]["dimension_through_order_2"]==3,"user generalized source classification")
    u=r["uncertain_oscillator"]["results"]
    require(u["common_laws"]["dimension"]==1 and u["parametric_storage"]["status"]=="SIGN_UNRESOLVED","user uncertainty")
    raw={k:audit(dict(spec[k],mode="raw_only")) for k in ("ode","pde","generalized_kdv")}
    require(raw["ode"]["results"]["invariant"]["laws"]==[] and not raw["ode"]["results"]["rational"]["ratios"],"raw laws were admitted")
    require(raw["pde"]["results"]["density"]["status"]=="PROVISIONAL" and "quotient" not in raw["pde"]["results"]["density"],"raw PDE promoted")
    require("normalized_classification" not in raw["generalized_kdv"]["results"],"raw family promoted")
    bad=[dict(spec["ode"],dimension=True),dict(spec["ode"],degree=99),dict(spec["pde"],generator=[[[],"1"]]),
         dict(spec["generalized_kdv"],dispersion=0),dict(spec["generalized_kdv"],dispersion=1.2),
         dict(spec["uncertain_oscillator"],mode="raw_only"),dict(spec["ode"],unexpected="value")]
    refusals=[]
    for x in bad:
        try:audit(x)
        except ValueError as e:refusals.append(str(e))
        else:raise ValueError("bad profile accepted")
    require(all(v["release_authorized"] is False for v in [*r.values(),*raw.values()]),"authorization escaped")
    return {"schema":"recognition-law-lab-replay/1","implementation_sha256":{k:ds(ROOT/k) for k in ("engine.py","cli.py","replay.py","EXAMPLES.json")},
            "outputs":{k:{"input_sha256":v["input_sha256"],"source_sha256":v["source_sha256"],"result_sha256":sha256(canonical(v).encode()).hexdigest()} for k,v in r.items()},
            "raw_only":{k:sha256(canonical(v).encode()).hexdigest() for k,v in raw.items()},"refusals":refusals,"release_authorized":False}
if __name__=="__main__":
    p=ROOT/"CERTIFICATE.json";s=json.dumps(build(),sort_keys=True,indent=2)+"\n"
    if "--write" in sys.argv:p.write_text(s)
    else:
        require(p.read_text()==s,"certificate mismatch")
        print(json.dumps({"status":"PASS","sha256":ds(p),**{"profiles":list(json.loads(s)["outputs"]),"refusals":len(json.loads(s)["refusals"])}},sort_keys=True))
