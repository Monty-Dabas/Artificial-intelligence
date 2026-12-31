"""Offline law discovery for a declared exact polynomial source, not production AI authorization."""
import argparse
import json
from .source import ROOT, load_source
from .discover import discover

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source",default=str(ROOT/"SOURCE.json"),help="exact source contract JSON")
    sub=p.add_subparsers(dest="command",required=True)
    d=sub.add_parser("discover")
    d.add_argument("--depth",type=int,default=4)
    d.add_argument("--raw-only",action="store_true",help="no exact-proof admission")
    v=sub.add_parser("prove")
    v.add_argument("left");v.add_argument("right")
    args=p.parse_args()
    s=load_source(args.source)
    if args.command=="discover":
        # Raw reports and proof service are deliberately separate arguments.
        result=discover(s.alphabet,s.query,args.depth,None if args.raw_only else s.contrast)
    else:
        result=s.proof(args.left,args.right)
    print(json.dumps({"source_sha256":s.identity,"result":result,"release_authorized":False},indent=2,sort_keys=True))

if __name__=="__main__":main()
