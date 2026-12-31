"""MR-04 future-complete linear state for explicitly declared ORQ feature actions."""
from fractions import Fraction as F
from .streaming import RowBank

def exact(x):
    if isinstance(x,bool) or not isinstance(x,(int,str,F)):raise ValueError("exact rational input required")
    return F(x)
def rows(A,n):
    A=[tuple(map(exact,r)) for r in A]
    if any(len(r)!=n for r in A):raise ValueError("wrong width")
    return A
def rowmul(v,A):
    return tuple(sum((v[i]*A[i][j] for i in range(len(v))),F(0)) for j in range(len(v)))
def dot(a,b):return sum((x*y for x,y in zip(a,b,strict=True)),F(0))
def encode(B,x):
    x=tuple(map(exact,x))
    return tuple(dot(r,x) for r in B)
def coeff(bank,row):
    r=list(row); out=[]
    for p,b in sorted(bank.rows.items()):
        c=r[p];out.append(c);r=[x-c*y for x,y in zip(r,b,strict=True)]
    if any(r):raise ValueError("unclosed row")
    return tuple(out)
def compile_future(E,actions,n):
    if type(n) is not int or n<1 or n>100:raise ValueError("dimension budget")
    E=rows(E,n); A={k:rows(v,n) for k,v in actions.items()}
    if any(not isinstance(k,str) or not k or len(v)!=n for k,v in A.items()):raise ValueError("bad action")
    bank=RowBank(n)
    for r in E:bank.add(r)
    initial=len(bank.rows);history=[initial]
    while True:
        before=bank.basis()
        for x in before:
            for a in A.values():bank.add(rowmul(x,a))
        history.append(len(bank.rows))
        if history[-1]==history[-2]:break
    B=tuple(tuple(r) for r in bank.basis())
    updates={k:tuple(coeff(bank,rowmul(r,a)) for r in B) for k,a in A.items()}
    read=tuple(coeff(bank,r) for r in E)
    return {"basis":B,"update":updates,"read":read,"rank":len(B),"present_rank":initial,
            "extra":len(B)-initial,"rank_history":history}
def apply(machine,state,action):
    if action not in machine["update"]:raise ValueError("undeclared action")
    if len(state)!=machine["rank"]:raise ValueError("wrong retained state")
    return encode(machine["update"][action],state)
