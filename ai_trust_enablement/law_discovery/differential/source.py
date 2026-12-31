"""Exact declared polynomial differential operators, raw and symbolic interpreters."""
from fractions import Fraction as F
from hashlib import sha256
from functools import lru_cache
from math import comb, factorial
from pathlib import Path
import json
ROOT=Path(__file__).parent

def require(ok,msg):
    if not ok:raise ValueError(msg)

def add(a,b,k=1):
    out=dict(a)
    for key,v in b.items():
        out[key]=out.get(key,0)+k*v
        if not out[key]:del out[key]
    return out

def fall(n,j):
    return factorial(n)//factorial(n-j) if n>=j else 0

def compose(A,B):
    """A after B; exact normal order via Leibniz."""
    out={}
    for (i,j),v in A.items():
        for (k,l),w in B.items():
            for r in range(min(j,k)+1):
                key=(i+k-r,j+l-r)
                require(max(key)<=256,"symbolic degree/order budget")
                out[key]=out.get(key,0)+v*w*comb(j,r)*fall(k,r)
    return {k:v for k,v in out.items() if v}

def wire(p):
    return [[*k,str(v)] for k,v in sorted(p.items())]

def load_source(path=ROOT/"SOURCE.json"):
    raw=Path(path).read_bytes()
    require(len(raw)<=65536,"source size")
    def unique(items):
        d={}
        for k,v in items:
            require(k not in d,"duplicate field");d[k]=v
        return d
    d=json.loads(raw,object_pairs_hook=unique)
    require(set(d)=={"schema","carrier","ports"} and d["schema"]=="polynomial-differential-ports/1" and d["carrier"]=="Q[x]","source profile")
    require(type(d["ports"]) is dict and 0<len(d["ports"])<=6,"port count")
    ports={}
    for k,items in d["ports"].items():
        require(type(k) is str and len(k)==1 and k.isascii() and k.isalpha(),"port name")
        p={}
        require(type(items) is list and 0<len(items)<=32,"port terms")
        for i,j,v in items:
            require(type(i) is int and type(j) is int and type(v) is int and 0<=i<=16 and 0<=j<=16 and 0<abs(v)<=10**6 and (i,j) not in p,"invalid term")
            p[i,j]=v
        ports[k]=p
    return Source(ports,sha256(raw).hexdigest())

class Source:
    def __init__(self,ports,identity):
        self.ports=ports;self.alphabet=tuple(sorted(ports));self.identity=identity

    def validate(self,w):
        require(type(w) is str and len(w)<=16 and all(a in self.ports for a in w),"invalid/over-budget word")

    def query(self,w,n):
        """Independent raw monomial action: no normal-order composition."""
        self.validate(w)
        require(type(n) is int and 0<=n<=256,"anchor budget")
        p={n:1}
        for a in w:
            q={}
            for (i,j),v in self.ports[a].items():
                for degree,c in p.items():
                    if degree>=j:
                        k=degree-j+i
                        q[k]=q.get(k,0)+v*c*fall(degree,j)
            p={k:v for k,v in q.items() if v}
        return p

    @lru_cache(maxsize=4096)
    def normal(self,w):
        self.validate(w)
        p={(0,0):1}
        for a in w:p=compose(self.ports[a],p)
        return p

    def linear(self,terms):
        p={}
        for w,c in terms:
            self.validate(w);p=add(p,self.normal(w),F(c))
        return p

    def proof(self,terms,seen):
        p=self.linear(terms)
        if not p:return None,{"terms":terms,"normal":[],"status":"PROVED_ALL_SMOOTH","source_sha256":self.identity}
        J=max(j for i,j in p)
        def act(n):
            out={}
            for (i,j),v in p.items():
                if n>=j:
                    k=n-j+i;out[k]=out.get(k,0)+v*fall(n,j)
            return {k:v for k,v in out.items() if v}
        require(all(not act(n) for n in seen),"source mismatch")
        n=next(n for n in range(J+1) if act(n))
        require(n not in seen,"contrast not fresh")
        return n,{"terms":terms,"normal":wire(p),"status":"NOT_ZERO","source_sha256":self.identity,"witness_degree":n}
