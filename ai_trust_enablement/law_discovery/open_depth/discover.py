"""Adaptive raw discovery with separately verified exact contrast and proof service."""
from itertools import product
from .source import require

def words(alphabet,depth):
    require(type(depth) is int and 0<=depth<=6,"catalogue depth budget")
    require(sum(len(alphabet)**d for d in range(depth+1))<=4096,"catalogue budget")
    return ["".join(w) for d in range(depth+1) for w in product(alphabet,repeat=d)]

def discover(alphabet,query,depth,contrast=None):
    """No source coefficients or law templates enter the learner.

    The proof service can confirm a group equality or give a new separating
    anchor. Without it, all agreements remain PROVISIONAL.
    """
    bank=words(alphabet,depth)
    anchors=[0]
    data={w:[query(w,0)] for w in bank}
    traces=[]
    proof_calls=0
    proved={}
    def groups():
        g={}
        for w in bank:g.setdefault(tuple(data[w]),[]).append(w)
        return list(g.values())
    initial_groups=len(groups())
    if contrast is None:
        return {"status":"PROVISIONAL","words":len(bank),"anchors":anchors,
                "candidate_groups":initial_groups,"global_laws":[],"query_count":len(bank)}
    while True:
        changed=False
        # Largest observational collision group first, then shortest words.
        for g in sorted(groups(),key=lambda x:-len(x)):
            u=g[0]
            for v in g[1:]:
                if (u,v) in proved: continue
                witness,proof=contrast(u,v,tuple(anchors));proof_calls+=1
                require(proof["u"]==u and proof["v"]==v,"misbound proof")
                if witness is None:
                    require(proof["status"]=="PROVED_ALL_INTEGER_STATES" and proof["difference"]==[0]
                            and proof["left"]==proof["right"],"invalid equality report")
                    proved[u,v]=proof
                    continue
                require(witness not in anchors and proof["status"]=="NOT_GLOBAL","invalid contrast")
                before=len(groups())
                for w in bank:data[w].append(query(w,witness))
                require(data[u][-1]!=data[v][-1],"unverified separating observation")
                anchors.append(witness)
                after=len(groups())
                require(after>before,"partition did not refine")
                traces.append({"u":u,"v":v,"anchor":witness,"reports":[data[u][-1],data[v][-1]],
                               "groups_before":before,"groups_after":after,"contrast_proof":proof})
                changed=True
                break
            if changed:break
        if not changed:break
    final=groups()
    laws=[proved[g[0],v] for g in final for v in g[1:]]
    return {"status":"EXACT_FOR_ENUMERATED_WORDS","words":len(bank),"depth":depth,"anchors":anchors,
            "initial_groups":initial_groups,"final_groups":len(final),"law_count":len(laws),
            "query_count":len(bank)*len(anchors),"proof_service_calls":proof_calls,
            "refinement_trace":traces,"global_laws":laws,
            "representatives":[g[0] for g in final],
            "scope":"every proved identity holds in arbitrary integer state/context; catalogue finite, not exhaustive over all words"}
