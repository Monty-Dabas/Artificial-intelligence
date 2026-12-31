"""Trusted exact integer polynomial source and independent symbolic interpreter.

The learner is provided only the raw query and an optional proof/contrast service.
The finite catalogue budget is NOT a bound on the source state or Hankel rank.
"""
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
import json

ROOT=Path(__file__).parent
MAX_DEGREE=4096
MAX_BITS=65536

def require(ok, message):
    if not ok:
        raise ValueError(message)

def trim(p):
    p=list(p)
    while len(p)>1 and p[-1]==0:
        p.pop()
    return tuple(p or [0])

def add(a,b):
    p=[0]*max(len(a),len(b))
    for i,v in enumerate(a): p[i]+=v
    for i,v in enumerate(b): p[i]+=v
    return trim(p)

def mul(a,b):
    require(len(a)+len(b)-2<=MAX_DEGREE,"symbolic degree budget")
    p=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b): p[i+j]+=u*v
    require(all(abs(v).bit_length()<=MAX_BITS for v in p),"symbolic coefficient budget")
    return trim(p)

def compose(outer,inner):
    result=(0,)
    for c in reversed(outer):
        result=add(mul(result,inner),(c,))
    require(all(abs(v).bit_length()<=MAX_BITS for v in result),"symbolic coefficient budget")
    return result

def val(p,x):
    require(type(x) is int,"integer carrier required")
    y=0
    for c in reversed(p):
        y=y*x+c
        require(abs(y).bit_length()<=MAX_BITS,"raw arithmetic budget")
    return y

def load_source(path=ROOT/"SOURCE.json"):
    def unique(pairs):
        obj={}
        for k,v in pairs:
            require(k not in obj,"duplicate source field")
            obj[k]=v
        return obj
    raw=Path(path).read_bytes()
    require(len(raw)<=65536,"source size budget")
    d=json.loads(raw,object_pairs_hook=unique)
    require(set(d)=={"schema","carrier","initial","ports"} and
            d["schema"]=="integer-polynomial-ports/1" and
            d["carrier"]=="all integers; exact evaluation" and type(d["initial"]) is int,
            "invalid source contract")
    ports=d["ports"]
    require(type(ports) is dict and 0<len(ports)<=8,"port count budget")
    for k,p in ports.items():
        require(type(k) is str and len(k)==1 and k.isascii() and k.isalpha(),"bad opaque port")
        require(type(p) is list and 0<len(p)<=17 and all(type(x) is int and abs(x).bit_length()<=64 for x in p)
                and tuple(p)==trim(p),"noncanonical polynomial")
    return Source(ports,d["initial"],sha256(raw).hexdigest())

class Source:
    def __init__(self,ports,initial,identity):
        self.ports={k:tuple(p) for k,p in ports.items()}
        self.alphabet=tuple(sorted(ports))
        self.initial=initial
        self.identity=identity

    def validate(self,w):
        require(type(w) is str and len(w)<=128 and all(k in self.ports for k in w),"invalid or over-budget word")

    def query(self,w,x):
        self.validate(w)
        require(type(x) is int and abs(x).bit_length()<=MAX_BITS,"invalid anchor")
        for k in w:
            x=val(self.ports[k],x)
        return x

    @lru_cache(maxsize=4096)
    def polynomial(self,w):
        self.validate(w)
        result=(0,1)
        for k in w:
            result=compose(self.ports[k],result)
        return result

    def proof(self,u,v):
        p,q=self.polynomial(u),self.polynomial(v)
        diff=add(p,tuple(-z for z in q))
        return {"u":u,"v":v,"left":list(p),"right":list(q),"difference":list(diff),
                "status":"PROVED_ALL_INTEGER_STATES" if diff==(0,) else "NOT_GLOBAL",
                "source_sha256":self.identity}

    def contrast(self,u,v,seen):
        proof=self.proof(u,v)
        diff=proof["difference"]
        if proof["status"]=="PROVED_ALL_INTEGER_STATES":
            return None,proof
        # Fail closed on a source inconsistent with prior exact equalities.
        require(all(val(diff,x)==0 for x in seen),"source/chart mismatch")
        # A nonzero degree-d polynomial has <=d distinct roots.
        # Pick the first separating integer (not a law template).
        witness=next(x for x in range(len(diff)) if val(diff,x)!=0)
        require(witness not in seen,"inconsistent recognition history")
        return witness,proof
