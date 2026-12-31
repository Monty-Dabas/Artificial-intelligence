"""Streaming exact row-span recognition for ORQ's declared polynomial trial."""
from fractions import Fraction as F
from .exact import dot, diff, evaluate_rows, columns, dense, poly
from ..invariant.exact import columns_kernel
from ..invariant.polynomial import monomials, require

class RowBank:
    """Echelon basis; no raw sample or chronological history is reconstructed."""
    def __init__(self, width):
        self.width = width
        self.rows = {}
        self.seen = 0
        self.eliminations = 0

    def reduce(self, row, count=False):
        require(len(row) == self.width, "wrong width")
        require(all(isinstance(x, (int,F)) and not isinstance(x,bool) for x in row), "exact rational rows required")
        r = list(map(F,row))
        for p,b in sorted(self.rows.items()):
            if r[p]:
                r = [x-r[p]*y for x,y in zip(r,b,strict=True)]
                if count:
                    self.eliminations += 1
        return r

    def add(self, row):
        r = self.reduce(row,True)
        self.seen += 1
        p = next((i for i,x in enumerate(r) if x),None)
        if p is None:
            return False
        self.rows[p] = [x/r[p] for x in r]
        return True

    def basis(self):
        return [b[:] for _,b in sorted(self.rows.items())]

class StreamingRelations:
    def __init__(self, n, degree):
        require(isinstance(n,int) and isinstance(degree,int) and 1<=n<=10 and 0<=degree<=12, "trial out of range")
        self.mons = monomials(n,degree)
        require(len(self.mons)<=100, "candidate budget")
        self.n = n
        self.anchors = {}
        self.E = RowBank(len(self.mons))
        self.D = RowBank(len(self.mons))

    def observe(self, trace, point):
        require(isinstance(trace,str) and bool(trace), "trace ID required")
        require(len(point)==self.n and all(isinstance(x,(int,F)) and not isinstance(x,bool) for x in point), "exact rational sample required")
        row = evaluate_rows(self.mons,[point])[0]
        if trace in self.anchors:
            self.D.add(diff(row,self.anchors[trace]))
        else:
            self.anchors[trace] = row
        self.E.add(row)

    def report(self):
        require(bool(self.anchors),"empty trace")
        w = len(self.mons)
        _,k = columns_kernel(columns(self.D.basis(),w))
        _,b = columns_kernel(columns(self.E.basis(),w))
        K = [dense(x,w) for x in k]
        B = [dense(x,w) for x in b]
        anchors = list(self.anchors.values())
        A = [diff(q,anchors[0]) for q in anchors[1:]]
        signatures = [[dot(r,p) for r in A] for p in K]
        inds,_ = columns_kernel([{j:c for j,c in enumerate(v) if c} for v in signatures])
        require(len(inds)==len(K)-len(B)-1,"quotient dimension mismatch")
        return {"sample_stationary_dimension":len(K),
                "sample_blind_dimension":len(B),
                "trace_separating_quotient_dimension":len(inds),
                "sample_stationary_basis":[poly(self.mons,p) for p in K],
                "sample_blind_basis":[poly(self.mons,p) for p in B],
                "trace_separating_representatives":[{"polynomial":poly(self.mons,K[i]),"anchor_signature":[str(dot(r,K[i])) for r in A]} for i in inds],
                "full_rows":self.E.seen+self.D.seen,
                "basis_rows":len(self.E.rows)+len(self.D.rows),
                "anchor_rows":len(anchors),
                "physical_law_certified":False,"release_authorized":False}
