from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
from unittest.mock import patch
from urllib.request import Request, urlopen
from urllib.error import HTTPError
import json
import os
import unittest

from . import iel_release
from .server import AITrustHandler, ThreadingHTTPServer


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.root=iel_release.home()
        self.registry=self.root/"covariant/examples/applications/registry.json"

    def test_all_examples(self):
        for key,v,action in [
            ("ai-library",2,"RELEASE_TYPED_VALUE"),
            ("ai-library",5,"REJECT_VALUE"),
            ("ai-missing",2,"REQUEST_EVIDENCE"),
            ("grid-balance",120,"RELEASE_TYPED_VALUE"),
            ("grid-site",50,"REQUEST_EVIDENCE"),
            ("grid-completed",50,"RELEASE_TYPED_VALUE"),
            ("payment-total",1000,"RELEASE_TYPED_VALUE"),
            ("conflicting-meter",120,"RECHECK_SOURCE")]:
            got=iel_release.check({"claim_id":key,"value":v},self.registry)
            self.assertEqual(got["action"],action)
            self.assertEqual(got["release"],action=="RELEASE_TYPED_VALUE")
            self.assertEqual(got["answer"] is not None,got["release"])

    def test_request_cannot_supply_evidence(self):
        with self.assertRaises(ValueError):
            iel_release.check({"claim_id":"ai-library","value":5,"context":"5 books"},self.registry)
        with self.assertRaises(ValueError):
            iel_release.check({"claim_id":"fake","value":2},self.registry)

    def test_http_boundary(self):
        with ThreadingHTTPServer(("127.0.0.1",0), AITrustHandler) as server:
            t=Thread(target=server.serve_forever,daemon=True)
            t.start()
            try:
                url=f"http://127.0.0.1:{server.server_port}/v1/evidence-release"
                def post(obj,token=None):
                    headers={"Content-Type":"application/json"}
                    if token: headers["Authorization"]="Bearer "+token
                    req=Request(url,json.dumps(obj).encode(),headers)
                    with urlopen(req,timeout=10) as f:return json.load(f)
                ask={"claim_id":"grid-site","value":50}
                with patch.dict(os.environ,{"AI_TRUST_API_TOKEN":"","AI_TRUST_IEL_REGISTRY":str(self.registry)}):
                    with self.assertRaises(HTTPError) as err:post(ask)
                    self.assertEqual(err.exception.code,503)
                with patch.dict(os.environ,{"AI_TRUST_API_TOKEN":"local-test","AI_TRUST_IEL_REGISTRY":str(self.registry)}):
                    with self.assertRaises(HTTPError) as err:post(ask)
                    self.assertEqual(err.exception.code,401)
                    self.assertEqual(post(ask,"local-test")["action"],"REQUEST_EVIDENCE")
                    self.assertEqual(post({"claim_id":"grid-completed","value":50},"local-test")["answer"],
                                     {"claim_id":"grid-completed","value":50,"unit":"MW"})
                    with self.assertRaises(HTTPError) as err:post(ask|{"rows":[[1]]},"local-test")
                    self.assertEqual(err.exception.code,400)
            finally:
                server.shutdown(); t.join()


if __name__=="__main__":
    unittest.main()
