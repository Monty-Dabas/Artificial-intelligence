# Uncertainty-aware recognition laws (UARL-1–8)
## Exact source ambiguity, target-specific experiment design and conservation under uncertainty

31 December 2026 — additive continuation of IRDD and RERL.
Earlier bounded, open-depth, differential, invariant and rational certificates are unchanged.

The question is not whether a learned numerical residual is small. It is whether
**every** source compatible with the admitted observations satisfies a proposed
law, and which additional observation could distinguish the alternatives. This
is a concrete finite-coordinate realization of adaptive recognition, retained
complementary information and exact residue separation, not a redefinition of
Śūnya or a new foundational mathematical assumption.

### Source and evidence contract

The model family is declared, not inferred from a finite sample alone:

```
dx/dt = y
dy/dt = -k x - a x^3 - g y
theta = (k,a,g)
```

All coefficients and reports are exact rational values or rational bounds.
The measurement port is the negative second field component at a chosen state:
`s(x,y)=kx+ax^3+gy`. The claimed source set is a nonempty compatible
subset of an explicit bounded parameter box, cut by the admitted observation
slabs. Reports must really bound the source for any physical interpretation.
The Python fixture plays the role of a declared mathematical source, not
laboratory data. In particular, no assumption of infinite precision is
imposed upon an experiment. A zero-width report is a separate, explicit
source contract. All software decisions are advisory.

## UARL-1. Exact feasible-source reconstruction

Let P={theta in R^m: A theta <= b} be constrained by finite box bounds;
A,b rational. Exact vertex enumeration by all m-row active sets of full
rank yields its vertex set V. P is nonempty iff V is nonempty, and P=conv(V).

**Proof.** A nonempty compact polyhedron has an extreme point (for example,
successively minimize coordinates, retaining the compact minimizer face until
a singleton remains). At a vertex, the active rows span R^m: otherwise some
nonzero h is orthogonal to them, and sufficiently small plus/minus h remains
inside all strictly slack inequalities. Conversely, if m independent rows
are active at a feasible point, any convex decomposition of that point
must satisfy all the same equalities, and hence both endpoints equal it.
Thus the enumeration is exact, including lower-dimensional P. To see
convex-hull equality without an interior assumption, take any nonvertex,
choose h orthogonal to its active rows, and extend both opposite line
segments until they meet an additional independent active row. Boundedness
ensures both endpoints are finite, and the original point is their convex
combination. Repeat on endpoints, increasing active rank until vertices.
All enumerated vertices are rational by exact elimination. Empty input
feasibility is explicitly refused rather than treated as a vacuous proof. □

This applies to the finite box/slab contract only; the code limits parameter
dimension and row count to keep the exhaustive active-set method reviewable.
It is not a scalable substitute for exact linear programming.

## UARL-2. Robust recognition kernel

Consider an affine-in-parameter polynomial vector field
F_theta=F_0+sum theta_i F_i, a finite polynomial trial space C,
and Lie derivative D_theta p=grad p · F_theta. Define the common
law kernel K(P)={p in C: D_theta p identically zero for every theta in P}.
Then

```
K(P) = intersection over v in V of ker(D_v | C).
```

**Proof.** Necessity holds because vertices belong to P. For sufficiency,
write theta as a convex combination of vertices. Since D_theta p is affine
in theta and p is fixed, D_theta p is the same convex combination of the
vertex residual polynomials. Zero at every vertex is coefficientwise zero.
The stacked vertex coefficient matrix is rational; its exact nullspace
basis spans exactly the claimed common laws. If a proposed residual is not
zero for every vertex, a vertex and nonzero polynomial coefficient are an
explicit source counterexample; unisolvence from IRDD then supplies a point
counterexample if desired. □

For P' subset P, K(P) subset K(P'). Observational refinement removes
compatible alternatives and may admit more laws, but never removes a common
law unless the model, trial space, source identity or error contract changes.

## UARL-3. Sharp affine extrema and residual envelope

