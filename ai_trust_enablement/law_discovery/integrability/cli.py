"""Recover and classify a declared generalized KdV source."""
import argparse,json
from .replay import fixtures,functions
from .discriminator import learn_function,classify

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--fixture",choices=list(fixtures()),default="tiny_cubic")
    p.add_argument("--raw-only",action="store_true")
    a=p.parse_args()
    raw,compare=functions(fixtures()[a.fixture]);r=learn_function(raw,None if a.raw_only else compare)
    out={"report":r[0],"classification":classify(r[1])} if isinstance(r,tuple) else {"report":r}
    print(json.dumps(dict(out,release_authorized=False),sort_keys=True,indent=2))

if __name__=="__main__":main()
