"""Raw monomial recognition, adaptive exact linear law discovery."""
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm
from .source import require,add

def words(alphabet,depth):
    require(type(depth) is int and 0<=depth<=4,"catalogue depth budget")
    require(sum(len(alphabet)**k for k in range(depth+1))<=512,"catalogue budget")
    return ["".join(w) for k in range(depth+1) for w in product(alphabet,repeat=k)]

def normalize(rel):
    scale=lcm(*(v.denominator for v in rel.values()))
    values=[int(v*scale) for v in rel.values()]
    g=gcd(*values)
    return [[w,str(int(v*scale)//g)] for w,v in rel.items() if v]

def dependencies(bank,columns):
    """Incremental exact sparse column elimination, no operator semantics."""
    pivots=[];laws=[];independent=[]
    for w in bank:
        v={k:F(a) for k,a in columns[w].items() if a}
        rel={w:F(1)}
        for pivot,basis,br in pivots:
            if pivot in v:
                c=v[pivot];v=add(v,basis,-c);rel=add(rel,br,-c)
        if not v:
            laws.append(normalize(rel));continue
        p=min(v);s=v[p]
        pivots.append((p,{k:a/s for k,a in v.items()},{k:a/s for k,a in rel.items()}))
        independent.append(w)
    return independent,laws

def discover(alphabet,query,depth,proof=None):
    bank=words(alphabet,depth)
    anchors=[];columns={w:{} for w in bank};trace=[];proof_calls=0
    def acquire(n):
        require(n not in anchors,"repeated anchor")
        for w in bank:
            y=query(w,n)
            columns[w].update({(n,k):v for k,v in y.items() if v})
        anchors.append(n)
    acquire(0)
    while True:
        independent,relations=dependencies(bank,columns)
        if proof is None:return {"status":"PROVISIONAL","words":len(bank),"raw_rank":len(independent),"global_laws":[],"anchors":anchors}
        certified=[];changed=False
        for rel in relations:
            witness,p=proof(rel,tuple(anchors));proof_calls+=1
            require(p["terms"]==rel,"misbound proof")
            if witness is None:
                require(p["status"]=="PROVED_ALL_SMOOTH" and p["normal"]==[],"invalid proof")
                certified.append(p)
            else:
                require(p["status"]=="NOT_ZERO" and p["normal"],"bad contrast proof")
                before=len(independent);acquire(witness)
                # Explicitly acquire a nonzero raw difference on the fresh probe.
                delta={}
                for w,c in rel:delta=add(delta,query(w,witness),F(c))
                require(delta,"raw contrast rejected")
                after=len(dependencies(bank,columns)[0])
                require(after>before,"rank failed to refine")
                trace.append({"degree":witness,"rank_before":before,"rank_after":after,"contrast":p,
                              "raw_residue":[[k,str(v)] for k,v in sorted(delta.items())]})
                changed=True;break
        if not changed:break
    return {"status":"EXACT_LINEAR_KERNEL_FOR_BANK","words":len(bank),"depth":depth,"rank":len(independent),
            "basis_words":independent,"law_count":len(certified),"global_laws":certified,"anchors":anchors,
            "raw_bank_queries":len(bank)*len(anchors),"extra_contrast_queries":sum(len(t["contrast"]["terms"]) for t in trace),
            "proof_calls":proof_calls,"trace":trace}
