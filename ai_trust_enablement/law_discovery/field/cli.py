"""Discover local density/flux identities from declared formal jet reports."""
import argparse,json
from .jets import fixtures,compact
from .discover import Source,discover,classify,learn_generator,generator_source
from .hierarchy import riccati,flux

def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="command",required=True)
    s=sub.add_parser("discover");s.add_argument("--fixture",choices=list(fixtures()),default="kdv")
    s.add_argument("--weight",type=int,default=8);s.add_argument("--through",action="store_true");s.add_argument("--raw-only",action="store_true")
    g=sub.add_parser("field");g.add_argument("--fixture",choices=list(fixtures()),default="kdv");g.add_argument("--max-weight",type=int,default=6);g.add_argument("--raw-only",action="store_true")
    h=sub.add_parser("generate");h.add_argument("--order",type=int,default=9)
    a=p.parse_args()
    if a.command=="discover":
        src=Source(fixtures()[a.fixture],a.weight,a.through);r=discover(len(src.mons),src.raw,None if a.raw_only else src.proof)
        if not a.raw_only:r["quotient"]=classify(src,r)
    elif a.command=="field":
        raw,compare=generator_source(fixtures()[a.fixture]);r=learn_generator(raw,None if a.raw_only else compare,a.max_weight)
    else:
        g=riccati(a.order+2);r={"source":"kdv","laws":[{"n":n,"density":compact(g[n]),"flux":compact(flux(g,n))} for n in range(1,a.order+1)]}
    print(json.dumps({"result":r,"release_authorized":False},sort_keys=True,indent=2))

if __name__=="__main__":main()
