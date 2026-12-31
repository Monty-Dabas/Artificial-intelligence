"""Linearized rational laws, explicit decomposability and denominator guards."""
from fractions import Fraction as F
from itertools import combinations
from ..invariant.polynomial import (require,monomials,prod_power,mono,add,scale,mul,diff,lie,
                                    evaluate,degree,wire)
from ..invariant.exact import columns_kernel

def pairs(m):
    return tuple(combinations(range(m),2))

def signed(lam,i,j):
    if i==j:return F(0)
    return F(lam.get((i,j),0)) if i<j else -F(lam.get((j,i),0))

def decompose(lam,m):
    """Explicit Pluecker witness or rank-two wedge factorization."""
    if not lam:return {"status":"ZERO_WEDGE"}
    i,j=min(lam);pivot=F(lam[i,j])
    p=[-signed(lam,j,k)/pivot for k in range(m)]
    q=[signed(lam,i,k) for k in range(m)]
    for k,l in pairs(m):
        reconstructed=p[k]*q[l]-p[l]*q[k]
        if reconstructed!=signed(lam,k,l):
            return {"status":"NOT_DECOMPOSABLE","witness":[i,j,k,l],
                    "expected":str(signed(lam,k,l)),"rank_two_prediction":str(reconstructed)}
    return {"status":"DECOMPOSABLE","p":p,"q":q}

def exact_division(a,b):
    """Single polynomial divisor, graded lex long division. None on remainder."""
    require(b,"zero divisor")
    r=dict(a);q={}
    def order(m):return sum(m),m
    lm=max(b,key=order);lc=b[lm]
    while r:
        rm=max(r,key=order)
        if any(i<j for i,j in zip(rm,lm,strict=True)):return None
        t=mono(tuple(i-j for i,j in zip(rm,lm,strict=True)),r[rm]/lc)
        q=add(q,t);r=add(r,mul(t,b),-1)
    return q

def ratio_proof(src,mons,lam):
    d=decompose(lam,len(mons))
    if d["status"]!="DECOMPOSABLE":return d
    p={a:c for a,c in zip(mons,d["p"],strict=True) if c}
    q={a:c for a,c in zip(mons,d["q"],strict=True) if c}
    require(p and q,"trivial ratio")
    dp=lie(src.field,p);dq=lie(src.field,q)
    residual=add(mul(q,dp),mul(p,dq),-1)
    if residual:return {"status":"REJECTED_NONZERO_RESIDUAL","residual":wire(residual)}
    cp=exact_division(dp,p);cq=exact_division(dq,q)
    cofactor=wire(cp) if cp is not None and cp==cq else None
    return {"status":"PROVED_RATIONAL_INVARIANT","numerator":wire(p),"denominator":wire(q),
            "guard":"denominator != 0","shared_polynomial_cofactor":cofactor,
            "source_sha256":src.identity,"residual":[]}

class WedgeSource:
    def __init__(self,src,d):
        self.src=src;self.mons=monomials(src.n,d);self.pairs=pairs(len(self.mons))
        require(len(self.pairs)<=256,"wedge candidate budget")
        polys=[mono(m) for m in self.mons]
        actions=[lie(src.field,p) for p in polys]
        self.columns=[add(mul(polys[j],actions[i]),mul(polys[i],actions[j]),-1) for i,j in self.pairs]

    def raw(self,pt):
        f,_=self.src.jet(pt);values=[];acts=[]
        for a in self.mons:
            values.append(prod_power(pt,a));g=[]
            for i,k in enumerate(a):
                if k:
                    m=list(a);m[i]-=1;g.append(k*prod_power(pt,m))
                else:g.append(F(0))
            acts.append(sum((u*v for u,v in zip(g,f,strict=True)),F(0)))
        return [values[j]*acts[i]-values[i]*acts[j] for i,j in self.pairs]

    def proof(self,relation,seen):
        p={}
        for j,c in relation.items():p=add(p,self.columns[j],c)
        if p:
            witness=self.src.contrast([p])
            require(all(not evaluate(p,x) for x in seen) and witness not in seen,"source mismatch")
        else:witness=None
        return witness,{"relation":[[j,str(c)] for j,c in relation.items()],
                        "residual":wire(p),"source_sha256":self.src.identity,
                        "status":"PROVED_LINEAR_WEDGE" if not p else "NOT_ZERO"}

