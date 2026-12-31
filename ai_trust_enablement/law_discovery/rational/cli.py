"""Read-only exact rational-law discovery over declared polynomial fixtures."""
import argparse,json
from ..invariant.polynomial import var,mul
from ..invariant.source import Source
from ..invariant.replay import load_bank
from .exterior import WedgeSource,discover,search_ratios

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--fixture",default="scaled_radial",choices=["radial","scaled_radial",*load_bank()])
    p.add_argument("--degree",type=int,default=2)
    p.add_argument("--raw-only",action="store_true")
    a=p.parse_args()
    x,y=var(2,0),var(2,1)
    bank=dict(load_bank(),radial=Source([x,y]),scaled_radial=Source([mul(x,x),mul(x,y)]))
    src=bank[a.fixture];w=WedgeSource(src,a.degree)
    r=discover(src.n,a.degree,w.raw,None if a.raw_only else w.proof)
    if not a.raw_only:r["ratio_search"]=search_ratios(src,w.mons,w.pairs,r["wedge_laws"])
    print(json.dumps(r,sort_keys=True,indent=2))

if __name__=="__main__":main()
