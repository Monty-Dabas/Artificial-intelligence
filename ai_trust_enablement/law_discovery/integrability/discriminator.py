"""Complete local polynomial density classification through derivative order two."""
from fractions import Fraction as F
from ..invariant.polynomial import (require,add,scale,mul,diff,integ,evaluate,degree,constant,mono)
from ..invariant.exact import solve,columns_kernel
from ..field.jets import N,u,dx,dxn,evolve,euler,compact

def d(p,n=1):
    for _ in range(n):p=diff(p,0)
    return p

def antiderivative(p,n=1):
    for _ in range(n):p=integ(p,0)
    return p

def f_only(f):
    require(all(sum(m[1:])==0 for m in f),"flux function must depend only on u0")

def source(f):
    f_only(f);return add(mul(f,u(1)),u(3),-1)

def density(f,c=1,C=0,b1=0,b2=0):
    f_only(f)
    A=add(scale(f,F(5,6)*c),constant(N,C))
    B=add(add(antiderivative(add(scale(mul(f,f),F(5,6)*c),scale(f,2*C)),2),
              scale(u(0),b1)),scale(mul(u(0),u(0)),F(b2,2)))
    rho=add(add(scale(mul(u(2),u(2)),F(c,2)),mul(A,mul(u(1),u(1)))),B)
    return rho,A,B

def power(p,k):
    q=constant(N,1)
    for _ in range(k):q=mul(q,p)
    return q

def local_remainder(f,c,A,B):
    terms=[mul(add(scale(d(f),F(5,2)*c),d(A),-3),mul(u(1),power(u(2),2))),
           mul(scale(add(d(A,3),d(f,3),-c),F(1,4)),power(u(1),5)),
           mul(add(mul(A,d(f)),d(B,3),F(-1,2)),power(u(1),3))]
    return add(add(terms[0],terms[1]),terms[2])

def flux(f,c,A,B):
    K=source(f);u1,u2,u3=[u(i) for i in (1,2,3)]
    terms=[scale(mul(mul(f,u1),u3),c),
           scale(mul(mul(d(f),power(u1,2)),u2),-c),
           scale(mul(f,power(u2,2)),F(-c,2)),
           scale(mul(d(f,2),power(u1,4)),F(c,4)),
           scale(power(u3,2),F(-c,2)),
           scale(mul(mul(A,f),power(u1,2)),-1),
           mul(mul(d(A),power(u1,2)),u2),
           mul(A,power(u2,2)),
           scale(mul(d(A,2),power(u1,4)),F(-1,4)),
           antiderivative(mul(d(B),f)),
           scale(mul(d(B),u2),-1),
           scale(mul(d(B,2),power(u1,2)),F(1,2)),
           scale(mul(mul(A,u1),K),2),
           scale(mul(u2,dx(K)),c),
           scale(mul(u3,K),-c)]
    J={}
    for term in terms:J=add(J,term)
    return J

def classify(f):
    K=source(f);laws=[];signatures=[];obstruction=d(f,3)
    for name,c,C,b1,b2 in (("mass",0,0,1,0),("momentum",0,0,0,1),("first_order",0,1,0,0),("second_order",1,0,0,0)):
        rho,A,B=density(f,c,C,b1,b2);J=flux(f,c,A,B)
        R=local_remainder(f,c,A,B)
        require(add(evolve(rho,K),dx(J),-1)==R,"remainder identity")
        require(R==scale(mul(obstruction,power(u(1),5)),F(-c,24)),"closed discriminator identity")
        if R:
            require(euler(R),"nonzero residual is a trivial derivative")
            rejected={"name":name,"residual":compact(R),"euler_residual":compact(euler(R))}
        else:
            require(euler(rho),"trivial representative")
            signatures.append(euler(rho))
            laws.append({"name":name,"density":compact(rho),"flux":compact(J),"signature":compact(euler(rho))})
    require(len(columns_kernel(signatures)[0])==len(laws),"dependent law representatives")
    return {"status":"SECOND_ORDER_CLASS_EXISTS" if not obstruction else "SECOND_ORDER_CLASS_OBSTRUCTED",
            "f_third_derivative":compact(obstruction),"dimension_through_order_2":len(laws),
            "laws":laws,"obstruction":rejected if obstruction else None}

