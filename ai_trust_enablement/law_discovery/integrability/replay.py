"""Exact source recovery, generalized residual and model-family controls."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import json,sys
from ..invariant.polynomial import require,add,scale,constant,evaluate,degree
from ..field.jets import N,u,compact,euler
from ..field.discover import generator_source,learn_generator
from .discriminator import power,classify,learn_function,source,density,common_order_two,inverse_from_storage,recover_clock_transport
from .formal import verify
from ..field.hierarchy import riccati,proportional
ROOT=Path(__file__).parent
def digest(p):return sha256(p.read_bytes()).hexdigest()
def fixtures():
    x=u(0)
    return {"advection":constant(N,3),"kdv":scale(x,6),"mkdv":scale(power(x,2),6),
            "gardner":add(scale(x,6),power(x,2),3),"cubic":power(x,3),
            "tiny_cubic":add(scale(x,6),power(x,3),F(1,10**12)),
            "quartic":add(power(x,4),scale(x,2),1)}
def functions(f):
    K=source(f)
    def raw(x):
        # u1=1, u3=0 isolates f(u0) under the declared family contract.
        pt=(F(x),F(1))+(F(0),)*(N-2);return evaluate(K,pt)
    def compare(p,seen):
        r=add(f,p,-1)
        if not r:return None,{"residual":[]}
        x=next(x for x in range(degree(r)+1) if evaluate(r,(x,)+(0,)*(N-1)))
        require(x not in seen,"function source mismatch")
        return x,{"residual":compact(r)}
    return raw,compare

def build():
    out={}
    for name,f in fixtures().items():
        raw,compare=functions(f);report,recovered=learn_function(raw,compare)
        require(recovered==f,"wrong learned nonlinearity")
        result=classify(recovered)
        expected=4 if name in ("advection","kdv","mkdv","gardner") else 3
        require(result["dimension_through_order_2"]==expected,"wrong class dimension")
        # Cross-check general weighted-generator discovery, not restricted to f-only reports.
        a,b=generator_source(source(f));general=learn_generator(a,b,12)
        require(general["status"]=="EXACT_GENERATOR" and general["field"]==compact(source(f)),"general recovery failed")
        out[name]={"target_function_recovery":report,"general_field_recovery":{"weight":general["weight"],"observations":len(general["points"])},
                   "fixed_degree4_queries":5,"classification":result}
    rho,_,_=density(fixtures()["kdv"],1)
    kdv_match=str(proportional(euler(rho),euler(riccati(7)[7])))
    f=fixtures()["kdv"];g=add(f,constant(N,7))
    same=common_order_two(f,g)
    different=common_order_two(f,fixtures()["tiny_cubic"])
    require(same["same_full_local_law_space"] and same["common_order_two_dimension"]==4,"transport gauge")
    require(not different["same_full_local_law_space"] and different["common_order_two_dimension"]==2,"distinct source common space")
    nonlinear=common_order_two(fixtures()["cubic"],add(fixtures()["cubic"],constant(N,7)))
    require(nonlinear["same_full_local_law_space"] and nonlinear["common_order_two_dimension"]==3,"nonquadratic transport gauge")
    _,_,B=density(g,0,1);canonical_f=inverse_from_storage(B)
    require(canonical_f==f,"inverse storage failed")
    b=F(3,2);a=F(-7,5)
    clock_drift=add(scale(source(f),b),scale(u(1),a))
    recovered,measurements=recover_clock_transport(canonical_f,lambda pt:evaluate(clock_drift,pt))
    require(recovered==clock_drift,"clock / transport recovery failed")
    raw,compare=functions(fixtures()["tiny_cubic"])
    require(learn_function(raw,None)["status"]=="PROVISIONAL","raw-only function admitted")
    require(learn_function(raw,compare,2)["status"]=="DEGREE_BUDGET_EXHAUSTED","cubic term rounded away")
    return {"schema":"generalized-field-integrability/1","implementation_sha256":{k:digest(ROOT/k) for k in ("discriminator.py","formal.py","replay.py","cli.py")},
            "universal_symbolic_certificate":verify(),"kdv_second_order_matches_Riccati_factor":kdv_match,"sources":out,"inverse_law_recognition":{"same_transport_gauge":same,"different_cubic":different,"nonquadratic_transport_gauge":nonlinear,"normalized_source":compact(canonical_f),"measurements":measurements},"negative_controls":{"raw_only_refused":True,"degree2_cap_cubic_refused":True},"release_authorized":False}

if __name__=="__main__":
    p=ROOT/"CERTIFICATE.json";s=json.dumps(build(),sort_keys=True,indent=2)+"\n"
    if "--write" in sys.argv:p.write_text(s)
    else:
        require(p.read_text()==s,"certificate mismatch")
        r=json.loads(s)
        print(json.dumps({"status":"PASS","sha256":digest(p),"dimensions":{k:v["classification"]["dimension_through_order_2"] for k,v in r["sources"].items()},"probes":{k:len(v["target_function_recovery"]["points"]) for k,v in r["sources"].items()}},sort_keys=True))
