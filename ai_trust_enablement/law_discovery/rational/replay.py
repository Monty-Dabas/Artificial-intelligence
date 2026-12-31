"""Rational first-integral discovery and exact decomposability controls."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
import json,sys
from ..invariant.polynomial import require,var,mul,add,scale,wire,unwire,lie,monomials,mono
from ..invariant.source import Source,canonical
from ..invariant.exact import columns_kernel
from ..invariant.replay import load_bank
from .exterior import WedgeSource,discover,search_ratios,guarded_value,ratio_proof,decompose
ROOT=Path(__file__).parent

def digest(p):return sha256(p.read_bytes()).hexdigest()

def run(src,degree):
    s=WedgeSource(src,degree)
    r=discover(src.n,degree,s.raw,s.proof)
    inds,rels=columns_kernel(s.columns)
    require(r["independent_indices"]==inds and r["basis_dimension"]==len(rels),"matched symbolic wedge mismatch")
    for p,k in zip(r["wedge_laws"],rels,strict=True):require(p==s.proof(k,())[1],"wedge proof mismatch")
    ratios=search_ratios(src,s.mons,s.pairs,r["wedge_laws"])
    checks=0
    for q in ratios["candidate_basis_ratios"]:
        for pt in product((-1,0,1),repeat=src.n):
            v=guarded_value(q,pt,src.n)
            require(v["status"] in ("DEFINED","DENOMINATOR_ZERO"),"guard failure")
            checks+=1
    compact={k:r[k] for k in ("degree","monomials","pairs","rank","basis_dimension","points","proof_calls")}
    compact["full_wedge_replay_sha256"]=sha256(canonical(r).encode()).hexdigest()
    compact["ratio_count"]=len(ratios["candidate_basis_ratios"]);compact["nondecomposable_count"]=len(ratios["nondecomposable_basis_vectors"])
    return dict(compact,source_sha256=src.identity,ratio_guards_checked=checks,
                ratio_examples=ratios["candidate_basis_ratios"],rejected_examples=ratios["nondecomposable_basis_vectors"][:4])

def build():
    x,y=var(2,0),var(2,1);radial=Source([x,y]);scaled=Source([mul(x,x),mul(x,y)])
    bank=load_bank()
    radial_run=run(radial,2);scaled_run=run(scaled,3)
    quartic=run(bank["quartic_oscillator"],4)
    damped=run(bank["damped_oscillator"],3)
    nambu=run(bank["coupled_nambu"],2)
    # Candidate rational law not derived by the polynomial invariant kernel.
    def is_genuine(q,src):
        p=unwire(q["numerator"],src.n);r=unwire(q["denominator"],src.n)
        return bool(lie(src.field,p) and lie(src.field,r))
    genuine=[q for q in scaled_run["ratio_examples"] if is_genuine(q,scaled)]
    require(genuine and any(q["shared_polynomial_cofactor"]==wire(x) for q in genuine),"hidden rational law missed")
    require(damped["ratio_count"]==0,"damped field should have no nontrivial rational invariant")
    # Same-degree wedge pairs are zero residual for radial D, but their
    # sum can have alternating rank four, not represent a single ratio.
    mons=monomials(2,2);i=mons.index((1,0));j=mons.index((0,1));k=mons.index((2,0));l=mons.index((0,2))
    fake={tuple(sorted((i,j))):F(1),tuple(sorted((k,l))):F(1)}
    forged=ratio_proof(radial,mons,fake)
    require(forged["status"]=="NOT_DECOMPOSABLE","linear kernel mistaken for ratio")
    w=WedgeSource(radial,2)
    rel={w.pairs.index(p):c for p,c in fake.items()}
    require(w.proof(rel,())[0] is None,"fake wedge not in linear kernel")
    raw=discover(2,2,w.raw)
    require(raw["status"]=="PROVISIONAL" and raw["ratios"]==[],"raw-only promotion")
    try:discover(2,2,lambda pt:[F(0)]*len(w.pairs),w.proof)
    except ValueError:mismatch=True
    else:raise ValueError("false raw oracle not refused")
    # Recheck a genuine y/x-like source law under a source mutation.
    mutated=Source([mul(x,x),add(mul(x,y),y)])
    q=next(q for q in genuine if q["shared_polynomial_cofactor"]==wire(x))
    p=unwire(q["numerator"],2);den=unwire(q["denominator"],2)
    reciprocal=dict(q,numerator=q["denominator"],denominator=q["numerator"])
    require(not add(mul(p,lie(scaled.field,den)),mul(den,lie(scaled.field,p)),-1),"reciprocal residual")
    overlap=singular=0
    for pt in product((-2,-1,0,1,2),repeat=2):
        a,b=guarded_value(q,pt,2),guarded_value(reciprocal,pt,2)
        if a["status"]==b["status"]=="DEFINED":
            require(F(a["value"])*F(b["value"])==1,"reciprocal chart mismatch")
            overlap+=1
        else:singular+=1
    require(overlap and singular,"chart controls absent")
    changed_residual=add(mul(den,lie(mutated.field,p)),mul(p,lie(mutated.field,den)),-1)
    require(changed_residual,"drift not detected")
    return {"schema":"rational-recognition-law/1","implementation_sha256":{k:digest(ROOT/k) for k in ("exterior.py","replay.py","cli.py")},
            "radial":radial_run,"scaled_radial":scaled_run,"quartic":quartic,"damped":damped,"nambu":nambu,
            "negative_controls":{"forged_linear_zero_not_decomposable":forged,"raw_only":raw,"source_mismatch_refused":mismatch,
                                 "mutated_source_sha256":mutated.identity,"stale_ratio_residual":wire(changed_residual),"reciprocal_chart_overlap":overlap,"reciprocal_chart_singular":singular},
            "release_authorized":False}

if __name__=="__main__":
    p=ROOT/"CERTIFICATE.json";out=json.dumps(build(),sort_keys=True,indent=2)+"\n"
    if "--write" in sys.argv:p.write_text(out)
    else:
        require(p.read_text()==out,"certificate mismatch")
        r=json.loads(out);print(json.dumps({"status":"PASS","certificate_sha256":digest(p),
          **{k:{j:r[k][j] for j in ("pairs","basis_dimension","ratio_count","nondecomposable_count","points")} for k in ("radial","scaled_radial","quartic","damped","nambu")}},sort_keys=True))
