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
URE_IEL_REVISION = "7fea6042d904d4dd34b25fae0672cb633c47b740"
URE_RKF_REVISION = "836b3e3b48605492ac3c52ea80b1e18ba8af4a9b"
URE_PLANNER_SHA256 = "5ab2a9b0694a043abd58a251820d1ea9e4d943cca816bda41ec9e291bc36d610"
URE_MANIFEST_SHA256 = "fb63e4c846a7a0ea2c119e3bde1e92c04be3981c9e2a16ebcb6145de914ca1ef"


def snapshot(path):
    with Path(path).open("rb") as stream:
        raw = stream.read(262145)
    if len(raw) > 262144:
        raise ValueError("operator evidence file exceeds limit")
    return raw


def recommend(request, registry, catalog, root, *, rkf_checkout=None):
    """Return planning advice only; the existing gate controls every release."""
    root = Path(root).resolve(strict=True)
    iel_release.verify(root)
    engine = rkf_checkout is not None
    planner_hash = URE_PLANNER_SHA256 if engine else PLANNER_SHA256
    if hashlib.sha256(snapshot(root/"covariant/adaptive_evidence.py")).hexdigest() != planner_hash:
        raise ValueError("pinned adaptive evidence planner differs")
    if engine:
        if hashlib.sha256(snapshot(root/"covariant/ure_engine_sources.json")).hexdigest() != URE_MANIFEST_SHA256:
            raise ValueError("pinned RKF source manifest differs")
        rkf_checkout = str(Path(rkf_checkout).resolve(strict=True))
    with TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        reg = tmp/"registry.json"
        reg.write_bytes(snapshot(registry))
        # Existing old pinned modules are verified against unchanged byte hashes.
        gate = iel_release.check(request, reg, root=root)
        result = {"schema":"ai-evidence-planning/1", "iel_revision":URE_IEL_REVISION if engine else REVISION,
                  "source_action":gate["action"], "release_authorized":False,
                  "source_receipt_head":gate["certificate"]["head"], "plan":None}
        if gate["action"] != "REQUEST_EVIDENCE":
            return result
        cat = tmp/"catalog.json"
        cat.write_bytes(snapshot(catalog))
        env = {k:v for k,v in os.environ.items() if k not in ("PYTHONPATH","PYTHONHOME")}
        command = [sys.executable,"-B","-m","covariant.adaptive_evidence"]
        if engine:
            command += ["--rkf-checkout", rkf_checkout]
        child = subprocess.run(command + [str(reg),str(cat),request["claim_id"]], cwd=root,
                               env=env,capture_output=True,text=True,timeout=30)
        if child.returncode:
            raise ValueError("IEL rejected the operator observation catalog")
        plan = json.loads(child.stdout,object_pairs_hook=iel_release.unique)
        payload = gate["certificate"]["record"]["tau"]["payload"]
        if (plan["registry_sha256"] != payload["registry_sha256"] or
            plan["case_id"] != request["claim_id"] or plan["release_authorized"] is not False):
            raise ValueError("planner does not match the original evidence receipt")
        if engine and (plan.get("engine") != "PDRC" or plan.get("engine_revision") != URE_RKF_REVISION):
            raise ValueError("plan is not from the pinned recognition engine")
        result["plan"] = plan
        return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--iel-checkout", required=True)
    parser.add_argument("--rkf-checkout", help="operator-selected current recognition engine checkout")
    parser.add_argument("registry")
    parser.add_argument("catalog")
    parser.add_argument("request")
    args=parser.parse_args()
    request=json.loads(snapshot(args.request),object_pairs_hook=iel_release.unique)
    print(json.dumps(recommend(request,args.registry,args.catalog,args.iel_checkout,rkf_checkout=args.rkf_checkout),
                     sort_keys=True,ensure_ascii=False))


if __name__=="__main__":
    main()
