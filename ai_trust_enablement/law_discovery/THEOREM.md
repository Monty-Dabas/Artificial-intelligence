# Recognition-discovered law closure (RDLC)

30 December 2026 · additive application of Recursive Observation Model Learning
(ROML). The learner sees only an alphabet of opaque edit/operation labels and a
resettable exact report function. No operator matrix, proposed identity, state
label, law template or hidden source transition is supplied. The application
harness (not the learner) implements the source. The declared rank ceiling is
proved from its existing finite carrier. This is a model-specific exact
discovery theorem, not an assumption-free induction principle.

## RDLC-1 — contextual law completeness

Let Σ be the port alphabet, f:Σ*→Q be the raw report, and H(p,q)=f(pq).
Assume the independently justified bound rank H ≤ R. Use the pinned ROML
Schur-refinement learner, which returns a minimal reachable and observable
realization f(w)=α M_w β, with r=rank H, after the rank-saturation or finite
conformance criterion. Concatenation is chronological, M_uv=M_u M_v.
In particular, the selected Marked Hankel minor (P,Q) is invertible of
order r. The row vectors α M_p (p∈P) and columns M_q β (q∈Q) are bases
of Q^r and its dual. These statements follow from invertibility of their
product and minimality. The r=0 case is the zero report.

For any finite words u,v the following are equivalent:

1. M_u=M_v.
2. f(puq)=f(pvq) for all p,q∈Σ*.
3. f(puq)=f(pvq) for the r² pairs in P×Q.

Proof: (1) implies (2) by matrix multiplication, and (2) implies (3).
For (3), let A have the marked rows and B the marked columns; the condition
is A(M_u−M_v)B=0. A and B are invertible, so M_u−M_v=0. For r=0 all
words are equivalent. Thus global equality is a two-sided observation
congruence; it is not equality of bare reports f(u), f(v). This also proves
the linear-combination version with ∑ c_i M_wi in place of the difference.

## RDLC-2 — complete normal forms, no law list

If the learned operator monoid S={M_w:w∈Σ*} is finite, enumerate starting
from I and repeatedly right-multiply discovered matrices by each learned
token. Use exact equality to deduplicate and BFS to mark a shortest access
word n(s) for each matrix. (The program uses a finite resource budget and
refuses on exhaustion.) Every emitted matrix belongs to S by induction.
When the queue closes, it contains I and is right-stable under all tokens,
so every M_w is there by induction on |w|. For every s,a create the
transition law n(s)a = n(s M_a); trivial relations may be omitted.

To normalize any word scan left to right, replacing the current normal form
followed by the next token with the table entry. Induction yields n(M_w),
hence equality is decidable at arbitrary word length by a finite relation
presentation. Conversely each table relation preserves M_w, so no
nonidentity can be asserted by these reductions. The separate ROML linear
algebra closure gives a full finite linear multiplication table and right
relations even when a finite matrix monoid is not available. A BFS budget
failure is not evidence of an infinite monoid.

For a matrix s in a finite monoid of size m, a positive return s^k=I, if it
exists, first occurs for k≤m (the earlier powers I,s,...,s^{k−1} must
be distinct; otherwise cancel the repeated segment using s^{k−j}).
Consequently checking the first m powers yields the least identity return
or certifies its absence. No group presentation or period is supplied.

## RDLC-3 — maximal conditional law domain and ignorance

Let X={α M_p:p∈Σ*}; in the finite examples X is obtained by the same
BFS closure. For u,v define G(u,v)={x∈X:x(M_u−M_v)=0}.
At a state x=α M_p in G, every future suffix q has the same response
after u or v. Conversely if every future suffix agrees, the marked columns
span Q^r, so x(M_u−M_v)=0. Thus G is the unique maximal accessible guard
in the observable quotient. This also characterizes equality from any
reachable history, without enumerating histories individually.

If x is outside G, a suffix of length ≤r−1 separates the two rows:
the span of columns M_q β through length j increases until stable, and
if stable cannot increase later since prepending any token preserves the
span. From a nonzero β, at most r−1 strict increases are needed. Therefore
the implementation enumerates suffixes in increasing length, acquires an
actual raw separating report and outputs a shortest suffix for the chosen
access history. In particular f(u)=f(v) alone does not admit a law.
The certificate also enumerates **every unordered pair of distinct
discovered matrices**, computes its entire guard, and replays all marked
suffixes from each accessible state; the histogram covers all pairs,
not a list of chosen targets.

## RDLC-4 — refusal outside the observation contract

