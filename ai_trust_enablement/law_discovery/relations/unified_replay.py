"""Matched AI ORQ integration: pinned URE code, exact declared feature actions."""
import json,sys,time,tracemalloc
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
from itertools import product
from applications.recognition_unified import engine as u
from .future_memory import compile_future, encode, apply
from .future_replay import feats, basis_row, rank
ROOT=Path(__file__).parent
def check(x):
    if not x: raise RuntimeError("AI URE comparison failed")
def measure(fn):
    # Separate timing and Python allocator tracing runs; never joules.
    start=time.perf_counter_ns()
    for _ in range(15): fn()
    ns=time.perf_counter_ns()-start
    tracemalloc.start();fn();peak=tracemalloc.get_traced_memory()[1];tracemalloc.stop()
    return {"15_replays_ns":ns,"one_replay_peak_python_bytes":peak}
def run(bench=False):
    I=[basis_row(i) for i in range(6)]
    swap=[I[i] for i in (0,2,1,5,4,3)]
    shift=[I[0],tuple(a+b for a,b in zip(I[0],I[1])),I[2],
           tuple(a+2*b+c for a,b,c in zip(I[0],I[1],I[3])),
           tuple(a+b for a,b in zip(I[2],I[4])),I[5]]
    A={"swap":swap,"shift_x":shift}; E=[I[3]]
    C=[(r,1) for r in I]
    # Conservative declared squared norm ceiling, not physical safety or training assumption.
    limits={"swap":1,"shift_x":32}
    t=time.perf_counter_ns();m=u.compile_contract(6,E,E,A,C,limits);compile_ns=time.perf_counter_ns()-t
    conventional=compile_future(E,A,6)
    check(m["status"]=="PASS" and m["memory_rank"]==conventional["rank"]==5 and m["cost"]==4)
    raw=(ROOT/"EXAMPLES.json").read_bytes();data=json.loads(raw)
    pts=[feats(F(x),F(y)) for trace in data["circles"]["traces"].values() for x,y in trace]+I
    words=[w for d in range(5) for w in product(A,repeat=d)]
    def full():
        out=[]
        for x in pts:
            for w in words:
                y=x
                for a in w:y=encode(A[a],y)
                out.append(encode(E,y))
        return out
    def unified():
        out=[]
        for x in pts:
            for w in words:
                z=u.acquire(m,u.mv(m["acquisition"],x))
                for a in w:z=u.advance(m,z,a)
                out.append(u.read(m,z))
        return out
    def reduced_baseline():
        out=[]
        for x in pts:
            for w in words:
                z=encode(conventional["basis"],x)
                for a in w:z=apply(conventional,z,a)
                out.append(encode(conventional["read"],z))
        return out
    reference=full();check(reference==unified()==reduced_baseline())
    # Full PSD gate catches unobserved unstable xy direction even when present reads cannot.
    bad=I[:];bad[4]=tuple(9*v for v in I[4])
    fail=u.compile_contract(6,E,E,{"bad":bad},[],{"bad":1})
    check(fail["status"]=="FAIL" and fail["guards"]["bad"]["status"]=="FAIL")
    certificate={"schema":"ai-ure/1","fixture_sha256":sha256(raw).hexdigest(),
        "ure_engine_sha256":sha256(Path(u.__file__).read_bytes()).hexdigest(),
        "matched_outputs":len(reference),"full_coordinates":6,"retained_coordinates":5,
        "conventional_reduced_coordinates":conventional["rank"],"additional_channels":4,
        "hidden_instability_control":True,"physical_joules_measured":False}
    if bench: print(json.dumps({"compile_ns":compile_ns,"full":measure(full),"conventional_reduced":measure(reduced_baseline),"unified":measure(unified)},indent=2),file=sys.stderr)
    return certificate
if __name__=="__main__":
    raw=json.dumps(run("--benchmark" in sys.argv),sort_keys=True,indent=2)+"\n"
    if "--verify" in sys.argv:check(raw==(ROOT/"UNIFIED_CERTIFICATE.json").read_text())
    print(raw,end="")
