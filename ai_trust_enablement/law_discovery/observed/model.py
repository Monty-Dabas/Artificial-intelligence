"""Observation inequalities for F_theta = sum theta_j B_j."""
from fractions import Fraction as F
from ..invariant.polynomial import require,diff,add as padd,scale as pscale,lie,monomials,mono,wire
from ..invariant.exact import columns_kernel
from . import interval as I
from .polytope import Region

class Model:
    def __init__(self,basis,box):
        self.basis=basis;self.box=box;self.n=len(basis[0]);self.p=len(basis)
        require(1<=self.n<=3 and 1<=self.p<=4 and len(box)==self.p and all(len(b)==self.n for b in basis),"model dimensions")
    def field(self,theta):
        fields=[{} for _ in range(self.n)]
        for c,b in zip(theta,self.basis,strict=True):
            for i,p in enumerate(b):fields[i]=padd(fields[i],pscale(p,c))
        return fields
    def derivative(self,state,i,indices=()):
        return I.total(I.mul(c,I.polynomial(self._partial(b[i],indices),state)) for c,b in zip(self.box,self.basis,strict=True))
    @staticmethod
    def _partial(p,indices):
        for i in indices:p=diff(p,i)
        return p
    def tube(self,y0,y1,h,domain):
        require(h>0 and all(I.contains(d,y) for d,y in zip(domain,y0,strict=True)) and all(I.contains(d,y) for d,y in zip(domain,y1,strict=True)),"observation outside domain or nonpositive time")
        if self.n==1:
            # Scalar autonomous locally Lipschitz trajectory is monotone
            # (or constant); the endpoint hull bounds the entire path.
            return (I.hull(y0[0],y1[0]),),"SCALAR_ENDPOINT_HULL"
        speed=[I.absmax(self.derivative(domain,i)) for i in range(self.n)]
        tube=tuple((l-h*v,u+h*v) for (l,u),v in zip(y0,speed,strict=True))
        # A strict interior tube makes this an exit-time proof, not a
        # circular assumption that the unobserved path stays in domain.
        require(all(d[0]<x[0] and x[1]<d[1] for d,x in zip(domain,tube,strict=True)),"domain-tube margin insufficient; refine time step or supply wider justified domain")
        # An endpoint outside this tube is a certified contradiction.
        if any(a[1]<b[0] or b[1]<a[0] for a,b in zip(tube,y1,strict=True)):
            return tube,"ENDPOINT_OUTSIDE_REACHABLE_TUBE"
        return tube,"EXIT_TIME_TUBE"
    def acceleration2(self,tube,i):
        # d²/dt² F_i = Hess(F_i)[F,F] + DF_i DF F.
        v=[self.derivative(tube,j) for j in range(self.n)]
        J=[[self.derivative(tube,j,(k,)) for k in range(self.n)] for j in range(self.n)]
        H=[[self.derivative(tube,i,(j,k)) for k in range(self.n)] for j in range(self.n)]
        return I.total([I.mul(H[j][k],I.mul(v[j],v[k])) for j in range(self.n) for k in range(self.n)]+
                       [I.mul(J[i][j],I.mul(J[j][k],v[k])) for j in range(self.n) for k in range(self.n)])
    def slab(self,features,response,error=F(0)):
        row=tuple(I.mid(x) for x in features)
        eps=error+sum((I.rad(x)*I.absmax(v) for x,v in zip(features,self.box,strict=True)),F(0))
        return row,response[0]-eps,response[1]+eps,eps
    def rate_constraints(self,state,rate):
        return [("rate:"+str(i),*self.slab([I.polynomial(b[i],state) for b in self.basis],rate[i])) for i in range(self.n)]
    def trajectory_constraints(self,y0,y1,h,domain):
        tube,method=self.tube(y0,y1,h,domain)
        if method=="ENDPOINT_OUTSIDE_REACHABLE_TUBE":
            return [("unreachable_endpoint",(F(0),)*self.p,F(1),F(1),F(0))],method,tube
        z=[]
        for i in range(self.n):
            response=I.scale(I.sub(y1[i],y0[i]),1/h)
            natural=[I.polynomial(b[i],tube) for b in self.basis]
            z.append(("integral:"+str(i),*self.slab(natural,response)))
            end=[I.scale(I.add(I.polynomial(b[i],y0),I.polynomial(b[i],y1)),F(1,2)) for b in self.basis]
            e=h*h*I.absmax(self.acceleration2(tube,i))/12
            z.append(("trapezoid:"+str(i),*self.slab(end,response,e)))
        return z,method,tube
    def invariants(self,region,degree):
        require(region.vertices,"no laws admitted for excluded model")
        mons=monomials(self.n,degree);require(len(mons)<=80,"law candidate budget")
        # Affine basis of region differences suffices because Lie derivative
        # is linear in theta. Keep exact basis vertices and verify all.
        v0=region.vertices[0]
        inds,_=columns_kernel([{j:x-y for j,(x,y) in enumerate(zip(v,v0,strict=True)) if x!=y} for v in region.vertices[1:]])
        representatives=[v0]+[region.vertices[i+1] for i in inds]
        fields=[self.field(v) for v in representatives]
        cols=[]
        for m in mons:
            cols.append({(i,k):c for i,f in enumerate(fields) for k,c in lie(f,mono(m)).items()})
        inds2,rels=columns_kernel(cols)
        laws=[]
        for r in rels:
            p={mons[i]:F(c) for i,c in r.items()}
            require(all(not lie(self.field(v),p) for v in region.vertices),"law replay failed")
            laws.append(wire(p))
        return {"degree":degree,"dimension_including_constant":len(laws),"laws":laws,"affine_basis_size":len(representatives),
                "scope":"all fixed polynomial laws in finite degree space common to the rational OUTER parameter set"}
