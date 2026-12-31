# Open-depth adaptive recognition law discovery (ODRL-1–8)

31 December 2026 · additive extension of [RDLC](../THEOREM.md), preserving its
finite-rank fixture, source pins and refusal rule. This experiment removes the
finite-state **and** finite-Hankel-rank restriction for a declared, exactly
executable source class. It does not infer an unrestricted universal law from
finite observations.

## Mathematical lineage and scope

- [Merged SREX](https://github.com/Monty-Dabas/Publications/blob/a088ae6a1ddb17be641094da145690db222c83dd/papers/shunya-relational-exactness/THEOREM.md):
  preserve distinctions under invertible observer transport; do not identify
  agreement at one observation with equality of source laws.
- [Merged SDRE](https://github.com/Monty-Dabas/Publications/blob/14470bf6d62618593c3d281934dd664cb2a2c000/papers/shunya-dynamic-relational-exactness/THEOREM.md):
  source-faithfulness requires a separating record, not merely a static readout.
- [SNRA #439](https://github.com/Monty-Dabas/Publications/pull/439) and
  [SRAE #440](https://github.com/Monty-Dabas/Publications/pull/440), both
  inspected 31 December as unmerged drafts: adaptive resolution and full
  recognition-act records motivate the finite-observer obstruction below.
  No draft arithmetic theorem is used as an established premise.
- [SMRC exact adaptive acquisition](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/c3e4459c886f3bd489bc3e8f1a28b0f7a7c45fcf/calculus/00-recognition-residue/smrc/THEOREM.md)
  and the already integrated RDLC workflow: retain source-bound evidence and
  refine a collision rather than guess a missing distinction.

All proofs below use exact elementary polynomial arithmetic and the specified
source semantics. No new foundational axiom, rank/degree cap on the source,
physical law, or RH-specific premise is introduced. A polynomial source
contract is an explicit *scope*, not an assumption about unknown real-world
systems. The executable prototype has resource ceilings; hitting one refuses
rather than closing a law.

## ODRL-1: an infinite source, genuinely beyond finite realization

Let a finite alphabet of opaque ports act on all integers Z by integer
polynomials F_a(x). Words act chronologically:
F_empty(x)=x; F_(wa)(x)=F_a(F_w(x)).
Observation at anchor x is the exact integer F_w(x).
The source contract is explicit to a separate proof service but **not**
to the discovery routine: it receives only raw reports and either a source
proof or a new contrast anchor. The fixture in SOURCE.json has four ports,
revealed here for verification, not as candidate identities:
a:x+1, b:-x, c:x², d:2x.

States a^n(0)=n are distinct without bound. The observable monoid is infinite
because each a^n is a distinct translation; no finite normal-form table can
contain all operators. More strongly, H(p,q)=F_(pq)(0) has **infinite rank**:
restrict rows to p=a^n for n≥1 and columns to q=c^j for j≥0. The entries are
n^(2^j). If a finite linear combination of distinct columns vanished for
every n≥1, the polynomial sum_j α_j x^(2^j) would have infinitely many
distinct roots, so it would be identically zero. Distinct monomials have
independent coefficients; thus every finite column subset is independent.
There is no fixed finite-dimensional linear realization of this report
function. The displayed finite rank 1–8 witnesses are sanity checks, not
the proof of infinity.

## ODRL-2: exact recognition as a contextual act

For words u,v let Δ_uv(x)=F_u(x)−F_v(x). A law at a chosen state x is
observational equality exactly when Δ_uv(x)=0. The maximal all-future
contextual guard is exactly this zero set: necessity follows by taking the
empty suffix, sufficiency because equal integer states remain equal under
every deterministic suffix. At state x with Δ≠0 the empty suffix is already
a distinguishing observation. Global equality on all integer states holds
iff Δ is the zero polynomial: a nonzero polynomial cannot vanish at
infinitely many integers. Moreover every integer-state global equality
implies F_(puq)=F_(pvq) for arbitrary finite prefix p and suffix q by
composition. In this fixture, equivalence at initial 0 for *every* left and
right context also implies global equality, since a^n reaches infinitely
many states n. That converse is not assumed for arbitrary other sources
without infinite reachable states.

For any pair whose difference is nonzero of degree d, the conditional guard
contains at most d distinct integers. Represent it faithfully by the exact
polynomial predicate, not an incomplete list of observed roots. There is no
global degree bound: repeated squaring gives degree 2^j. The proof for each
individual word is finite.

## ODRL-3: independently checked symbolic proof

A coefficient vector denotes its polynomial in ascending degree. Exact
addition and multiplication agree with polynomial addition and multiplication
by distributivity. Horner composition constructs F_a∘F_w; induction on
the length of w proves the resulting vector is F_w. The runtime evaluator
uses integer Horner evaluation of the port contract; the symbolic interpreter
uses coefficient convolution and composition. Thus a zero coefficient
difference is an exact source-bound certificate for **every** integer state
and every surrounding context, independent of the discovery horizon. No
number of agreeing samples is treated as sufficient by itself. The explicit
source contract is SHA-256-bound. The checker independently recomputes both
vectors from that contract. This is an algebraic proof of the specified
source semantics, not authentication of an arbitrary external oracle.

## ODRL-4: adaptive distinction and finite catalogue closure

For any finite candidate bank W of m words, start with anchor 0, partition W
by equal observed signatures, select a still-unproved pair in a collision
class (largest class first), and ask the separate exact checker:

1. Δ=0: admit the source-bound identity; this pair never needs more anchors.
2. Δ≠0: for degree d, at least one of 0,1,...,d is not a root. Select a
   separating anchor and acquire raw reports there; refuse if the predicted
   separation is not confirmed. Retain the earlier reports.

A new confirmed contrast splits at least one old class. Since there are at
most m classes, at most m−k initial-to-final refinements occur, where k is
the initial number of classes. Finer universal bound: if D is the maximum
degree among these particular finite compositions, every false collision
vanishes after D+1 distinct anchors, because every nonzero difference has
degree ≤D. D is derived from these words, not a bound on the source.
A prior proved pair cannot later split under the same source. At termination,
every word in a group equals its representative by an exact proof, and
different groups differ on a retained anchor, so the partition is exactly
the semantic quotient of W. It yields m−g representative equalities, g
classes, hence all within-W equalities by transitivity. This is complete
for W only. Increasing the candidate horizon is an open-ended search,
not a claimed finite presentation, termination over all laws or discovery
of every identity at once.

The learner consumes only queries/contrast results; it neither enumerates
source coefficients for initial candidate formation nor receives proposed
law templates. Its proof service is not an unknown-black-box learner;
this deliberate split is what makes exact admission possible.

## ODRL-5: source-free impossibility and unsafe resolution

For any finite integer anchor set A, polynomials 0 and
P_A(x)=product_(a in A)(x−a) agree at every anchor yet differ at any integer
outside A. Thus, in the union of all polynomial degrees without a supplied
proof or degree bound, finite raw agreement alone cannot establish global
equality. For any finite observed word bank, the earlier RDLC delayed-word
argument likewise constructs a different deterministic report function
agreeing on the entire bank. The indistinguishability argument applies even
to an adaptive finite learner: choose the alternative matching the exact
transcript, so its successive choices remain the same. With no proof channel
the implementation returns PROVISIONAL and emits no global law.

SREX-compatible scaled observation: for any fixed signed nonzero integer
residue δ, an exact observer reports δ/n at anchor scale n. The inverse
recovers δ; any fixed positive resolution eventually reports blindness.
For resolution 1/n², absolute detection is possible for n>1 because
|δ|/n≥1/n>1/n². Thus stabilization of a report is not equality of the
source act. This is an elementary application independent of the
prime–Gamma setting of the draft SNRA/SRAE work; no assertion about RH.

## ODRL-6: source drift and reusable law closure

For the altered source SOURCE_CHANGED.json only c changes to x²+x.
Every old receipt is pinned to the original source hash and must be
rechecked before reuse. An automatically selected old identity c=bc
fails at x=1 (old [1,1], new [2,0]); the exact new difference is 2x.
The same adaptive algorithm rediscovers the altered catalogue, instead
of relabeling old source evidence as new. All accepted identities retain
the all-context theorem for their own source. A source hash mismatch is
not evidence that all old laws fail; it means their applicability must
be re-established. No law book has permission to execute an external action.

## ODRL-7: exact replay and matched baselines

The primary catalogue consists of all 341 words of length ≤4.
No identities are inserted as targets. From a single anchor only 14
observational classes appear; three adaptive separating anchors refine
to 175 exact classes and 166 representative identities. Examples
automatically found: bb=empty, bc=c, ad=daa, bd=db.
These are newly discovered by the program for the declared source, not
previously unknown abstract mathematics. The certificate contains every
global proof and every refinement, 8,134 context checks with a separate
direct arithmetic reference, 2,046 pointwise interpreter checks, and
rank witnesses through 8. An automatically selected law is also lifted
to a context longer than the discovery horizon.

The fixed degree-bound grid baseline tests all 341 words on 17 anchors
(maximum candidate degree 16): 5,797 raw reports versus 1,364 adaptive
reports, plus 169 proof service calls. The matched conventional **direct
symbolic grouping** also gives 175 exact classes and needs no discovery
queries if allowed to inspect the source definitions; our replay compares
all classes against it. Raw report counts do not include symbolic costs.
No performance, unbounded speedup or physical joule advantage is asserted.

The extended depth-5 replay examines 1,365 words and finds 512 exact classes, 853 representative identities, 41,797 context checks and 8,190 direct arithmetic checks. The same four anchors suffice for this finite bank. It uses 5,460 raw reports plus 856 proof-service calls versus 45,045 fixed-grid reports (degree 32); the full replay is committed by hash and the CLI emits every individual proof. Degree witnesses through 256 supplement the unbounded degree theorem.

The changed source's 85-word catalogue produces 66 exact classes and 19
representative identities. 68 of the original 166 representative identities
fail under the changed source (each rechecked with a fresh contrast).
The frozen certificate also includes a delayed polynomial invisible on
every acquired anchor, raw-only refusal, source/chart mismatch refusal,
and fixed-vs-adaptive resolution controls.

## ODRL-8: running beyond the fixed fixture

From the repository root, exact standard-library Python:

    python -B -m ai_trust_enablement.law_discovery.open_depth.replay
    python -OB -m ai_trust_enablement.law_discovery.open_depth.replay
    python -B -m ai_trust_enablement.law_discovery.open_depth.cli discover --depth 5
    python -B -m ai_trust_enablement.law_discovery.open_depth.cli prove ad daa
    python -B -m ai_trust_enablement.law_discovery.open_depth.cli discover --depth 3 --raw-only

The CLI accepts --source before the subcommand for another declared integer
polynomial contract. Candidate/degree/coefficient/word budgets apply and
refuse oversized requests. Exact validation of any externally supplied
source and any physical observation remains the operator's job. This is a
general exact-source diagnostic, not universal autonomous scientific
discovery and not a new AI release or security policy.