For a fixed polynomial p, each coefficient r_beta(theta) of D_theta p is
affine in theta. Consequently the minima and maxima of r_beta over P
are attained at vertices. The code records both extrema and their source
witnesses. For a state box |x_i|<=R_i,

```
|D_theta p(x)| <= sum_beta max(|min r_beta|, |max r_beta|) product_i R_i^beta_i.
```

**Proof.** Each affine value is a convex combination of vertex values, so
the extrema are sharp coefficient by coefficient. Triangle inequality and
monomial bounds prove the state-box envelope. Different coefficient extrema
may occur at different vertices; the sum is not claimed to be sharp as a
joint state/source extremum. Zero envelope implies a zero residual on the
specified box, but positive small envelope cannot certify exactness. □

## UARL-4. Two compatible source members can destroy every nonconstant fixed law

For the declared oscillator family, suppose theta and eta are distinct.
Their first components agree, and their second components differ by the
nonzero polynomial

```
-(k_theta-k_eta) x - (a_theta-a_eta) x^3 - (g_theta-g_eta) y.
```

Then the common invariant field inside Q(x,y) is exactly Q (with real
coefficients it is R). In particular the common polynomial invariant ring
is constant, irrespective of how close the two parameter vectors are.

**Proof.** Let a rational p satisfy D_theta p=D_eta p=0. Subtraction yields
S(x,y) times the partial derivative p_y equal to zero, where S denotes
the nonzero difference polynomial above. The field has no zero divisors; thus p_y=0. In characteristic zero
a rational function with zero y derivative belongs to the base field Q(x)
(or R(x)); this follows by reducing numerator and denominator in y and
using divisibility of their derivatives, whose degrees are smaller.
Then D_theta p=y p_x=0, so p_x=0 and p is constant. This is an all-degree
obstruction, not a regression or finite-search result. □

For known k=a=1,g=0, IRDD gives Q[E] with E=y²+x²+x⁴/2.
If g may instead be anywhere in [-10^-12,10^-12], even with known k,a,
UARL-4 denies every nonconstant fixed conservation law valid for the
entire source set. The nominal energy residual is exactly -2gy².
An approximate bound remains meaningful, but exact admission does not follow.

## UARL-5. A parametric storage identity survives source ambiguity

Define E_theta=y²+kx²+(a/2)x⁴. Every individual member satisfies

```
D_theta E_theta = -2g y².
```

**Proof.** The derivatives are 2kx+2ax³ and 2y. Multiplication by
the two field components gives (2kx+2ax³)y + 2y(-kx-ax³-gy),
leaving exactly -2gy². The replay checks this as one identity in
five formal variables x,y,k,a,g, not merely at sampled values. □

When g=0 for every feasible member, a **parametric** conservation family
is proved, even if k,a are unknown. When min g>0, the identity gives strict
loss whenever y!=0; when min g>=0, storage is nonincreasing. If max g<=0,
it is nondecreasing. When both signs are feasible, the sign must remain
unresolved. Nonnegative k,a give a nonnegative storage functional; stronger
positivity/coercivity needs the corresponding parameter restrictions.
The code does not claim a positive-definite physical energy for arbitrary
rational parameter boxes.

This distinction matters: a model-dependent energy family can share its
functional law form while no nonconstant **fixed** invariant is common to
the compatible sources. There is no contradiction with UARL-4.

## UARL-6. Adaptive noiseless observation and exact dimension reduction

Let P be the current nonempty compact convex feasible set and h=dim aff(P).
A candidate report is the linear functional theta·r. When min and max
differ on P, any compatible exact report s intersects P with a hyperplane
not containing aff(P). The affine dimension of the resulting nonempty set
is at most h-1. If the candidate probe rows span R^m and h>0, at least one
has nonzero width: otherwise all candidate functionals would be constant
on P and P would be a singleton.

**Proof.** The direction space of aff(P) is spanned by differences of
members. A positive-width row is nonzero on this direction space. Its
level set therefore cuts the affine hull by codimension one. If every
spanning row had zero width, each difference would be orthogonal to all
of R^m and hence zero. □

