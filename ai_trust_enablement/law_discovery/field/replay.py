"""Exact adaptive field laws, matched symbolic quotient and hierarchy replay."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import sys,json
from ..invariant.polynomial import require,add,mul,scale
from ..invariant.exact import columns_kernel
from ..invariant.source import canonical
from .jets import u,dx,evolve,euler,fixtures,compact
from .discover import Source,discover,classify,linear_combination,decode,learn_generator,generator_source
from .hierarchy import riccati,flux,quadratic_symbol_mod_dx,proportional

ROOT=Path(__file__).parent
def digest(p):return sha256(p.read_bytes()).hexdigest()

def run(K,w,through=False):
    s=Source(K,w,through)
    report=discover(len(s.mons),s.raw,s.proof)
    direct,rels=columns_kernel(s.residuals)
    require(report["independent"]==direct and [decode(p) for p in report["relations"]]==rels,"direct symbolic kernel mismatch")
    q=classify(s,report)
    return s,report,dict(q,weight=w,through=through,candidates=len(s.mons),raw_jets=len(report["points"]),
                    source_sha256=s.identity,rank=report["rank"],points=report["points"],
                    kernel_relations=report["relations"],
                    raw_kernel_replay_sha256=sha256(canonical(report).encode()).hexdigest())

def build():
    bank=fixtures()
    generators={}
    for name,K in bank.items():
        raw,compare=generator_source(K)
        recovered=learn_generator(raw,compare)
        require(recovered["status"]=="EXACT_GENERATOR" and recovered["field"]==compact(K),"generator not recovered")
        generators[name]=recovered
    raw,compare=generator_source(bank["kdv"])
    require(learn_generator(raw,compare,4)["status"]=="WEIGHT_BUDGET_EXHAUSTED","low weight falsely admitted")
    require(learn_generator(raw,None)["status"]=="PROVISIONAL","raw generator promoted")
    kdv={};hierarchy=riccati(17)
    for w in (2,4,6,8,10,12):
        s,report,k=run(bank["kdv"],w)
        require(k["nontrivial_dimension"]==1,"unexpected weighted KdV class dimension")
        laws=[linear_combination(s.densities,decode(p)) for p in report["relations"]]
        rho=next(p for p in laws if euler(p))
        n=w-1
        k["discovered_matches_generated_factor"]=str(proportional(euler(rho),euler(hierarchy[n])))
        kdv[str(w)]=k
    odd={}
    for w in (3,5,7,9,11,13):
        _,_,k=run(bank["kdv"],w)
        require(k["nontrivial_dimension"]==0,"odd weight gained nontrivial class")
        odd[str(w)]=k
    control={}
    for name in ("heat","airy","burgers","viscous_kdv"):
        _,_,k=run(bank[name],8,True)
        require(k["nontrivial_dimension"]==(4 if name=="airy" else 1),"control dimension mismatch")
        control[name]=k
    generated=[]
    for n in range(1,16):
        rho=hierarchy[n];J=flux(hierarchy,n)
        require(evolve(rho,bank["kdv"])==dx(J),"hierarchy local identity")
        if n%2==0:require(not euler(rho),"even Riccati coefficient must be trivial")
        elif n>1:
            j=(n-3)//2
            require(quadratic_symbol_mod_dx(rho)=={2*j:F(-1,2**(2*j+3))},"nontrivial quadratic symbol mismatch")
            require(euler(rho),"odd density trivial")
        else:require(rho==scale(u(0),F(1,2)),"mass normalization")
        generated.append({"n":n,"weight":n+1,"residual":[],"density_sha256":sha256(canonical(compact(rho)).encode()).hexdigest(),
                          "flux_sha256":sha256(canonical(compact(J)).encode()).hexdigest(),
                          "nontrivial":bool(euler(rho)),
                          "quadratic_symbol":{str(k):str(v) for k,v in quadratic_symbol_mod_dx(rho).items()}})
    # Zero Euler residual does not mean the density itself is a new law.
    total=dx(mul(u(0),u(1)))
    require(total and not euler(total),"total derivative quotient")
    stale=euler(evolve(hierarchy[3],bank["viscous_kdv"]))
    require(stale,"stale KdV law not rejected")
    s=Source(bank["kdv"],8)
    raw=discover(len(s.mons),s.raw)
    require(raw["status"]=="PROVISIONAL" and not raw["relations"],"raw-only promotion")
    try:discover(len(s.mons),lambda p:[F(0)]*len(s.mons),s.proof)
    except ValueError:mismatch=True
    else:raise ValueError("false raw source accepted")
    return {"schema":"local-field-recognition-laws/1","implementation_sha256":{k:digest(ROOT/k) for k in ("jets.py","discover.py","hierarchy.py","replay.py","cli.py")},
            "generators":generators,"kdv_weights":kdv,"kdv_odd_weight_controls":odd,"controls":control,"generated_hierarchy":generated,
            "negative_controls":{"total_derivative_not_new_law":compact(total),"viscous_mutation_stale_residual":compact(stale),
                                 "raw_only":raw,"raw_mismatch_refused":mismatch},"release_authorized":False}

if __name__=="__main__":
    p=ROOT/"CERTIFICATE.json";out=json.dumps(build(),sort_keys=True,indent=2)+"\n"
    if "--write" in sys.argv:p.write_text(out)
    else:
        require(p.read_text()==out,"certificate mismatch")
        r=json.loads(out)
        print(json.dumps({"status":"PASS","sha256":digest(p),
                          "kdv":{w:[q["candidates"],q["raw_jets"],q["nontrivial_dimension"]] for w,q in r["kdv_weights"].items()},
                          "controls":{k:v["nontrivial_dimension"] for k,v in r["controls"].items()},
                          "generated_nontrivial":sum(q["nontrivial"] for q in r["generated_hierarchy"])},sort_keys=True))
