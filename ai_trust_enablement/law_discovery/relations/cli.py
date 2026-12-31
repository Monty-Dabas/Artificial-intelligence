"""Offline source-free observed-relation discovery from strict data JSON."""
import argparse,json
from pathlib import Path
from hashlib import sha256
from ..invariant.polynomial import require,unwire
from ..invariant.source import canonical
from ..lab.engine import exact,integer,keys,unique
from ..observed.interval import iv
from .exact import audit
from .uncertain import normalized_charts,fixed_candidate

def run(spec):
    keys(spec,("schema","mode","dimension","traces","provenance"),("degree","heldout","monomials","candidate"))
    require(spec["schema"]=="recognition-source-free-relations/1","schema")
    n=integer(spec["dimension"],1,4);mode=spec["mode"]
    require(mode in ("exact_points","interval_boxes"),"mode")
    require(type(spec["provenance"]) is str and spec["provenance"].strip() and len(spec["provenance"])<=3000,"provenance label required")
    count=0
    def parse(v):
        nonlocal count
        require(type(v) is dict and v and len(v)<=20,"trace count")
        z={}
        for k,ps in sorted(v.items()):
            require(type(k) is str and k and type(ps) is list and ps,"trace")
            z[k]=[]
            for p in ps:
                require(type(p) is list and len(p)==n,"dimension")
                z[k].append(tuple(map(exact if mode=="exact_points" else iv,p)));count+=1
        require(count<=100,"state record budget")
        return z
    tr=parse(spec["traces"])
    if mode=="exact_points":
        require("monomials" not in spec and "candidate" not in spec,"exact mode uses full total-degree basis")
        d=integer(spec.get("degree",2),0,5)
        out=audit(tr,n,d,parse(spec["heldout"]) if "heldout" in spec else None)
    else:
        require("degree" not in spec and "heldout" not in spec,"interval mode uses explicit monomial chart; no implicit holdout")
        require(type(spec.get("monomials")) is list,"monomial chart required")
        mons=[]
        for m in spec["monomials"]:
            require(type(m) is list and len(m)==n and sum(integer(k,0,6) for k in m)<=6,"monomial exponent budget")
            mons.append(tuple(m))
        out=normalized_charts(tr,mons)
        if "candidate" in spec:out["fixed_candidate"]=fixed_candidate(tr,unwire(spec["candidate"],n))
    out.update(schema="recognition-source-free-result/1",input_sha256=sha256(canonical(spec).encode()).hexdigest(),evidence_mode=mode,provenance=spec["provenance"])
    return out
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("input",nargs="?");p.add_argument("--example",choices=("circles","lift","noise","boxbod","exact_boxes"));a=p.parse_args()
    if bool(a.input)==bool(a.example):p.error("choose input or example")
    try:
        path=Path(a.input) if a.input else Path(__file__).parent/"EXAMPLES.json"
        data=path.read_bytes();require(len(data)<=131072,"input budget")
        spec=json.loads(data,object_pairs_hook=unique)
        out=run(spec if a.input else spec[a.example])
    except (ValueError,TypeError,KeyError,ZeroDivisionError,OverflowError,OSError) as e:
        print(json.dumps({"status":"REFUSED","reason":str(e),"physical_law_certified":False,"release_authorized":False},sort_keys=True));raise SystemExit(2)
    print(json.dumps(out,sort_keys=True,indent=2))
if __name__=="__main__":main()
