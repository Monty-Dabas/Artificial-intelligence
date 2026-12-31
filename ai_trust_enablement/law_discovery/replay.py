"""Learn a finite evidence-edit calculus from the actual elision verifier."""
from pathlib import Path
from .discover import discover, require, digest, no_cap_control, run_cli, ROOT
from ..paninian_elision_ledger import verify_frame

ALPHABET=tuple("abcd")

def source(word, changed=False):
    # The oracle alone knows the edit protocol. Neither flags nor operation
    # meanings nor verifier rules enter the learner. Reset on each query.
    elided,carried=False,False
    for token in word:
        if token=="a": elided=True
        elif token=="b": elided=False
        elif token=="c": carried=not changed
        elif token=="d": carried=False
        else: raise ValueError("unknown edit")
    frame={"frame_id":"law-discovery-fixture","authorities":["operator:fixture"],
           "evidence":[{"id":"e","authority":"operator:fixture","elided":elided,"induces":["o"]}],
           "obligations":[{"id":"o","discharged_by":None if carried else "e","carried":carried}],
           "controls":[{"id":"control","passes":True,"passes_under_mutation":False}],
           "claims":[{"id":"claim","requires":["o"]}]}
    verdict=verify_frame(frame).verdict
    return {"REJECT":0,"ADMIT":1,"INCOMPLETE":2}[verdict]

def build():
    # Bound 4 comes from two edit flags, not any policy equation.
    book,bank,p=discover(ALPHABET,source,4,5)
    p["relations"]=[book.relation(u,v,bank) for u,v in
                    (("aa","a"),("ab","b"),("ba","a"),("ac","ca"),("cd","dc"),("c",""))]
    # Candidate-independent repair search over discovered reachable states.
    m=book.model; repairs=[]
    for x,access in book.states.items():
        if m.predict(access)==0:
            candidates=[w for w in book.ops.values() if m.predict(access+w)==1]
            length=min(map(len,candidates))
            minimal=[a for a in ALPHABET if length==1 and m.predict(access+(a,))==1]
            require(length==1 and all(bank(access+(a,))==1 for a in minimal),"repair not confirmed")
            repairs.append({"access":"".join(access),"minimum_edits":length,"one_edit_repairs":minimal})
    p["minimum_repairs"]=repairs
    p["raw_queries_total"]=len(bank.data)
    require(p["rank"]==4 and p["operator_monoid_size"]==9,"fixture closure differs")
    require(p["relations"][3]["global"] and not p["relations"][4]["global"],"order controls differ")
    # An edit advertised by the opaque label silently stops retaining evidence.
    # Discover drift using the *real* verifier under the altered edit adapter.
    changed,cb,cp=discover(ALPHABET,lambda w:source(w,True),4,4)
    witness=next(w for w in __import__("itertools").product(ALPHABET,repeat=2)
                 if bank(w)!=cb(w))
    require(book.model.predict(witness)!=changed.model.predict(witness),"drift missed")
    return {"schema":"roml-ai-law-discovery/1","scope":"synthetic edit protocol; actual Paninian verifier only, no release authority",
            "upstream":"c45ad11c98686c3dd2f53f35e9e2372303f9d1f7",
            "source_sha256":digest(ROOT.parent/"paninian_elision_ledger.py"),
            "implementation_sha256":{name:digest(ROOT/name) for name in ("discover.py","replay.py")},
            "baseline":p,"drift":{"rank":cp["rank"],"witness":"".join(witness),
                       "baseline":bank(witness),"changed":cb(witness)},
            "no_rank_cap":no_cap_control(),"law_book_authorizes_release":False}

if __name__=="__main__":
    run_cli(build)
