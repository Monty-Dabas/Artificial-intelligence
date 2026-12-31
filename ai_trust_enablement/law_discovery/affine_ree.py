"""SREX chart and REE accounting for the bounded evidence-law fixture."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from .replay import source, ALPHABET, build as old_build
from .discover import discover, require, encode, run_cli

def decode(raw,s,b):
    require(s!=0,"singular report chart")
    return (raw-b)/s

def build():
    baseline=old_build()
    checks=[]
    for s,b in [(F(2),F(7,3)),(F(-3,2),F(5)),(F(1),F(0))]:
        calls=0
        def observer(w):
            nonlocal calls
            calls+=1
            return decode(s*source(w)+b,s,b)
        book,bank,cert=discover(ALPHABET,observer,4,5)
        for key in ("rank","operator_monoid_size"):
            require(cert[key]==baseline["baseline"][key],"chart law mismatch")
        guards=book.all_pair_guards(bank)
        require(guards==baseline["baseline"]["all_pair_guards"],"guard loss")
        for key in ("normal_forms","complete_rewrites","multiplication","reachable_residuals"):
            require(cert[key]==baseline["baseline"][key],"law catalogue changed")
        raw_checks=0
        for depth in range(6):
            for w in product(ALPHABET,repeat=depth):
                require(book.model.predict(w)==source(w),"raw source mismatch")
                raw_checks+=1
        checks.append({"scale":str(s),"offset":str(b),"rank":cert["rank"],
                       "operators":cert["operator_monoid_size"],"guards":guards,
                       "actual_oracle_calls":calls,"direct_reference_words":raw_checks})
    try: decode(F(1),F(0),F(1))
    except RuntimeError: pass
    else: raise RuntimeError("singular chart accepted")
    w=tuple("ac")
    require(source(w)==1 and source(w,True)==0,"source drift escaped")
    require(decode(F(-2)*source(w)+5,F(2),F(5))!=source(w),"stale chart survived")
    # Same resettable oracle, same request stream. A transparent memoized
    # conventional baseline uses precisely the same number of oracle calls.
    words=[w for d in range(5) for w in product(ALPHABET,repeat=d)]
    stream=words*3
    direct=[source(w) for w in stream]
    cache={}
    cached=[]
    for w in stream:
        if w not in cache: cache[w]=source(w)
        cached.append(cache[w])
    require(cached==direct,"cache altered outputs")
    return {"schema":"ai-affine-ree/1","chart_checks":checks,"negative_controls":3,
            "ree":{"uncached_calls":len(stream),"unique_calls":len(cache),
                   "matched_memoized_calls":len(cache),"avoided_oracle_calls":len(stream)-len(cache),
                   "physical_joules_measured":False},"law_book_authorizes_release":False}

if __name__=="__main__":
    import sys
    p=Path(__file__).with_name("AFFINE_REE_CERTIFICATE.json")
    out=encode(build())
    if "--write" in sys.argv: p.write_text(out)
    else: require(p.read_text()==out,"certificate differs"); print(out)
