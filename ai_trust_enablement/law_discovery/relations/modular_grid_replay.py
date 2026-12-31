"""Exact nominal candidate-law residual zero gate on existing ORQ fixture."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json
from recognition_spectral.grid import compile_pair, energy, scale_gate

HERE=Path(__file__).resolve().parent
PIN="14121a50c20791a40eb2571609b8547a572f7a7a1c97a05e0e98fbdad6aaf767"


def require(ok,msg):
    if not ok:
        raise ValueError(msg)


def residual(points,r):
    return tuple(F(x)**2+F(y)**2-r*r for x,y in points)


def build():
    raw=(HERE/"EXAMPLES.json").read_bytes()
    require(sha256(raw).hexdigest()==PIN,"source changed")
    traces=json.loads(raw)["circles"]["traces"]
    p=compile_pair(range(6),3,4)
    require(p.injective,"full support must be recognized")
    cases={}
    for r in (1,2):
        pts=traces[f"circle_{r}"]
        for kind,rr in [("correct",r),("wrong",r+1)]:
            v=residual(pts,rr)
            b=p.observe(v)
            c=p.certify(b)
            require(p.recover(p.decode(p.encode(b)))==v,"pointwise direct mismatch")
            require((c["status"]=="CERTIFIED_ZERO")== (not any(v)),"zero gate mismatch")
            require(sum(x*x for x in v)<=c["coefficient_energy_upper"],"inverse bound")
            cases[f"r{r}_{kind}"]={"status":c["status"],"energy":str(c["observed_energy"]),"pointwise_nonzero":sum(bool(x) for x in v)}
    pts=list(traces["circle_1"])
    pts[0]=["0","0"]
    pts[4]=["1","1"]
    v=residual(pts,1)
    b=p.observe(v)
    require(sum(v)==0 and sum(bool(x) for x in v)==2,"control construction")
    require(p.certify(b)["status"]=="NONZERO" and p.recover(b)==v,"injective grid missed violations")
    require(scale_gate(sum(v),sum(map(abs,v)),0)["pass_absolute"],"DC control")
    blind=compile_pair(range(6),2,3)
    hidden=(-1,-1,0,1,1,0)
    require(not energy(blind.observe(hidden)) and any(hidden),"blind polynomial")
    require(blind.certify(blind.observe(hidden))["status"]=="BLIND_ZERO_POSSIBLE","blind gate falsely admitted")
    return {"status":"PASS","source_sha256":PIN,"cases":cases,
            "grid":[3,4],"rank":p.rank,"occupied_bins":len(p.vertices),"minimum_channels":p.rank,
            "negative":{"two_violations_dc_zero":True,"grid_detects_both":True,
                        "smaller_grid_blind":True,"pointwise_acceptance_retained":True},
            "limits":"Known finite exact synthetic points, not unstated physical law proof or model generalization."}


if __name__=="__main__":
    import sys
    out=json.dumps(build(),indent=2,sort_keys=True)+"\n"
    if "--verify" in sys.argv:
        require(out==(HERE/"MODULAR_GRID_CERTIFICATE.json").read_text(),"receipt mismatch")
    print(out,end="")
