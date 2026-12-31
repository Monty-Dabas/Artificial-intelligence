"""Exact bounded uncertainty audit using user-supplied rational interval reports."""
import argparse,json
from .polytope import Feasible
from .discover import probe_row,robust_kernel,storage_status

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source",required=True,help="JSON: box=[[lo,hi],...], observations=[{point:[x,y],lo:q,hi:q},...]")
    p.add_argument("--degree",type=int,default=4)
    a=p.parse_args()
    with open(a.source) as f:spec=json.load(f)
    region=Feasible(spec["box"],[(probe_row(v["point"]),v["lo"],v["hi"]) for v in spec["observations"]])
    out={"status":region.status,"vertices":[[str(x) for x in v] for v in region.vertices],"release_authorized":False}
    if region.vertices:out.update(affine_dimension=region.affine_dimension(),
             common_laws=robust_kernel(region,a.degree),parametric_storage=storage_status(region))
    print(json.dumps(out,sort_keys=True,indent=2))

if __name__=="__main__":main()