No finite raw bank alone certifies the rank bound. For any finite
queried word set choose a longer unqueried word and modify its value in a
new function while retaining all queried reports. The two sources agree
on the finite bank but are not all-depth equivalent. The certificate's
constant versus delayed-defect control implements this obstruction.
ROML without a justified cap returns PROVISIONAL, and LawBook refuses to
promote this to a global law catalogue. A changed source is evaluated as a
new contract, never silently combined with old reports. Equality here is
observational; hidden implementation or physical identity is not implied.

## Exact source provenance and replay

The two vendored files are byte-identical upstream snapshots, not changed
foundations:

- [ROML LEARNER.py](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/37f0d7976e7014b208566edd5a5aa4d3f02f1d80/calculus/00-recognition-residue/roml/LEARNER.py)
  (SHA-256 64ce956b99705c90f1c81b5ba065dcf46f632e568227171db6532a09cb6e471e).
- [SMRC self_recognition.py](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/c3e4459c886f3bd489bc3e8f1a28b0f7a7c45fcf/calculus/00-recognition-residue/smrc/self_recognition.py)
  (SHA-256 8a0d0390eeeb489e50e6763a301a6e3a16c9ce676477c1b140338abe5663212b).
- [ROML theorem](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/37f0d7976e7014b208566edd5a5aa4d3f02f1d80/calculus/00-recognition-residue/roml/THEOREM.md).
  The pinned upstream work is a draft, vendored here for offline reproducibility.

The certificate explicitly hashes the application source and discovery
implementation, records training queries separately from subsequent
verification, and checks exact rational equality (no floating tolerances).
Context checks count comparisons, not independent physical observations.
Replay horizon checks can overlap training and certificate contexts; they are
not a statistically independent test set. No runtime advantage is claimed.
The proofs are elementary finite realization/automata/algebra arguments;
the novelty here is their application to the framework's own raw
recognition interfaces, not a claim of previously unknown abstract algebra.

## AI specialization — discover evidence-edit laws without reading policy

Source: existing `verify_frame` in [Pāṇinian elision ledger](../paninian_elision_ledger.py)
at [AI revision c45ad11](https://github.com/Monty-Dabas/Artificial-intelligence/tree/c45ad11c98686c3dd2f53f35e9e2372303f9d1f7).
An operator-controlled synthetic frame has one evidence item, its induced
obligation, fixed authority and a nonvacuous control. Reset for each word.
Two binary edit flags (elided, carried) describe the entire mutable harness;
thus at most four possible hidden configurations. The opaque ports, revealed
only after learning, set elision (a), restore visibility (b), set carriage
(c), drop carriage (d). The raw output is the existing verdict encoded
REJECT=0, ADMIT=1, INCOMPLETE=2. The source gate determines this value; the
learner never receives the flags, meanings, rules or verdict-producing code.

**Rank bound:** the four states give a one-hot realization: each fixed edit
acts by a 4×4 deterministic transition matrix, with initial row the initial
state and output column the verdict codes. Hence H has rank≤4, regardless
of the actual verdict rule. ROML discovers an invertible 4×4 minor after 60
distinct source reports. Consequently every subsequent law is exact for
this edit/report contract at all depths.

**Results of the automatic BFS and conditional catalogue:**

- 4 observable residuals, 9 transformations, 9-dimensional linear algebra.
- 28 nontrivial right-append rewrites; e.g. aa=a, ab=b, ba=a, ac=ca,
  cd=d, dc=c. Ordering matters because cd≠dc. These are selected
  summaries of automatically generated normal forms, not input hypotheses.
- All 36 distinct pairs: 16 have no common compatible residual, 8 agree
  on one, and 12 on two. Carriage update c is observationally redundant
  exactly after access words c and ac; it is not redundant after ε or a.
- The rejected residual reached by a has minimum repair length one:
  b (restore original evidence) or c (retain obligation) makes the actual
  verifier return ADMIT in this fixture. This is advice about edit plans,
  **not permission to fabricate evidence or to release an AI answer**.
  The existing typed IEL release path and operator authority stay unchanged.
- If the c port stops storing carriage, ac now returns 0 rather than 1,
  and the learned rank becomes 2. The old repair catalogue is invalid for
  the modified source. The learner detects the raw witness.
- 448 rule-context comparisons, 576 pair-guard comparisons, and 1,365
  horizon word comparisons (depth 5). Total distinct baseline calls,
  including all replays, 1,413; training itself used 60. These counts do not
  prove superiority over another learner.

Run from repo root (standard Python; no new dependencies):

    python -B -m ai_trust_enablement.law_discovery.replay --check
    python -OB -m ai_trust_enablement.law_discovery.replay --check

`--write` regenerates the certificate only when intentionally updating the
fixture. This is a new operator-only offline diagnostic, no new HTTP server
endpoint, no free-text LLM factuality benchmark and no replacement for
the actual strict evidence release implementation. All old files unchanged.
