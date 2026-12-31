"""Read-only observation-first law lab for strict JSON profiles."""
import argparse,json
from .audit import audit,load
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("input",nargs="?");p.add_argument("--example",choices=("constant","rotation","boxbod"));a=p.parse_args()
    if bool(a.input)==bool(a.example):p.error("provide exactly one input file or --example")
    from .fixtures import constant_motion,rotation,boxbod
    from fractions import Fraction as F
    try:out=audit(load(a.input) if a.input else {"constant":constant_motion,"rotation":rotation,"boxbod":lambda:boxbod(F(20))}[a.example]())
    except (ValueError,TypeError,KeyError,ZeroDivisionError,OverflowError,OSError) as e:
        print(json.dumps({"status":"REFUSED","reason":str(e),"physical_law_certified":False,"release_authorized":False},sort_keys=True))
        raise SystemExit(2)
    print(json.dumps(out,sort_keys=True,indent=2))
if __name__=="__main__":main()
