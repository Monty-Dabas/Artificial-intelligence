"""Set-membership discovery for affine polynomial source families."""
from ..invariant.polynomial import (F,require,var,mono,monomials,mul,add,scale,lie,wire)
from ..invariant.exact import columns_kernel
from .polytope import q,dot

def field(theta):
    k,a,g=map(q,theta);x,y=var(2,0),var(2,1)
    return [y,add(add(scale(x,-k),mono((3,0),-a)),scale(y,-g))]

def storage(theta):
    k,a,_=map(q,theta)
    return add(add(mono((0,2)),mono((2,0),k)),mono((4,0),a/2))

def probe_row(point):
    x,y=map(q,point);return (x,x**3,y)

def robust_kernel(region,degree):
    require(region.vertices,"empty source set")
    mons=monomials(2,degree)
    columns=[]
    for m in mons:
        c={}
        for j,v in enumerate(region.vertices):
            for power,coefficient in lie(field(v),mono(m)).items():c[j,power]=coefficient
        columns.append(c)
    inds,relations=columns_kernel(columns)
    laws=[]
    for r in relations:
        p={mons[i]:q(v) for i,v in r.items()}
        require(all(not lie(field(v),p) for v in region.vertices),"vertex law residual")
        laws.append(wire(p))
    return {"degree":degree,"rank":len(inds),"dimension":len(laws),"laws":laws,
            "scope":"common fixed coefficient polynomial laws of every feasible source"}

def coefficient_bounds(region,p):
    """Exact extrema of each residual coefficient; these need not be simultaneous."""
    require(region.vertices,"empty source set")
    residuals=[lie(field(v),p) for v in region.vertices]
    powers=sorted(set().union(*(r.keys() for r in residuals)))
    out=[]
    for m in powers:
        vals=[r.get(m,F(0)) for r in residuals];a,b=min(vals),max(vals)
        out.append({"power":list(m),"min":str(a),"max":str(b),
                    "min_at":[str(x) for x in region.vertices[vals.index(a)]],
                    "max_at":[str(x) for x in region.vertices[vals.index(b)]]})
    return out

def storage_status(region):
    require(region.vertices,"empty source set")
    # Parametric energy, not a single recovered fixed-coefficient law.
    for v in region.vertices:
        require(lie(field(v),storage(v))==mono((0,2),-2*v[2]),"storage identity")
    lo,hi,_,_=region.bounds((0,0,1))
    return {"gamma_range":[str(lo),str(hi)],
            "status":"CONSERVATIVE_FAMILY" if lo==hi==0 else
                     "STRICT_LOSS_WHEN_Y_NONZERO" if lo>0 else
                     "NONINCREASING" if lo>=0 else
                     "NONDECREASING" if hi<=0 else "SIGN_UNRESOLVED",
            "parametric_identity":"D_theta E_theta = -2 gamma y^2"}

def residual_bound_on_box(coefficient_record,box):
    radius=[max(abs(q(a)),abs(q(b))) for a,b in box]
    total=F(0)
    for row in coefficient_record:
        m=row["power"];c=max(abs(q(row["min"])),abs(q(row["max"])))
        for r,k in zip(radius,m,strict=True):c*=r**k
        total+=c
    return total
