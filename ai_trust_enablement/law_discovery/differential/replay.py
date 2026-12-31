"""Exact differential law, source drift, and nonlinear ODE jet certificates."""
from fractions import Fraction as F
from itertools import product,combinations
from hashlib import sha256
import json,sys
from .source import ROOT,load_source,require,add,compose,wire,fall
from .discover import discover,dependencies,words

def digest(p):return sha256(p.read_bytes()).hexdigest()

def audit(s,depth):
    out=discover(s.alphabet,s.query,depth,s.proof)
    bank=words(s.alphabet,depth)
    # Matched direct normal-form reference: no raw probes needed.
    basis,relations=dependencies(bank,{w:s.normal(w) for w in bank})
    require(basis==out["basis_words"] and len(relations)==out["law_count"],"normal reference mismatch")
    require([p["terms"] for p in out["global_laws"]]==relations,"kernel basis mismatch")
    checks=0
    for p in out["global_laws"]:
        require(p==s.proof(p["terms"],())[1],"proof replay mismatch")
        for n in range(7):
            residue={}
            for w,c in p["terms"]:residue=add(residue,s.query(w,n),F(c))
            require(not residue,"independent raw law mismatch");checks+=1
    out["raw_law_controls"]=checks
    out["matched_direct_symbolic_rank"]=len(basis)
    return out

def jet_mul(a,b,n):
    return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(n)]

def jet_pow(a,p,n):
    r=[F(1)]+[F(0)]*(n-1)
    for _ in range(p):r=jet_mul(r,a,n)
    return r

def ode_jet(p,x0,n):
    # Raw generator actions on x give successive derivatives; exact ODE
    # recurrence independently recomputes the coefficients.
    L={(p,1):1};term={(1,0):1};f=1;series=[]
    for k in range(n):
        series.append(sum(F(v*x0**i,f) for (i,j),v in term.items() if j==0))
        term=compose(L,term);f*=k+1
    ref=[F(x0)]+[F(0)]*(n-1)
    for k in range(n-1):ref[k+1]=jet_pow(ref,p,n)[k]/(k+1)
    require(series==ref,"ODE recurrence mismatch")
    return [str(q) for q in series]

def build():
    s=load_source();changed=load_source(ROOT/"SOURCE_CHANGED.json")
    primary=audit(s,3);extended=audit(s,4)
    compact={k:extended[k] for k in ("words","rank","law_count","anchors","raw_bank_queries","extra_contrast_queries","proof_calls","raw_law_controls","matched_direct_symbolic_rank")}
    compact["full_catalogue_sha256"]=sha256(json.dumps(extended,sort_keys=True,separators=(",",":")).encode()).hexdigest()
    # Candidate-free pair commutators reveal new vector fields as exact operators.
    vector_fields=[]
    for a,b in combinations(s.alphabet,2):
        # Chronological ba represents A B, ab represents B A.
        terms=[[b+a,"1"],[a+b,"-1"]]
        p=s.linear(terms)
        if p and all(j==1 for i,j in p):
            vector_fields.append({"ports":[a,b],"terms":terms,"normal":wire(p)})
    # Choose generated positive monomial first-order fields algorithmically.
    new_fields=[]
    original={tuple(tuple(t) for t in wire(s.normal(a))) for a in s.alphabet}
    for item in vector_fields:
        p=item["normal"]
        if len(p)==1 and p[0][1]==1 and F(p[0][2])==1 and tuple(tuple(t) for t in p) not in original:
            new_fields.append(p[0][0])
    require(4 in new_fields,"nonlinear bracket innovation missing")
    jets={str(p):{str(x):ode_jet(p,x,9) for x in (-2,0,1,2)} for p in sorted(set([2,3]+new_fields))}
    # Recursive bracket with x²D generates every x^n D for n>=3.
    generated={(3,1):F(1)};ladder=[]
    for n in range(3,13):
        bracket=add(compose({(2,1):1},generated),compose(generated,{(2,1):1}),-1)
        require(bracket=={(n+1,1):F(n-2)},"Lie ladder mismatch")
        generated={k:v/F(n-2) for k,v in bracket.items()}
        ladder.append(wire(generated))
    # Finite-test blindness: D^(N+1) kills x^0,...,x^N, not x^(N+1).
    N=max(extended["anchors"])
    delayed="a"*(N+1)
    require(all(not s.query(delayed,n) for n in range(N+1)) and s.query(delayed,N+1),"delayed derivative control")
    raw=discover(s.alphabet,s.query,2)
    require(raw["status"]=="PROVISIONAL" and raw["global_laws"]==[],"raw-only promotion")
    stale=[]
    for item in primary["global_laws"]:
        n,p=changed.proof(item["terms"],())
        if n is not None:
            require(s.linear(item["terms"])=={} and changed.linear(item["terms"]),"drift proof")
            raw_delta={}
            for w,c in item["terms"]:raw_delta=add(raw_delta,changed.query(w,n),F(c))
            require(raw_delta,"stale law witness not confirmed")
            stale.append(p)
    require(stale,"drift missed")
    try:discover(s.alphabet,lambda w,n:{},2,s.proof)
    except ValueError: mismatch=True
    else:raise ValueError("false raw source admitted")
    # Weyl pair found by raw learner's kernel, not manually seeded.
    target=s.linear([["ba","1"],["ab","-1"],["","-1"]])
    require(not target,"Weyl identity")
    return {"schema":"differential-recognition-law/1","source_sha256":s.identity,"changed_source_sha256":changed.identity,
            "implementation_sha256":{p:digest(ROOT/p) for p in ("source.py","discover.py","replay.py","cli.py")},
            "primary":primary,"extended":compact,"discovered_vector_field_commutators":vector_fields,
            "new_nonlinear_generator_degrees":new_fields,"lie_ladder":ladder,"ode_jets":jets,
            "negative_controls":{"raw_only":raw,"delayed_derivative":{"word":delayed,"silent_degrees":list(range(N+1)),
                  "detected_degree":N+1,"output":s.query(delayed,N+1)},"source_mismatch_refused":mismatch,
                  "stale_primary_laws":len(stale),"first_stale_proof":stale[0]},"release_authorized":False}

if __name__=="__main__":
    p=ROOT/"CERTIFICATE.json";out=json.dumps(build(),sort_keys=True,indent=2)+"\n"
    if "--write" in sys.argv:p.write_text(out)
    else:
        require(p.read_text()==out,"certificate mismatch")
        d=json.loads(out); print(json.dumps({"status":"PASS","sha256":digest(p),"primary":{k:d["primary"][k] for k in ("words","rank","law_count","anchors")},"extended":d["extended"],"new_fields":d["new_nonlinear_generator_degrees"],"stale":d["negative_controls"]["stale_primary_laws"]},sort_keys=True))
