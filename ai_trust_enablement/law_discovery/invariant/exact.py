"""Sparse rational column elimination, canonical relations, exact fit."""
from fractions import Fraction as F
from math import lcm,gcd
from .polynomial import require,add

def normalize(a):
    if not a:return {}
    d=lcm(*(v.denominator for v in a.values()))
    q={i:int(v*d) for i,v in a.items() if v}
    g=gcd(*q.values())
    return {i:q[i]//g for i in sorted(q)}

def columns_kernel(columns):
    pivots=[];independent=[];laws=[]
    for j,col in enumerate(columns):
        v={k:F(a) for k,a in col.items() if a};r={j:F(1)}
        for p,b,c in pivots:
            if p in v:
                f=v[p];v=add(v,b,-f);r=add(r,c,-f)
        if not v:
            laws.append(normalize(r));continue
        p=min(v);f=v[p]
        pivots.append((p,{k:a/f for k,a in v.items()},{k:a/f for k,a in r.items()}))
        independent.append(j)
    return independent,laws

def solve(a,b,n):
    rows=[list(map(F,r))+[F(y)] for r,y in zip(a,b,strict=True)]
    pivots=[]
    for j in range(n):
        i=len(pivots)
        k=next((k for k in range(i,len(rows)) if rows[k][j]),None)
        if k is None:continue
        rows[i],rows[k]=rows[k],rows[i]
        s=rows[i][j];rows[i]=[q/s for q in rows[i]]
        for k in range(len(rows)):
            if k!=i and rows[k][j]:
                s=rows[k][j];rows[k]=[x-s*y for x,y in zip(rows[k],rows[i],strict=True)]
        pivots.append(j)
    if any(not any(r[:n]) and r[n] for r in rows):return None,len(pivots)
    x=[F(0)]*n
    for i,j in enumerate(pivots):x[j]=rows[i][n]
    return x,len(pivots)
