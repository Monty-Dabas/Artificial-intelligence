"""Same ORQ fixtures and declared actions; compare sparse conventional kernels too."""
from fractions import Fraction as F
from itertools import product
from hashlib import sha256
from pathlib import Path
from statistics import median
from time import perf_counter_ns
import json,sys
from applications.recognition_unified import engine as u
from applications.recognition_unified.fast import Session,Kernel,Vector
from .future_memory import compile_future
from .future_replay import feats,basis_row
ROOT=Path(__file__).parent
def check(b):
    if not b:raise RuntimeError("ORQ fast replay mismatch")
def run(bench=False):
    I=[basis_row(i) for i in range(6)]
    A={"swap":[I[i] for i in (0,2,1,5,4,3)],"shift_x":[I[0],tuple(a+b for a,b in zip(I[0],I[1])),I[2],tuple(a+2*b+c for a,b,c in zip(I[0],I[1],I[3])),tuple(a+b for a,b in zip(I[2],I[4])),I[5]]}
    E=[I[3]];args=(6,E,E,A,[(r,1) for r in I],{"swap":1,"shift_x":32})
    old=u.compile_contract(*args);fast=Session(*args);conv=compile_future(E,A,6)
    check(fast.status==old["status"]=="PASS" and fast.rank==conv["rank"]==5)
    full_actions={k:Kernel.compile(v,6) for k,v in A.items()};full_read=Kernel.compile(E,6)
    small_actions={k:Kernel.compile(v,5) for k,v in conv["update"].items()};small_read=Kernel.compile(conv["read"],5);small_encode=Kernel.compile(conv["basis"],6)
    src=(ROOT/"EXAMPLES.json").read_bytes();X=[feats(F(x),F(y)) for tr in json.loads(src)["circles"]["traces"].values() for x,y in tr]+I
    W=[w for d in range(5) for w in product(A,repeat=d)]
    Y=[(x,u.mv(old["acquisition"],x)) for x in X]
    def replay(kind,words):
        out=[]
        for x,y in Y:
            for w in words:
                if kind=="v1":
                    z=u.acquire(old,y)
                    for a in w:z=u.advance(old,z,a)
                    out.append(u.read(old,z))
                elif kind=="v11":
                    z=fast.acquire(y)
                    for a in w:z=fast.advance(z,a)
                    out.append(fast.read(z))
                elif kind=="full":
                    z=Vector.from_values(x)
                    for a in w:z=full_actions[a].apply(z)
                    out.append(full_read.apply(z).fractions())
                else:
                    z=small_encode.apply(Vector.from_values(x))
                    for a in w:z=small_actions[a].apply(z)
                    out.append(small_read.apply(z).fractions())
        return out
    kinds=("v1","v11","full","reduced")
    long=[("swap","shift_x")*50]
    target=replay("full",W);long_target=replay("full",long)
    for k in kinds:check(replay(k,W)==target and replay(k,long)==long_target)
    if bench:
        for label,words in (("short",W),("100_steps",long)):
            timing={k:[] for k in kinds}
            for _ in range(3):
                for k in kinds:
                    t=perf_counter_ns();replay(k,words);timing[k].append(perf_counter_ns()-t)
            print(json.dumps({"workload":label,"median_ns":{k:median(v) for k,v in timing.items()}},sort_keys=True),file=sys.stderr)
    return {"schema":"orq-ure-v11/1","fixture_sha256":sha256(src).hexdigest(),"short_outputs":len(target),"long_outputs":len(long_target),"long_steps":100,"memory_rank":fast.rank,"baseline_reduced_rank":conv["rank"],"physical_joules_measured":False}
if __name__=="__main__":
    raw=json.dumps(run("--benchmark" in sys.argv),sort_keys=True,indent=2)+"\n"
    if "--verify" in sys.argv:check(raw==(ROOT/"FAST_UNIFIED_CERTIFICATE.json").read_text())
    print(raw,end="")
