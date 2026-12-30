"""Operator-only next evidence adapter for the existing typed AI release gate.

No model-supplied rows, catalog or paths; no new HTTP endpoint or release route.
The operator explicitly selects a verified IEL checkout and evidence catalog.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from . import iel_release

REVISION = "c8eeb86bef3bc694617f63fdf70eca21a29811f9"
PLANNER_SHA256 = "c12712945e368620c69e485a58ecc84c38327745109e914f1e3bc9b8bef23dbd"


def snapshot(path):
    with Path(path).open("rb") as stream:
        raw = stream.read(262145)
    if len(raw) > 262144:
        raise ValueError("operator evidence file exceeds limit")
    return raw


def recommend(request, registry, catalog, root):
    """Return planning advice only; the existing gate controls every release."""
    root = Path(root).resolve(strict=True)
    iel_release.verify(root)
    if hashlib.sha256(snapshot(root/"covariant/adaptive_evidence.py")).hexdigest() != PLANNER_SHA256:
        raise ValueError("pinned adaptive evidence planner differs")
    with TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        reg = tmp/"registry.json"
        reg.write_bytes(snapshot(registry))
        # Existing old pinned modules are verified against unchanged byte hashes.
        gate = iel_release.check(request, reg, root=root)
        result = {"schema":"ai-evidence-planning/1", "iel_revision":REVISION,
                  "source_action":gate["action"], "release_authorized":False,
                  "source_receipt_head":gate["certificate"]["head"], "plan":None}
        if gate["action"] != "REQUEST_EVIDENCE":
            return result
        cat = tmp/"catalog.json"
        cat.write_bytes(snapshot(catalog))
        env = {k:v for k,v in os.environ.items() if k not in ("PYTHONPATH","PYTHONHOME")}
        child = subprocess.run([sys.executable,"-B","-m","covariant.adaptive_evidence",
                                str(reg),str(cat),request["claim_id"]], cwd=root,
                               env=env,capture_output=True,text=True,timeout=30)
        if child.returncode:
            raise ValueError("IEL rejected the operator observation catalog")
        plan = json.loads(child.stdout,object_pairs_hook=iel_release.unique)
        payload = gate["certificate"]["record"]["tau"]["payload"]
        if (plan["registry_sha256"] != payload["registry_sha256"] or
            plan["case_id"] != request["claim_id"] or plan["release_authorized"] is not False):
            raise ValueError("planner does not match the original evidence receipt")
        result["plan"] = plan
        return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--iel-checkout", required=True)
    parser.add_argument("registry")
    parser.add_argument("catalog")
    parser.add_argument("request")
    args=parser.parse_args()
    request=json.loads(snapshot(args.request),object_pairs_hook=iel_release.unique)
    print(json.dumps(recommend(request,args.registry,args.catalog,args.iel_checkout),
                     sort_keys=True,ensure_ascii=False))


if __name__=="__main__":
    main()
