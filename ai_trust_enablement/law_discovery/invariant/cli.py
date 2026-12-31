"""Offline exact law discovery on named fixtures or a supplied exact source."""
import argparse,json
from .source import load_source,basis
from .replay import load_bank
from .discover import discover,learn_field

def main():
    p=argparse.ArgumentParser(description=__doc__)
    g=p.add_mutually_exclusive_group()
    g.add_argument("--fixture",default="quartic_oscillator")
    g.add_argument("--source",help="JSON source with schema exact-polynomial-vector-field/1")
    sub=p.add_subparsers(dest="command",required=True)
    d=sub.add_parser("discover")
    d.add_argument("--kind",choices=["invariant","symmetry","balance"],default="invariant")
    d.add_argument("--degree",type=int,default=4);d.add_argument("--sink-degree",type=int,default=0)
    d.add_argument("--raw-only",action="store_true")
    f=sub.add_parser("field");f.add_argument("--max-degree",type=int,default=6);f.add_argument("--raw-only",action="store_true")
    args=p.parse_args()
    src=load_source(args.source) if args.source else load_bank()[args.fixture]
    if args.command=="discover":
        b=basis(src.n,args.degree,args.kind,args.sink_degree)
        r=discover(src.n,args.degree,args.kind,src.raw,None if args.raw_only else src.proof_service(args.kind,b),args.sink_degree)
    else:r=learn_field(src.n,lambda pt:src.jet(pt)[0],None if args.raw_only else src.compare_field,args.max_degree)
    print(json.dumps({"source_sha256":src.identity,"result":r,"release_authorized":False},indent=2,sort_keys=True))

if __name__=="__main__":main()
