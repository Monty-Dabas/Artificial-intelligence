from .future_memory import compile_future,encode,apply,rowmul
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from hashlib import sha256
import json,sys
ROOT=Path(__file__).parent
def check(p):
    if not p:raise RuntimeError("future memory control failed")
def basis_row(i,n=6): return tuple(F(j==i) for j in range(n))
def rank(A,n):
    # Independent dense column-oriented elimination.
    M=[[F(r[j]) for r in A] for j in range(n)];k=0
    for j in range(len(A)):
        p=next((i for i in range(k,n) if M[i][j]),None)
        if p is None:continue
        M[k],M[p]=M[p],M[k]
        for i in range(k+1,n):
            c=M[i][j]/M[k][j];M[i]=[a-c*b for a,b in zip(M[i],M[k],strict=True)]
        k+=1
    return k
def feats(x,y):return tuple(map(F,(1,x,y,x*x,x*y,y*y)))
def run():
    I=[basis_row(i) for i in range(6)]
    swap=[I[i] for i in (0,2,1,5,4,3)]
    shift=[I[0],tuple(a+b for a,b in zip(I[0],I[1])),I[2],
           tuple(a+2*b+c for a,b,c in zip(I[0],I[1],I[3])),
           tuple(a+b for a,b in zip(I[2],I[4])),I[5]]
    A={"swap":swap,"shift_x":shift}
    E=[I[3]];m=compile_future(E,A,6)
    # Whole declared linear carrier: explicit word enumeration, not fitted observations.
    current=E[:]; allrows=current[:]
    for _ in range(6-rank(E,6)):
        current=[rowmul(r,a) for r in current for a in A.values()];allrows+=current
    check(rank(allrows,6)==m["rank"]==5 and m["extra"]==4)
    check(rank(allrows+list(m["basis"]),6)==m["rank"])
    check(m["rank_history"][-1]==m["rank_history"][-2])
    raw=(ROOT/"EXAMPLES.json").read_bytes();data=json.loads(raw)
    pts=[feats(F(x),F(y)) for trace in data["circles"]["traces"].values() for x,y in trace]
    # Test all basis vectors too, not only the nonlinear feature manifold.
    cases=0
    for x in pts+I:
        for depth in range(5):
            for word in product(A,repeat=depth):
                full=x;small=encode(m["basis"],x)
                for a in word:full=encode(A[a],full);small=apply(m,small,a)
                check(encode(E,full)==encode(m["read"],small));cases+=1
    x,y=feats(F(1),F(0)),feats(F(-1),F(0))
    check(encode(E,x)==encode(E,y) and encode(E,encode(shift,x))!=encode(E,encode(shift,y)))
    # Same visible row and observability after arbitrary unlisted action is NOT guaranteed.
    zero=tuple(F(0) for _ in range(6)); hidden=I[4]
    check(encode(m["basis"],hidden)==encode(m["basis"],zero))
    bad=I[:];bad[3]=I[4]
    check(encode(E,encode(bad,hidden))!=encode(E,encode(bad,zero)))
    try:apply(m,encode(m["basis"],x),"unknown")
    except ValueError:pass
    else:raise RuntimeError("unknown action accepted")
    # Degenerate and already-invariant carriers.
    check(compile_future([],{},6)["rank"]==0)
    check(compile_future(I,A,6)["extra"]==0)
    return {"schema":"orq-future-memory/1","source_sha256":sha256(raw).hexdigest(),
      "implementation_sha256":sha256((ROOT/"future_memory.py").read_bytes()).hexdigest(),
      "observations":len(pts),"full_coordinates":6,"minimal_future_coordinates":m["rank"],"extra_over_present":m["extra"],
      "matched_word_enumeration_rank":rank(allrows,6),"enumerated_rows":len(allrows),"rank_history":m["rank_history"],
      "matched_response_checks":cases,"other_controls":8,"physical_law_inferred":False,"bytes_or_joules_measured":False}
if __name__=="__main__":
    if sys.version_info[:2]!=(3,12):raise RuntimeError("Python 3.12 required")
    s=json.dumps(run(),sort_keys=True,indent=2)+"\n"
    if "--verify" in sys.argv:check(s==(ROOT/"FUTURE_MEMORY_CERTIFICATE.json").read_text())
    print(s,end="")
