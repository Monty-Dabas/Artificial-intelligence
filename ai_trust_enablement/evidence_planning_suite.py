"""Operator-only adapter end-to-end checks with the actual pinned IEL source."""
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from .evidence_planning import recommend, REVISION, URE_IEL_REVISION, URE_RKF_REVISION
from .iel_release import check


class PlanningTests(unittest.TestCase):
    def setUp(self):
        self.root=Path(os.environ["AI_TRUST_ADAPTIVE_IEL_ROOT"])
        self.tmp=TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path=Path(self.tmp.name)
        self.registry=self.root/"covariant/examples/applications/registry.json"
        self.rkf=os.environ.get("AI_TRUST_RKF_ROOT")

    def recommend(self, request, registry, catalog, root):
        return recommend(request, registry, catalog, root, rkf_checkout=self.rkf)

    def catalog(self, key, rows):
        path=self.path/"catalog.json"
        path.write_text(json.dumps({"schema":"iel-adaptive-evidence/1","case_id":key,
                         "probes":[{"id":"p-"+str(i),"row":r} for i,r in enumerate(rows)]}))
        return path

    def test_grid_and_release(self):
        req={"claim_id":"grid-site","value":50}
        cat=self.catalog("grid-site",[[1,1],[1,0],[0,1]])
        result=self.recommend(req,self.registry,cat,self.root)
        self.assertEqual(result["iel_revision"],URE_IEL_REVISION if self.rkf else REVISION)
        if self.rkf:
            self.assertEqual(result["plan"]["engine"],"PDRC")
            self.assertEqual(result["plan"]["engine_revision"],URE_RKF_REVISION)
        self.assertEqual(result["source_action"],"REQUEST_EVIDENCE")
        self.assertFalse(result["release_authorized"])
        self.assertEqual(result["plan"]["selected"],["p-1"])
        self.assertEqual(result["plan"]["minimum_count"],1)
        self.assertFalse(check(req,self.registry,root=self.root)["release"])
        # Acquire only the existing synthetic reading carried by grid-completed.
        data=json.loads(self.registry.read_text())
        completed=next(c for c in data["cases"] if c["id"]=="grid-completed")
        case=next(c for c in data["cases"] if c["id"]=="grid-site")
        case["rows"],case["readings"]=completed["rows"],completed["readings"]
        updated=self.path/"registry.json"
        updated.write_text(json.dumps(data))
        self.assertTrue(check(req,updated,root=self.root)["release"])
        self.assertFalse(check(dict(req,value=49),updated,root=self.root)["release"])

    def test_ai_and_catalog_blind(self):
        req={"claim_id":"ai-missing","value":2}
        result=self.recommend(req,self.registry,self.catalog("ai-missing",[[1,0],[0,1]]),self.root)
        self.assertEqual(result["plan"]["selected"],["p-1"])
        blind=self.recommend(req,self.registry,self.catalog("ai-missing",[[1,0]]),self.root)
        self.assertEqual(blind["plan"]["status"],"CATALOG_INSUFFICIENT")
        self.assertFalse(blind["release_authorized"])

    def test_authority_boundary(self):
        cat=self.catalog("ai-missing",[[0,1]])
        for extra in ({"rows":[[0,1]]},{"catalog":"evil"},{"registry":"evil"}):
            with self.assertRaises(ValueError):
                self.recommend({"claim_id":"ai-missing","value":2}|extra,self.registry,cat,self.root)
        with self.assertRaises(ValueError):
            self.recommend({"claim_id":"grid-site","value":50},self.registry,cat,self.root)
        result=self.recommend({"claim_id":"ai-library","value":2},self.registry,cat,self.root)
        self.assertEqual(result["source_action"],"RELEASE_TYPED_VALUE")
        self.assertFalse(result["release_authorized"])
        self.assertIsNone(result["plan"])
        result=self.recommend({"claim_id":"conflicting-meter","value":120},self.registry,cat,self.root)
        self.assertEqual(result["source_action"],"RECHECK_SOURCE")
        self.assertIsNone(result["plan"])


    def test_current_engine_refuses_missing_checkout(self):
        if not self.rkf:
            self.skipTest("current engine not selected")
        with self.assertRaises(ValueError):
            recommend({"claim_id":"grid-site","value":50},self.registry,
                      self.catalog("grid-site",[[1,0]]),self.root,rkf_checkout=self.path)
