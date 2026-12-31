"""Recognized Hamiltonian/Nambu structures, chart transport, target-relative memory."""
from fractions import Fraction as F
from itertools import product
from .polynomial import (require,constant,mono,var,add,scale,mul,power,compose,push,
                         diff,integ,lie,divergence,gradient,cross,wire,evaluate)
from .source import Source

def hamiltonian(f):
    require(len(f)==2,"planar field required")
    if divergence(f):return None
    # dH=-f_y dx + f_x dy; closure from div f=0.
    h=integ(scale(f[1],-1),0)
    correction=add(f[0],diff(h,1),-1)
    require(not diff(correction,0),"closedness failed")
    h=add(h,integ(correction,1))
    require(diff(h,1)==f[0] and scale(diff(h,0),-1)==f[1],"Hamiltonian proof failed")
    return h

def proportional(f,g):
    """Exact constant ratio; return None for nonconstant scaling or zero direction."""
    pivot=next(((i,m,c) for i,p in enumerate(g) for m,c in p.items()),None)
    if pivot is None:return None
    i,m,c=pivot;k=f[i].get(m,F(0))/c
    return k if k and all(a==scale(b,k) for a,b in zip(f,g,strict=True)) else None

def memory(src,energy):
    x,y=var(2,0),var(2,1)
    h=power(x,2,2);h1=lie(src.field,h);h2=lie(src.field,h1)
    require(h1==scale(mul(x,y),2),"unexpected observation law")
    outcomes=[];depth1=depth2=0
    for px,py in product(range(-3,4),repeat=2):
        point=(px,py);a,b,c=(evaluate(p,point) for p in (h,h1,h2))
        # Retain the target E, not an arbitrary state reconstruction.
        y2=b*b/(4*a) if a else c/2
        recovered=a*a+2*a+2*y2
        require(recovered==evaluate(energy,point),"target decoder failed")
        require(all(evaluate(p,point)==evaluate(p,(-px,-py)) for p in (h,h1,h2)),"reflection control")
        if a:depth1+=1
        else:depth2+=1
        outcomes.append({"point":list(point),"depth":1 if a else 2,"energy":str(recovered)})
    require(evaluate(h,(0,1))==evaluate(h,(0,2)) and evaluate(h1,(0,1))==evaluate(h1,(0,2)) and evaluate(energy,(0,1))!=evaluate(energy,(0,2)),"memory necessity control")
    require(evaluate(h,(1,0))==evaluate(h,(1,1)) and evaluate(energy,(1,0))!=evaluate(energy,(1,1)),"zero-order control")
    return {"observation":wire(h),"first_act":wire(h1),"second_act":wire(h2),"controls":len(outcomes),
            "first_act_sufficient":depth1,"second_act_required":depth2,"negative_controls":2,
            "scope":"energy and reflection quotient, not signed state"}

def chart(src,energy):
    x,y=var(2,0),var(2,1)
    # nonlinear invertible triangular chart: (u,v)=(x,y+x²)
    phi=[x,add(y,mul(x,x))];inv=[x,add(y,mul(x,x),-1)]
    f=push(src.field,phi,inv);eh=compose(energy,inv)
    require(not lie(f,eh),"transported invariant lost")
    # Tangent and dual pairing preserved exactly at arbitrary probe.
    require(push(f,inv,phi)==list(src.field),"inverse transport failed")
    tests=0
    for q in product(range(-2,3),repeat=2):
        p=tuple(evaluate(v,q) for v in phi)
        require(evaluate(energy,q)==evaluate(eh,p),"scalar transport")
        require(evaluate(f[0],p)==q[1],"visible jet reconstruction")
        require(p[1]-p[0]**2==q[1],"hidden coordinate inverse")
        # Dphi = [[1,0],[2x,1]], tangent transport; dual inverse transpose.
        for v,l in [((1,2),(3,-1)),((-2,1),(0,3))]:
            jv=(v[0],2*q[0]*v[0]+v[1]);dual=(l[0]-2*q[0]*l[1],l[1])
            require(sum(a*b for a,b in zip(jv,dual))==sum(a*b for a,b in zip(v,l)),"typed pairing")
            tests+=1
    stale=compose(energy,[x,y])
    require(lie(f,stale),"stale coordinate control ineffective")
    return Source(f),{"chart":[wire(p) for p in phi],"inverse":[wire(p) for p in inv],
                      "transported_field":[wire(p) for p in f],"transported_energy":wire(eh),
                      "typed_pairing_controls":tests,"stale_untransported_energy_rejected":True}
