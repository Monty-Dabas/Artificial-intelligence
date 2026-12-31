"""Offline advisory exact law discovery for a strict JSON source profile."""
import argparse,json
from pathlib import Path
from .engine import audit,load
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("input",nargs="?")
    p.add_argument("--example",choices=("ode","pde","generalized_kdv","uncertain_oscillator"))
    a=p.parse_args()
    if bool(a.input)==bool(a.example):p.error("provide exactly one source file or --example")
    try:out=audit(load(a.input) if a.input else load(Path(__file__).parent/"EXAMPLES.json")[a.example])
    except (ValueError,TypeError,KeyError,OverflowError,ZeroDivisionError,OSError) as e:
        print(json.dumps({"status":"REFUSED","reason":str(e),"release_authorized":False},sort_keys=True))
        raise SystemExit(2)
    print(json.dumps(out,sort_keys=True,indent=2))
if __name__=="__main__":main()
