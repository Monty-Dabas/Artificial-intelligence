"""Offline exact differential operator law discovery and source proof."""
import argparse,json
from .source import ROOT,load_source
from .discover import discover

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source",default=str(ROOT/"SOURCE.json"))
    sub=parser.add_subparsers(dest="command",required=True)
    d=sub.add_parser("discover");d.add_argument("--depth",type=int,default=3);d.add_argument("--raw-only",action="store_true")
    p=sub.add_parser("prove");p.add_argument("relation",help='JSON list of [word, rational coefficient string] pairs')
    args=parser.parse_args();s=load_source(args.source)
    if args.command=="discover":
        result=discover(s.alphabet,s.query,args.depth,None if args.raw_only else s.proof)
    else:
        terms=json.loads(args.relation)
        if type(terms) is not list or not 0<len(terms)<=512:raise ValueError("relation budget")
        _,result=s.proof(terms,())
    print(json.dumps({"source_sha256":s.identity,"result":result,"release_authorized":False},sort_keys=True,indent=2))

if __name__=="__main__":main()