def discover(n,d,raw,prove=None):
    mons=monomials(n,d);pair_bank=pairs(len(mons))
    require(0<len(pair_bank)<=256,"wedge trial budget")
    cols=[{} for _ in pair_bank];seen=[];trace=[];memo={};calls=0
    def acquire(point):
        require(point not in seen,"duplicate observation")
        values=raw(point)
        require(len(values)==len(pair_bank) and all(type(v) is int or isinstance(v,F) for v in values),"invalid raw responses")
        for j,v in enumerate(values):
            if v:cols[j][len(seen)]=F(v)
        seen.append(point)
    acquire((0,)*n)
    while True:
        inds,laws=columns_kernel(cols)
        if prove is None:return {"status":"PROVISIONAL","points":[list(pt) for pt in seen],"wedge_laws":[],"ratios":[]}
        changed=False;cert=[]
        for rel in laws:
            key=tuple(rel.items())
            if key in memo:pt=None;p=memo[key]
            else:pt,p=prove(rel,tuple(seen));calls+=1
            require(p["relation"]==[[j,str(c)] for j,c in rel.items()],"misbound wedge proof")
            if pt is None:
                require(p["status"]=="PROVED_LINEAR_WEDGE" and not p["residual"],"bad wedge proof")
                memo[key]=p;cert.append(p)
            else:
                require(p["status"]=="NOT_ZERO","bad wedge contrast")
                before=len(inds);acquire(pt)
                residue=sum((c*cols[j].get(len(seen)-1,0) for j,c in rel.items()),F(0))
                require(residue,"raw wedge contrast failed")
                after=len(columns_kernel(cols)[0]);require(after>before,"wedge rank not refined")
                trace.append({"point":list(pt),"rank_before":before,"rank_after":after,"residue":str(residue),"proof":p})
                changed=True;break
        if not changed:break
    return {"status":"EXACT_WEDGE_KERNEL_FOR_TRIAL","degree":d,"monomials":len(mons),"pairs":len(pair_bank),
            "rank":len(inds),"basis_dimension":len(cert),"wedge_laws":cert,"points":[list(pt) for pt in seen],
            "proof_calls":calls,"trace":trace,"independent_indices":inds}

def decode_relation(proof,pair_bank):
    return {pair_bank[j]:F(c) for j,c in proof["relation"]}

def search_ratios(src,mons,pair_bank,wedge_laws):
    """Check every discovered kernel-basis vector; finite candidate search only."""
    out=[];rejected=[]
    for index,proof in enumerate(wedge_laws):
        lam=decode_relation(proof,pair_bank)
        p=ratio_proof(src,mons,lam)
        if p["status"]=="PROVED_RATIONAL_INVARIANT":out.append(dict(p,law_index=index))
        else:rejected.append(dict(p,law_index=index))
    return {"candidate_basis_ratios":out,"nondecomposable_basis_vectors":rejected,
            "scope":"basis-vector search; not exhaustive over decomposable linear combinations"}

def guarded_value(proof,pt,n):
    from ..invariant.polynomial import unwire
    require(proof["status"]=="PROVED_RATIONAL_INVARIANT","unproved ratio")
    p=unwire(proof["numerator"],n);q=unwire(proof["denominator"],n)
    den=evaluate(q,pt)
    return {"status":"DEFINED","value":str(evaluate(p,pt)/den)} if den else {"status":"DENOMINATOR_ZERO","value":None}