def learn_function(raw,compare=None,max_degree=8):
    require(type(max_degree) is int and 0<=max_degree<=12,"function degree budget")
    pts=[];vals=[];trace=[]
    def acquire(x):
        require(x not in pts,"duplicate function report")
        v=raw(x);require(type(v) is int or isinstance(v,F),"nonexact report")
        pts.append(x);vals.append(F(v))
    acquire(0)
    if compare is None:return {"status":"PROVISIONAL","points":pts,"function":None}
    for d0 in range(max_degree+1):
        while len(pts)<d0+1:acquire(next(x for x in range(d0+2) if x not in pts))
        a=[[F(x)**k for k in range(d0+1)] for x in pts]
        coeff,rank=solve(a,vals,d0+1)
        if coeff is None:
            trace.append({"degree":d0,"status":"INCONSISTENT_TRIAL"})
            continue
        require(rank==d0+1,"non-unisolvent one-dimensional source")
        p={ (i,)+(0,)*(N-1):v for i,v in enumerate(coeff) if v}
        x,proof=compare(p,tuple(pts))
        if x is None:
            require(not proof["residual"],"nonzero source comparison")
            return {"status":"EXACT_FUNCTION","degree":d0,"function":compact(p),"points":pts,"reports":[str(x) for x in vals],"trace":trace},p
        require(proof["residual"],"missing function contrast")
        acquire(x)
        require(evaluate(p,(x,)+(0,)*(N-1))!=vals[-1],"function contrast failed")
        trace.append({"degree":d0,"status":"CONTRAST","point":x,"residual":proof["residual"]})
    return {"status":"DEGREE_BUDGET_EXHAUSTED","points":pts,"trace":trace,"function":None}

def common_order_two(f,g):
    """Exact common local polynomial quotient through order two."""
    coeffs=[(0,0,1,0),(0,0,0,1),(0,1,0,0)]
    if not d(f,3):coeffs.append((1,0,0,0))
    densities=[density(f,*v)[0] for v in coeffs]
    cols=[euler(evolve(p,source(g))) for p in densities]
    inds,rels=columns_kernel(cols)
    laws=[]
    for r in rels:
        p={}
        for i,c in r.items():p=add(p,densities[i],c)
        require(not euler(evolve(p,source(f))) and not euler(evolve(p,source(g))),"common law residual")
        laws.append(compact(p))
    same=not d(add(f,g,-1))
    require(len(laws)==(len(densities) if same else 2),"source equivalence classification mismatch")
    return {"same_full_local_law_space":same,"common_order_two_dimension":len(laws),"laws":laws,
            "derivative_difference":compact(d(add(f,g,-1)))}

def inverse_from_storage(B):
    """Given normalized first-order storage rho=u1²+B(u), recover f modulo constant."""
    f_only(B)
    return scale(antiderivative(d(B,3)),F(1,2))

def recover_clock_transport(normalized_zero_constant_f,raw):
    """Two formal-jet reports recover dispersion b and drift a."""
    require(evaluate(normalized_zero_constant_f,(0,)*N)==0,"constant gauge not removed")
    q0=(0,0,0,1)+(0,)*(N-4)
    q1=(0,1)+(0,)*(N-2)
    b=-raw(q0);a=raw(q1)
    require((type(b) is int or isinstance(b,F)) and (type(a) is int or isinstance(a,F)) and b,"invalid exact transport reports")
    return add(scale(source(normalized_zero_constant_f),b),scale(u(1),a)),{"dispersion":str(b),"transport":str(a),"probes":[list(q0),list(q1)]}
