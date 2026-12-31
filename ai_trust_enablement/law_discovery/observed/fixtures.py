"""Controlled observations and a public, explicitly exploratory NIST pilot."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import csv
from . import interval as I
from ..invariant.polynomial import require

def term(p,c):return [[list(p),str(c)]]
def model(tag,basis,box):return {"id":tag,"basis":basis,"box":box}
def pair(a,b):return [str(a),str(b)]
def spec(n,domain,models,traces,notes,units,kind="declared_hard_bounds",source="Controlled analytic synthetic test"):
    return {"schema":"recognition-observation-lab/1","dimension":n,"domain":domain,"contract":{"kind":kind,"provenance":source,"notes":notes,"units":units},"models":models,"traces":traces,"law_degree":2}
def trace(tag,part,samples):return {"id":tag,"partition":part,"samples":samples}
def sample(t,bands):return {"t":str(t),"state":[pair(*b) for b in bands]}
def trig(t,k):
    # Taylor polynomial through degree 18; Lagrange remainder bounded
    # by |t|^19/19! since all sine/cosine derivatives have magnitude <=1.
    s=sum((F((-1)**(j//2))*t**j/factorial(j) for j in range(k,19,2)),F(0))
    err=abs(t)**19/factorial(19);a,b=s-err,s+err
    p=10**6
    return F((a*p).__floor__(),p),F((b*p).__ceil__(),p)
def rotation():
    rot=[term((0,1),1),term((1,0),-1)]
    rad=[[[[3,0],"1"],[[1,2],"1"],[[1,0],"-1"]],[[[2,1],"1"],[[0,3],"1"],[[0,1],"-1"]]]
    damping=[[],term((0,1),-1)]
    wrong=[term((1,0),1),term((0,1),1)]
    models=[model("rotation",[rot],[["1/2","3/2"]]),
            model("off_orbit",[rot,rad],[["1/2","3/2"],["-1/10","1/10"]]),
            model("damped",[rot,damping],[["1/2","3/2"],["-1/10","1/10"]]),
            model("radial_wrong",[wrong],[["1/2","3/2"]])]
    # exact solution (cos t,-sin t) to F=(y,-x)
    s=[sample(F(i,10),[trig(F(i,10),0),I.neg(trig(F(i,10),1))]) for i in range(8)]
    z=spec(2,[[-3,3],[-3,3]],models,[trace("rot_train","train",s[:5]),trace("rot_hold","heldout",s[4:])],
           "Analytic reference trajectory enclosed via rational Taylor remainder; source hidden from model selection; domain and coefficient bounds synthetic.",["time","x","y"])
    z["design"]={"model_id":"off_orbit","target":[0,1],"probes":[
        {"id":"on_orbit","state":[1,0],"component":0,"noise_radius":"1/100"},
        {"id":"off_orbit_far","state":[2,0],"component":0,"noise_radius":"1/100"},
        {"id":"clock_only","state":[0,1],"component":0,"noise_radius":"1/100"}]}
    return z
def constant_motion():
    b=[term((0,),1)]
    s=[sample(i,[(F(2*i),F(2*i))]) for i in range(3)]
    return spec(1,[[-10,10]],[model("constant",[b],[[-5,5]])],[trace("train","train",s[:2]),trace("hold","heldout",s[1:])],
        "Exact synthetic snapshots; no derivative reports.",["time","position"])
def bod_values():
    with (Path(__file__).parent/"BOXBOD.csv").open(newline="") as f:
        return [(int(r["incubation_day"]),int(r["bod_mg_per_l"])) for r in csv.DictReader(f)]
def boxbod(error):
    vals=bod_values()
    s=[sample(t,[(F(y)-error,F(y)+error)]) for t,y in vals]
    one=[term((0,),1)];x=[term((1,),1)];x2=[term((2,),1)]
    return spec(1,[[-100,400]],[model("constant",[one],[[0,250]]),
        model("affine",[one,x],[[0,250],[-1,1]]),
        model("quadratic",[one,x,x2],[[0,250],[-1,1],["-1/100","1/100"]])],
        [trace("days_1_2_3_5","train",s[:4]),trace("days_5_7_10","heldout",s[3:])],
        "Published six observed BOD values. Hard half-width "+str(error)+" mg/L is a hypothetical sensitivity scenario, NOT a NIST error bound. A single scalar autonomous trajectory is an exploratory model, not established by the incubation experiment. Day 5 is shared anchor; held-out are days 7,10. Parameter and state boxes are modeling choices, not calibrated limits.",
        ["day","mg/L BOD"],"exploratory","NIST/ITL StRD BoxBOD.dat https://www.itl.nist.gov/div898/strd/nls/data/LINKS/DATA/BoxBOD.dat (observations only)")
