"""Adaptive point/jet recognition of exact law kernels and vector fields."""
from fractions import Fraction as F
from .polynomial import require,monomials,prod_power,wire,evaluate
from .exact import columns_kernel,solve
from .source import basis

def discover(n,d,kind,query,proof=None,sink_degree=0):
    bank=basis(n,d,kind,sink_degree)
    require(len(bank)<=256,"candidate count budget")
    cols=[{} for _ in bank];seen=[];trace=[];verified={};proof_calls=0
    def acquire(pt):
        require(pt not in seen,"repeated point")
        raw=query(kind,bank,pt)
        require(len(raw)==len(bank),"wrong raw vector")
        width=n if kind=="symmetry" else 1
        require(all(len(r)==width and all(type(v) is int or isinstance(v,F) for v in r) for r in raw),"invalid raw vector")
        k=len(seen)
        for j,r in enumerate(raw):
            cols[j].update({(k,i):F(v) for i,v in enumerate(r) if v})
        seen.append(pt)
    acquire((0,)*n)
    while True:
        inds,laws=columns_kernel(cols)
        if proof is None:return {"status":"PROVISIONAL","candidates":len(bank),"rank":len(inds),"points":[list(p) for p in seen],"laws":[]}
        changed=False;cert=[]
        for r in laws:
            key=tuple(r.items())
            if key in verified:p=verified[key];point=None
            else:
                point,p=proof(r,tuple(seen));proof_calls+=1
            require(p["relation"]==[[j,str(c)] for j,c in r.items()],"misbound proof")
            if point is None:
                require(p["status"]=="PROVED" and not any(p["residual"]),"invalid zero proof")
                verified[key]=p;cert.append(p)
            else:
                require(p["status"]=="NOT_ZERO" and any(p["residual"]),"invalid contrast")
                before=len(inds);acquire(point)
                # Reuse acquired raw data, preserve exact signed response.
                k=len(seen)-1;width=n if kind=="symmetry" else 1
                residual=[sum((c*cols[j].get((k,i),0) for j,c in r.items()),F(0)) for i in range(width)]
                require(any(residual),"raw contrast not confirmed")
                after=len(columns_kernel(cols)[0])
                require(after>before,"no rank innovation")
                # Exact complementary restriction: B on the previous nullspace.
                innovation_cols=[{i:v for i in range(width)
                                  if (v:=sum((c*cols[j].get((k,i),0) for j,c in old.items()),F(0)))}
                                 for old in laws]
                innovation_rank=len(columns_kernel(innovation_cols)[0])
                require(innovation_rank==after-before,"complementary rank identity failed")
                trace.append({"point":list(point),"rank_before":before,"rank_after":after,"innovation_rank":innovation_rank,
                              "contrast":p,"raw_signed_residue":[str(v) for v in residual]})
                changed=True;break
        if not changed:break
    return {"status":"EXACT_KERNEL_FOR_TRIAL_SPACE","kind":kind,"dimension":n,"degree":d,
            "sink_degree":sink_degree,"candidates":len(bank),"rank":len(inds),"law_count":len(cert),
            "points":[list(p) for p in seen],"proof_calls":proof_calls,
            "raw_coordinate_columns":len(bank)*len(seen),"independent_indices":inds,
            "laws":cert,"refinements":trace}

def learn_field(n,query,check,max_degree=6):
    """No degree given to learner; increasing trial spaces and proof-guided contrasts."""
    require(type(max_degree) is int and 0<=max_degree<=8,"degree search budget")
    seen={};trace=[]
    def ask(pt):
        if pt not in seen:
            values=query(pt)
            require(len(values)==n and all(type(v) is int or isinstance(v,F) for v in values),"exact raw field required")
            seen[pt]=tuple(map(F,values))
    for d in range(max_degree+1):
        mons=monomials(n,d)
        # Simplex grid of total degree <=d is an interpolation basis.
        for pt in mons:ask(pt)
        rows=[[prod_power(pt,a) for a in mons] for pt in seen]
        sols=[solve(rows,[v[j] for v in seen.values()],len(mons)) for j in range(n)]
        if any(x is None for x,r in sols):
            trace.append({"degree":d,"status":"INCONSISTENT_WITH_RETAINED_DATA","points":len(seen)})
            continue
        require(all(r==len(mons) for x,r in sols),"unisolvent grid failure")
        pred=[{a:c for a,c in zip(mons,x,strict=True) if c} for x,r in sols]
        if check is None:
            return {"status":"PROVISIONAL","degree":d,"predicted_field":[wire(p) for p in pred],"points":len(seen),"trace":trace}
        point=check(pred)
        if point is None:
            return {"status":"EXACT_SOURCE_FIELD","degree":d,"predicted_field":[wire(p) for p in pred],"points":len(seen),"trace":trace}
        require(point not in seen,"source disagreement on retained point")
        ask(point)
        guess=[evaluate(p,point) for p in pred];raw=seen[point]
        require(tuple(guess)!=raw,"unconfirmed field contrast")
        trace.append({"degree":d,"status":"REFUTED","point":list(point),"predicted":[str(v) for v in guess],
                      "actual":[str(v) for v in raw],"points":len(seen)})
    return {"status":"SEARCH_BUDGET_EXHAUSTED","points":len(seen),"trace":trace}
