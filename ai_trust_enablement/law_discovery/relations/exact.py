"""Exact sample-stationary kernel, blind ideal quotient and heldout lifts."""
from fractions import Fraction as F
from ..invariant.polynomial import require,monomials,prod_power,wire
from ..invariant.exact import columns_kernel,solve

def dot(a,b):return sum((x*y for x,y in zip(a,b,strict=True)),F(0))
def diff(a,b):return [x-y for x,y in zip(a,b,strict=True)]
def columns(rows,n):
    return [{i:r[j] for i,r in enumerate(rows) if r[j]} for j in range(n)]
def dense(rel,n):return [F(rel.get(i,0)) for i in range(n)]
def evaluate_rows(mons,pts):
    return [[prod_power(p,m) for m in mons] for p in pts]
def poly(mons,coeff):return wire({m:c for m,c in zip(mons,coeff,strict=True) if c})

def spaces(traces,mons):
    require(traces and all(v for v in traces.values()),"empty trace")
    rows={k:evaluate_rows(mons,v) for k,v in traces.items()}
    ar=[v[0] for v in rows.values()]
    E=[p for v in rows.values() for p in v]
    D=[diff(p,v[0]) for v in rows.values() for p in v[1:]]
    A=[diff(q,ar[0]) for q in ar[1:]]
    w=len(mons)
    _,k=columns_kernel(columns(D,w));_,b=columns_kernel(columns(E,w))
    K=[dense(x,w) for x in k];B=[dense(x,w) for x in b]
    signatures=[[dot(row,p) for row in A] for p in K]
    inds,_=columns_kernel([{j:c for j,c in enumerate(v) if c} for v in signatures])
    require(len(inds)==len(K)-len(B)-1,"quotient dimension mismatch")
    return K,B,A,inds

def audit(traces,n,d,heldout=None):
    mons=monomials(n,d);require(len(mons)<=100,"candidate budget")
    K,B,A,inds=spaces(traces,mons)
    sig=lambda p:[dot(r,p) for r in A]
    out={"status":"OBSERVATIONAL_CANDIDATES_ONLY","trial_degree":d,"candidate_count":len(mons),"sample_stationary_dimension":len(K),
         "sample_blind_dimension":len(B),"trace_separating_quotient_dimension":len(inds),
         "sample_stationary_basis":[poly(mons,p) for p in K],"sample_blind_basis":[poly(mons,p) for p in B],
         "trace_separating_representatives":[{"polynomial":poly(mons,K[i]),"anchor_signature":[str(q) for q in sig(K[i])]} for i in inds],
         "physical_law_certified":False,"release_authorized":False}
    if heldout:
        require(set(heldout)<=set(traces),"heldout traces need training anchors")
        both={k:v+heldout.get(k,[]) for k,v in traces.items()}
        J,C,_,jinds=spaces(both,mons)
        jS=[sig(p) for p in J]
        rank,_=columns_kernel([{j:c for j,c in enumerate(v) if c} for v in jS])
        lifts=[]
        for i in inds:
            p=K[i];target=sig(p);rows=[[jS[j][k] for j in range(len(J))] for k in range(len(A))]
            coeff,r=solve(rows,target,len(J))
            rep_ok=all(dot(diff(q,evaluate_rows(mons,[traces[k][0]])[0]),p)==0 for k,v in heldout.items() for q in evaluate_rows(mons,v))
            record={"training_representative":poly(mons,p),"representative_passes":rep_ok,"class_survives":coeff is not None}
            if coeff is not None:
                z=[sum((a*b[j] for a,b in zip(coeff,J,strict=True)),F(0)) for j in range(len(mons))]
                require(sig(z)==target,"invalid lift signature")
                record["lift"]=poly(mons,z)
                record["status"]="REPRESENTATIVE_PASSES" if rep_ok else "REPRESENTATIVE_FAILS_CLASS_SURVIVES"
            else:
                require(not rep_ok,"passing representative missing from joint space")
                record["status"]="CLASS_EXCLUDED_IN_JOINT_TRIAL"
            lifts.append(record)
        out["heldout"]={"joint_stationary_dimension":len(J),"joint_sample_blind_dimension":len(C),
                        "surviving_training_quotient_rank":len(rank),"representative_lifts":lifts,
                        "scope":"same trial space and existing trace anchors, not a physical-law validation"}
    return out

def innovation(traces,trace_id,p,n,d):
    """Rank update for appending exactly one point, optionally a new trace."""
    mons=monomials(n,d);K,B,A,inds=spaces(traces,mons)
    combined={k:v[:] for k,v in traces.items()};combined.setdefault(trace_id,[]).append(p)
    J,C,AA,ii=spaces(combined,mons)
    row=evaluate_rows(mons,[p])[0]
    if trace_id in traces:
        dr=diff(row,evaluate_rows(mons,[traces[trace_id][0]])[0])
        k=int(any(dot(dr,x) for x in K));b=int(any(dot(dr,x) for x in B))
        expected=(-k,-b,-k+b)
    else:
        b=int(any(dot(row,x) for x in B));expected=(0,-b,b)
    actual=(len(J)-len(K),len(C)-len(B),len(ii)-len(inds))
    require(actual==expected,"rank innovation identity failed")
    return {"stationary_change":actual[0],"blind_change":actual[1],"quotient_change":actual[2],"new_trace":trace_id not in traces}
