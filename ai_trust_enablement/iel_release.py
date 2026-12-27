"""Exact, typed AI release using the pinned Covariant IEL application gate.

The trusted registry lives on the verifier side. A model proposes only a
registered claim id and a scalar. Existing natural language scores are
separate diagnostics and cannot release this structured value.
"""
from pathlib import Path
import argparse
import hashlib
import json
import os
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import sleep
from urllib.request import urlopen

MANIFEST = json.loads(Path(__file__).with_name("iel_sources.json").read_text())
REVISION = MANIFEST["revision"]


def home():
    return Path(os.environ.get("AI_TRUST_IEL_ROOT",
                Path.home()/".ai-trust-iel"/REVISION)).resolve()


def verify(root):
    for file, expected in MANIFEST["files"].items():
        path = root / file
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError("Pinned IEL source missing or changed. Run IEL setup.")


def setup(checkout=None):
    root = home()
    if root.exists():
        verify(root)
        return root
    root.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=root.parent) as temp:
        source = Path(temp)/"iel"
        for file in MANIFEST["files"]:
            target = source/file
            target.parent.mkdir(parents=True, exist_ok=True)
            if checkout:
                data = (Path(checkout)/file).read_bytes()
            else:
                url=f"https://raw.githubusercontent.com/Parveen117/IEL-Information-Entropy-Ledger/{REVISION}/{file}"
                for attempt in range(4):
                    try:
                        with urlopen(url, timeout=45) as response:
                            data=response.read(262145)
                        break
                    except OSError:
                        if attempt==3:
                            raise
                        sleep(2**attempt)
            target.write_bytes(data)
        verify(source)
        source.rename(root)
    return root


def unique(pairs):
    data=dict(pairs)
    if len(data)!=len(pairs):
        raise ValueError("duplicate field")
    return data


def check(request, registry, root=None):
    if type(request) is not dict or set(request) != {"claim_id","value"}:
        raise ValueError("expected only claim_id and value from candidate")
    if type(request["claim_id"]) is not str or type(request["value"]) not in (str,int):
        raise ValueError("expected registered claim id and exact numeric candidate")
    root = Path(root).resolve() if root else home()
    verify(root)
    registry = Path(registry).resolve(strict=True)
    # Pass immutable copies to the pinned child verifier. The caller cannot
    # supply a path or registry. Read once so the digest binds this precise input.
    with TemporaryDirectory() as d:
        d=Path(d)
        with registry.open("rb") as stream:
            raw=stream.read(262145)
        if len(raw)>262144:
            raise ValueError("registry exceeds size limit")
        (d/"registry.json").write_bytes(raw)
        (d/"request.json").write_text(json.dumps(request,ensure_ascii=False),encoding="utf8")
        env={k:v for k,v in os.environ.items() if k not in ("PYTHONPATH","PYTHONHOME")}
        result=subprocess.run([sys.executable,"-B","-m","covariant.application_gate","evaluate",
                               str(d/"registry.json"),str(d/"request.json")],
                              cwd=root,env=env,capture_output=True,text=True,timeout=30)
        if result.returncode:
            raise ValueError("IEL rejected the candidate or evidence contract")
        certificate=json.loads(result.stdout,object_pairs_hook=unique)
    p=certificate["record"]["tau"]["payload"]
    admitted=p["decision"]=="RELEASE_TYPED_VALUE"
    # Generate a strictly typed answer rather than forwarding arbitrary prose.
    return {"schema":"ai-iel-release/1","iel_revision":REVISION,"release":admitted,
            "action":p["decision"],
            "answer":{"claim_id":p["case"]["id"],"value":p["released_value"],
                      "unit":p["case"]["unit"]} if admitted else None,
            "certificate":certificate}


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    commands=cli.add_subparsers(dest="command",required=True)
    install=commands.add_parser("setup")
    install.add_argument("--iel-checkout")
    run=commands.add_parser("check")
    run.add_argument("registry")
    run.add_argument("request")
    args=cli.parse_args()
    if args.command=="setup":
        print(setup(args.iel_checkout))
    else:
        request=json.loads(Path(args.request).read_text(encoding="utf8"),object_pairs_hook=unique)
        print(json.dumps(check(request,args.registry),ensure_ascii=False,sort_keys=True))


if __name__ == "__main__":
    main()
