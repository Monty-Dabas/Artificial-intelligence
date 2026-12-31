"""Candidate law residual spectral audit on existing exact circle fixtures."""
from fractions import Fraction as F
from pathlib import Path
import json
import hashlib
from recognition_spectral import Sample, prepare, QUARTER, compile_bank
SOURCE = Path(__file__).with_name("EXAMPLES.json")
PIN = "14121a50c20791a40eb2571609b8547a572f7a7a1c97a05e0e98fbdad6aaf767"

EXTRA = (F(3,5),F(4,5))


def check(ok,message):
    if not ok:
        raise RuntimeError(message)


def residual(points,r):
    return [F(x)**2+F(y)**2-r*r for x,y in points]


def oracle(values,u):
    # Independent step-wise exact rotation.
    c,s = u
    x,y = F(1),F(0)
    real=imag=F(0)
    for v in values:
        real,imag = real+v*x, imag+v*y
        x,y = x*c-y*s, x*s+y*c
    return real,imag


def run():
    raw=SOURCE.read_bytes()
    check(hashlib.sha256(raw).hexdigest()==PIN,"source pin mismatch")
    traces=json.loads(raw)["circles"]["traces"]
    cases={}
    for r in (1,2):
        points=traces[f"circle_{r}"]
        for mode,rr in (("correct",r),("wrong",r+1)):
            values=residual(points,rr)
            prepared=prepare(Sample(i,v) for i,v in enumerate(values))
            phases=QUARTER+(EXTRA,)
            actual=tuple(prepared.at(u) for u in phases)
            check(actual==tuple(oracle(values,u) for u in phases),"independent direct")
            bank=compile_bank(range(len(values)),phases)
            check(bank.reconstruct(bank.recognize(values))==actual,"bank reconstruction")
            check((not any(values))==(mode=="correct"),"pointwise audit")
            check((not any(a or b for a,b in actual))==(mode=="correct"),"spectral fixture")
            cases[f"r{r}_{mode}"]={"samples":len(values),"nonzero_residuals":len(prepared.retained),
                                  "pointwise_pass":not any(values),"bank_rank":bank.rank}
    # Two invalid points with opposite residuals at equal modulo-4 indices.
    p=list(traces["circle_1"])
    p[0]=["0","0"]
    p[4]=["1","1"]
    v=residual(p,1)
    s=prepare(Sample(i,x) for i,x in enumerate(v))
    check(sum(bool(x) for x in v)==2,"two actual candidate violations")
    check(all(s.at(u)==(0,0) for u in QUARTER),"finite query blind spot")
    check(s.at(EXTRA)!=(0,0),"extra phase distinguishes constructed control")
    uncertain=prepare([Sample(0,0,radius=F(1,100))])
    check(uncertain.error==F(1,100),"zero nominal not exact law under uncertainty")
    return {"status":"PASS","source_sha256":PIN,"cases":cases,"negative_control":{"pointwise_violations":2,
             "quarter_queries_all_zero":True,"additional_query_detects":True},
             "limits":"Synthetic grouped rational observations, labels supplied; finite spectral audit is not law discovery, universal proof, generalization or neural compute saving."}


if __name__=="__main__":
    import sys
    out=json.dumps(run(),sort_keys=True,indent=2)+"\n"
    if "--verify" in sys.argv:
        check(out==Path(__file__).with_name("SPECTRAL_CERTIFICATE.json").read_text(),"receipt mismatch")
    print(out,end="")
