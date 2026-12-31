"""Controlled raw samples and a source-free public-data interpolation control."""
from fractions import Fraction as F
from ..observed.fixtures import bod_values

def spec(mode,traces,n,provenance,**k):
    return dict(schema="recognition-source-free-relations/1",mode=mode,dimension=n,traces=traces,provenance=provenance,**k)
def circle(r):
    return [[str(F(r)*x),str(F(r)*y)] for x,y in ((F(1),F(0)),(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1)),(F(3,5),F(4,5)),(F(-3,5),F(4,5)))]
def examples():
    # Independent observed trajectories on two circles, no field declared.
    c=spec("exact_points",{"circle_1":circle(1),"circle_2":circle(2)},2,"Controlled exact points on two circles; trajectory labels supplied.",degree=2)
    lift=spec("exact_points",{"a":[[0,0]],"b":[[1,0]]},2,"Synthetic exact sample grouping with heldout ambiguity.",degree=1,heldout={"a":[[1,1]],"b":[[2,1]]})
    noise=spec("interval_boxes",{"a":[[["-1/10","1/10"],["-1/10","1/10"]],[["9/10","11/10"],["-1/10","1/10"]],[["-1/10","1/10"],["9/10","11/10"]]]},2,
               "Synthetic state intervals for one trace, hard bounds by construction.",monomials=[[1,0],[0,1]],candidate=[[[1,0],"1"]])
    vals=bod_values()
    bod=spec("exact_points",{"incubation_observations":[list(p) for p in vals[:4]]},2,
       "NIST StRD BoxBOD observed pairs (incubation day, mg/L); numerical values treated as exact records ONLY for interpolation audit; not hard physical measurements or necessarily one trajectory. https://www.itl.nist.gov/div898/strd/nls/data/LINKS/DATA/BoxBOD.dat",
       degree=3,heldout={"incubation_observations":[list(p) for p in vals[4:]]})
    boxes=spec("interval_boxes",{"circle_1":[[[u,u] for u in z] for z in circle(1)]},2,
               "Synthetic degenerate intervals on a circle; sample signature only.",
               monomials=[[2,0],[0,2]],candidate=[[[2,0],"1"],[[0,2],"1"]])
    return {"circles":c,"lift":lift,"noise":noise,"boxbod":bod,"exact_boxes":boxes}
