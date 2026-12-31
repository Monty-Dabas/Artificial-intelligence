"""Symbolic chain-rule certificate with arbitrary f, A, B derivative slots."""
from fractions import Fraction as F
from ..invariant.polynomial import require,add,mul,scale,var,diff,constant

NAMES=tuple([f"u{i}" for i in range(7)]+[f"{s}{i}" for s in "fAB" for i in range(6)]+["c","W"])
N=len(NAMES)
V={name:var(N,i) for i,name in enumerate(NAMES)}
def P(name):return V[name]
def plus(*args):
    out={}
    for a in args:out=add(out,a)
    return out
def times(*args):
    out=constant(N,1)
    for a in args:out=mul(out,a)
    return out
def sq(a):return mul(a,a)
def pow_(a,n):return times(*([a]*n))
def D(q):
    out={}
    for i,n in enumerate(NAMES):
        p=diff(q,i)
        if not p:continue
        if n=="c":continue
        if n=="W":r=times(P("B1"),P("f0"),P("u1"))
        else:
            target=n[0]+str(int(n[1:])+1)
            require(target in V,"formal derivative budget")
            r=P(target)
            if n[0]!="u":r=mul(r,P("u1"))
        out=add(out,mul(p,r))
    return out
def partial0(q):
    out=diff(q,NAMES.index("u0"))
    for i,n in enumerate(NAMES):
        if n[0] in "fAB":
            p=diff(q,i)
            if p:
                target=n[0]+str(int(n[1:])+1)
                require(target in V,"partial derivative budget")
                out=add(out,mul(p,P(target)))
        elif n=="W":
            out=add(out,times(diff(q,i),P("B1"),P("f0")))
    return out

def E(q):
    out=partial0(q)
    for j in range(1,7):
        p=diff(q,NAMES.index(f"u{j}"))
        if p:
            for _ in range(j):p=D(p)
            out=add(out,p,(-1)**j)
    return out

def encode(p):
    return [[[[NAMES[i],k] for i,k in enumerate(m) if k],str(v)] for m,v in sorted(p.items())]

def verify():
    u1,u2,u3=[P(f"u{i}") for i in (1,2,3)]
    f,f1,f2,f3=[P(f"f{i}") for i in range(4)]
    A,A1,A2,A3=[P(f"A{i}") for i in range(4)]
    B1,B2,B3=[P(f"B{i}") for i in (1,2,3)];c=P("c")
    K=add(mul(f,u1),u3,-1)
    # Direct time derivative of rho = c*u2²/2 + A(u0)*u1²+B(u0).
    T=plus(times(c,u2,D(D(K))),times(A1,K,sq(u1)),scale(times(A,u1,D(K)),2),times(B1,K))
    C=add(scale(mul(c,f1),F(5,2)),A1,-3)
    H=scale(add(A3,mul(c,f3),-1),F(1,4))
    G=add(mul(A,f1),B3,F(-1,2))
    R=plus(times(C,u1,sq(u2)),times(H,pow_(u1,5)),times(G,pow_(u1,3)))
    J=plus(times(c,f,u1,u3),scale(times(c,f1,sq(u1),u2),-1),
           scale(times(c,f,sq(u2)),F(-1,2)),scale(times(c,f2,pow_(u1,4)),F(1,4)),
           scale(times(c,sq(u3)),F(-1,2)),scale(times(A,f,sq(u1)),-1),times(A1,sq(u1),u2),
           times(A,sq(u2)),scale(times(A2,pow_(u1,4)),F(-1,4)),P("W"),
           scale(times(B1,u2),-1),scale(times(B2,sq(u1)),F(1,2)),
           scale(times(A,u1,K),2),times(c,u2,D(K)),scale(times(c,u3,K),-1))
    residual=add(add(T,D(J),-1),R,-1)
    require(not residual,"universal chain-rule residual mismatch")
    # Highest derivative coefficients force all three remainder factors to vanish.
    high=diff(E(R),NAMES.index("u4"))
    require(high==scale(times(C,u1),2),"unexpected u4 coefficient")
    lower=E(plus(times(H,pow_(u1,5)),times(G,pow_(u1,3))))
    coeff=diff(lower,NAMES.index("u2"))
    require(coeff==plus(scale(times(H,pow_(u1,3)),-20),scale(times(G,u1),-6)),"unexpected u2 coefficient")
    return {"formal_variables":list(NAMES),"universal_identity_residual":encode(residual),"u4_coefficient":encode(high),"u2_after_first_gate":encode(coeff),"remainder":encode(R)}