An adaptive policy selects the largest predicted response width among the
declared finite probe bank (stable first-row tie-break; equal query cost
and common synthetic reporting units). Each noiseless resolving probe drops
dimension by at least one. This yields at most h such probes to reach a
singleton when the rows span. No claim of optimality for arbitrary noisy
observations, heterogeneous cost or continuous probe selection is made.

For the source theta=(1,1,0), initial parameter box [0,2]^2 × [-1,1],
the bank contains (1,0),(-1,0),(2,0),(0,2). The first two rows are
dependent. Adaptive exact recovery takes 3 observations; a predeclared
ordered sweep through the same bank takes 4. A matched rank-aware fixed
design also takes 3: adaptive selection is not uniquely better than
conventional optimal noiseless identification. The replay exposes both
the refinement and the redundant row of the fixed sweep.

## UARL-7. Target recognition can precede source recognition

A target is an affine functional such as g, or an admissible predicate
constant across the feasible set. It can be determined even though P is
not a singleton. The single exact report at (0,2) gives 2g; if the report
is zero, every remaining member has g=0, and UARL-5 certifies the
parametric conservation family. The remaining two-dimensional uncertainty
in k,a prohibits a universal fixed nonconstant invariant by UARL-4.

**Proof.** The measurement row is (0,0,2); zero gives g=0. With the
declared prior both k,a remain free. D_theta E_theta vanishes for each
member by UARL-5. Distinct remaining members and UARL-4 establish the
fixed-law obstruction. □

This is a scoped minimum query for this target: the prior includes positive
and negative g, so zero queries cannot prove g=0; one query suffices.
It is an example of target-directed complementary memory: keep remaining
source ambiguity, do not demand identification of information irrelevant
to the target and do not export an unproved stronger identity.

## UARL-8. Noise preserves ambiguity and source inconsistency forbids admission

For a bounded interval report [l,u], update P with
l<=row·theta<=u. If the report contains the true response, the true member
remains feasible. The affine dimension need not decrease; repeated bounded
reports need not contract to a singleton. For exact target bounds,
all vertices must agree; a narrow but nontrivial interval does not suffice.

**Proof.** Each update is intersection with a closed slab, hence nested.
Containment of the actual response gives containment of the actual member.
If a compatible source lies in the strict interior of the prior and all
finitely many positive-width slabs, continuity of their affine functions
gives an open neighborhood of compatible sources. No finite positive-width
data sequence of that type can remove this ambiguity. Empty intersection
means the declared model or report contract is inconsistent; no exact
or approximate law is admitted on an empty set. □

The replay includes reports of radius 1/100 for all four probes, leaving a
three-dimensional feasible set, despite full row rank. An inconsistent
report and an inexact binary-float input are refusal controls. With damping
uncertainty ±10^-12 and state |y|<=3, the nominal fixed energy has derivative
bound 18×10^-12, with both signs attainable; its common law remains false.
The exact conservative model has dimensions 1,2,3 of polynomial invariants
through degrees 2,4,8; the uncertain family has only the constant in all
three spaces. The all-degree statement comes from UARL-4, not the replay.

## Framework relationship and evidence boundary

- Adaptive recognition: observation selected by unresolved source width and
  a strictly rank-reducing noiseless contrast; matched conventional exact
  rank/linear-algebra baseline.
- Complementary memory: unresolved feasible directions remain in the
  explicit certificate rather than being rounded away.
- Śūnya / residue: exact coefficient zero and nonzero bounded residual are
  distinct typed outcomes. No change to the frozen dynamic-cut definition
  or proof of a new general exactness principle.
- EMK / REE: dimensional contraction and query-count comparisons are
  information accounting for the stated source contract. They are not
  physical energy savings or claims about arbitrary instrumentation.
- Physical interpretation requires independently bounded measurements,
  correct model selection and matched empirical benchmarks.

[Exact deterministic replay certificate](CERTIFICATE.json). All computations
use rational arithmetic and require the model family explicitly. This is
not unrestricted discovery of natural laws or a production decision engine.
