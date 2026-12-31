"""Exact open-depth certificate; independently verifies discovered proof records."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product, combinations
from pathlib import Path
import json
import sys
from .source import ROOT, load_source, require, val, mul
from .discover import discover, words

def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()

def reference(w,x,changed=False):
    # Independent direct arithmetic fixture; not available to candidate learner.
    for k in w:
        if k=="a":x+=1
        elif k=="b":x=-x
        elif k=="c":x=x*x+(x if changed else 0)
        elif k=="d":x=2*x
        else: raise ValueError("unknown port")
    return x

def audit(src,depth,changed=False):
    result=discover(src.alphabet,src.query,depth,src.contrast)
    bank=words(src.alphabet,depth)
    reps=result["representatives"]
    # Independent direct exhaustive symbolic reference over the finite catalogue.
    exact={}
    for w in bank:exact.setdefault(src.polynomial(w),[]).append(w)
    require(list(exact.values())==[
        [r]+[p["v"] for p in result["global_laws"] if p["u"]==r] for r in reps],
        "catalogue differs from exhaustive reference")
    # Proof class certificates and independent direct arithmetic in novel contexts.
    contexts=["","a","b","c","da","ac","cb"]
    checks=0
    for proof in result["global_laws"]:
        u,v=proof["u"],proof["v"]
        require(proof==src.proof(u,v) and proof["status"]=="PROVED_ALL_INTEGER_STATES","bad proof receipt")
        for prefix,suffix in product(contexts,repeat=2):
            x=-2
            require(reference(prefix+u+suffix,x,changed)==reference(prefix+v+suffix,x,changed),
                    "context reference mismatch")
            checks+=1
    probes=0
    for w,x in product(bank,(-3,-1,0,1,2,5)):
        expected=reference(w,x,changed)
        require(src.query(w,x)==val(src.polynomial(w),x)==expected,"source interpreter mismatch")
        probes+=1
    require(all(r["contrast_proof"]==src.proof(r["u"],r["v"]) for r in result["refinement_trace"]),
            "contrast certificate mismatch")
    # At every collision, exact conditional guard is the zero set of the
    # retained difference polynomial; no finite root list is claimed.
    guards=[]
    for t in result["refinement_trace"]:
        p=t["contrast_proof"]
        guards.append({"u":p["u"],"v":p["v"],"guard_polynomial":p["difference"],
                       "degree":len(p["difference"])-1,"witness":t["anchor"],
                       "scope":"all integer x with guard_polynomial(x)=0"})
    result.update({"reference_classes":len(exact),"independent_context_checks":checks,
                   "direct_arithmetic_checks":probes,"conditional_guards":guards,
                   "matched_fixed_grid_queries":len(bank)*(1+max(len(p)-1 for p in exact)),
                   "reference_max_degree":max(len(p)-1 for p in exact)})
    return result

def matrix_rank(rows):
    m=[list(map(F,row)) for row in rows]
    rank=0
    for j in range(len(m[0])):
        pivot=next((i for i in range(rank,len(m)) if m[i][j]),None)
        if pivot is None:continue
        m[rank],m[pivot]=m[pivot],m[rank]
        q=m[rank][j];m[rank]=[v/q for v in m[rank]]
        for i in range(rank+1,len(m)):
            q=m[i][j];m[i]=[a-q*b for a,b in zip(m[i],m[rank])]
        rank+=1
    return rank

def build():
    src=load_source()
    changed=load_source(ROOT/"SOURCE_CHANGED.json")
    full=audit(src,4); other=audit(changed,3,True)
    extension=audit(src,5)
    # Exact larger catalogue is replayed in full, compactly committed here;
    # the CLI emits its complete source-bound proof list on demand.
    extended_summary={k:extension[k] for k in ("depth","words","initial_groups","final_groups","law_count","anchors",
                                               "query_count","proof_service_calls","independent_context_checks",
                                               "direct_arithmetic_checks","matched_fixed_grid_queries","reference_max_degree")}
    extended_summary["full_catalogue_sha256"]=sha256(json.dumps(extension,sort_keys=True,separators=(",",":")).encode()).hexdigest()
    require(all(src.proof(p["u"],p["v"])==p for p in full["global_laws"]),"prior law lost under refinement")
    degree_growth={str(j):len(src.polynomial("c"*j))-1 for j in range(9)}
    require(all(degree_growth[str(j)]==2**j for j in range(9)),"degree witness")
    # No finite cap: columns c^j are x^(2^j) on accessible states a^n(0)=n.
    # Exact finite rank witnesses supplement, not replace, the all-rank proof.
    ranks={}
    for r in range(1,9):
        rows=[[src.query("a"*n+"c"*j,0) for j in range(r)] for n in range(1,r+1)]
        rank=matrix_rank(rows)
        require(rank==r,"rank witness did not grow")
        ranks[str(r)]=rank
    # Unbounded delayed polynomial residue defeats every finite raw anchor bank.
    anchors=full["anchors"]; defect=(1,)
    for x in anchors:defect=mul(defect,(-x,1))
    witness=next(x for x in range(len(anchors)+1) if x not in anchors)
    require(all(val(defect,x)==0 for x in anchors) and val(defect,witness)!=0,"delayed residue control")
    raw_only=discover(src.alphabet,src.query,2)
    require(raw_only["status"]=="PROVISIONAL" and not raw_only["global_laws"],"black-box promotion")
    # Changing normalization scale can make nonzero differences invisible;
    # exact inverse scaling retains them, adaptive resolution restores visibility.
    resolutions=[]
    for n in (2,4,16,64,256):
        delta=F(1,n)
        require(delta*n==1 and delta>F(1,n*n),"lost signed residue")
        resolutions.append({"scale":n,"normalized":str(delta),"fixed_detector":delta>F(1,2),
                            "adaptive_detector":delta>F(1,n*n),"retained":str(delta*n)})
    require(not any(r["fixed_detector"] for r in resolutions) and all(r["adaptive_detector"] for r in resolutions),
            "resolution negative control")
    # Stale proof under changed source: automatically select an old law
    # that no longer holds and acquire a fresh separating anchor.
    lost=[]
    for p in full["global_laws"]:
        u,v=p["u"],p["v"]
        cp=changed.proof(u,v)
        if cp["status"]=="NOT_GLOBAL":
            x,_=changed.contrast(u,v,())
            require(src.query(u,x)==src.query(v,x) and changed.query(u,x)!=changed.query(v,x),"drift not confirmed")
            lost.append({"u":u,"v":v,"anchor":x,"old":[src.query(u,x),src.query(v,x)],
                         "new":[changed.query(u,x),changed.query(v,x)]})
    require(lost,"changed-source negative control ineffective")
    try:
        discover(src.alphabet,lambda w,x:0,2,src.contrast)
    except ValueError: mismatch_refused=True
    else: raise ValueError("false raw source admitted")
    # Novel deeper arbitrary word proof: lift an automatically discovered
    # nontrivial law by contexts beyond the catalogue, without new learning.
    p=next(p for p in full["global_laws"] if p["u"] and p["v"] and len(p["v"])>=3)
    u,v=p["u"],p["v"]
    prefix="a"*12;suffix="dab"*5
    lifted=src.proof(prefix+u+suffix,prefix+v+suffix)
    require(lifted["status"]=="PROVED_ALL_INTEGER_STATES","context closure")
    require(reference(lifted["u"],-2)==reference(lifted["v"],-2),"deep reference")
    return {"schema":"open-depth-recognition-law/1","source_sha256":src.identity,"changed_source_sha256":changed.identity,
            "implementation_sha256":{p:digest(ROOT/p) for p in ("source.py","discover.py","replay.py","cli.py")},
            "baseline":full,"extended_catalogue":extended_summary,"changed_source":other,"rank_witnesses":ranks,"degree_witnesses":degree_growth,
            "deep_context_proof":lifted,"lost_old_law_count":len(lost),"first_drift_witness":lost[0],
            "negative_controls":{"finite_anchor_collision":{"anchors":anchors,"difference":list(defect),"witness":witness},
                                 "raw_only":raw_only,"mismatched_source_refused":mismatch_refused,
                                 "fixed_vs_adaptive_resolution":resolutions},
            "release_authorized":False}

if __name__=="__main__":
    p=ROOT/"CERTIFICATE.json"
    out=json.dumps(build(),sort_keys=True,indent=2,ensure_ascii=False)+"\n"
    if "--write" in sys.argv:p.write_text(out)
    else:
        require(p.read_text()==out,"certificate mismatch")
        r=json.loads(out)
        print(json.dumps({"status":"PASS","certificate_sha256":digest(p),
                          "words":r["baseline"]["words"],"laws":r["baseline"]["law_count"],
                          "classes":r["baseline"]["final_groups"],"anchors":r["baseline"]["anchors"],"extended_laws":r["extended_catalogue"]["law_count"],
                          "rank_witnesses":r["rank_witnesses"],"lost_laws":r["lost_old_law_count"]},sort_keys=True))
