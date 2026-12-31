# Local field recognition and integrability laws (LFRI-1–10)

31 December 2026 — continuation of ODRL, ADRL, IRDD, RERL and UARL.
This programme moves from finite-dimensional vector fields to local field
equations and open-depth conservation hierarchies. It uses the established
adaptive exact-source contrast, recognition kernel, complementary memory and
closure disciplines; no new foundational postulate is introduced. It also
uses standard differential-polynomial/variational algebra and the classical
KdV Riccati generating construction. These known model mathematics are not
claimed as newly discovered results about nature, nor is the classical KdV
hierarchy itself claimed as a novel mathematical discovery. The integration
and certifiable recognition workflow are the deliverables.

## Declared formal source

Let A=Q[u_0,u_1,...] consist of polynomials using finitely many jets of one
scalar field in one spatial variable, without explicit space/time dependence.
u_j denotes the j-th formal spatial derivative, not a fitted sample.
The total derivative X satisfies Xu_j=u_{j+1}. A polynomial field generator
K defines the evolutionary derivation T_K by T_K u_j=X^j K. These commute.
A local polynomial conservation law is a pair (rho,J) with T_K rho=XJ.
Densities differing by XQ, or by a constant, represent the same nontrivial
local conservation class. Conserved integrals require compatible boundaries
(e.g. periodic or vanishing flux); the formal identity alone does not assert
that every physical system has them. No discrete lattice or floating
approximation is used for proof.

Executable source families:

- KdV: K=6u_0 u_1-u_3.
- Heat: K=u_2.
- Airy: K=-u_3.
- Viscous Burgers: K=2u_0 u_1+u_2.
- Viscous KdV: K=6u_0 u_1-u_3+epsilon u_2, with epsilon=10^-12 in
  the replay (any nonzero rational epsilon in the obstruction theorem).

Formal jet reports evaluate the declared source or residual polynomial at
exact integer jets. These are independent coordinates of the formal jet
algebra, not claimed observations from a single empirical solution. The
proof service operates on the declared polynomial source. It is not an
untrusted black-box proof oracle or an experimental measurement port.

## LFRI-1. Exact recovery of a differential-polynomial field generator

Assign weight j+2 to u_j and weight zero to the constant. For each finite
weight ceiling W let A_<=W be the span of monomials of weight at most W.
Given exact raw source values at chosen formal jets, an adaptive learner
recovers the least weight trial containing the generator, provided a
coefficientwise comparison/contrast service is available and W is sufficient.

**Proof.** Monomials in the trial form a linearly independent finite basis.
The evaluation matrix may have a null vector. Its nonzero corresponding
polynomial has a formal jet where it does not vanish: successively assign
each coordinate one of 0,...,d, where d is its current polynomial degree,
choosing an assignment leaving a nonzero polynomial. Such an assignment
exists because a nonzero polynomial in one coordinate over the function
field of the others has at most d roots. The resulting row increases
evaluation rank. Once the rank is full, a compatible trial polynomial is
unique. If comparison against the declared source gives a nonzero residual,
its exact contrast supplies a new incompatible report and thus excludes
the entire trial. If the residual is zero the generator is proved.
Repeat by increasing trial weight. Previously acquired observations and exact
counterexamples are retained. Each trial has finite rank, and all earlier
failed trials have witnessed inconsistent rows; consequently a successful
trial is the least possible ceiling in this filtration. □

For the fixtures, KdV, Airy, Burgers and viscous KdV are recovered at W=5
from seven formal-jet reports; heat at W=4 from five. A W=4 cap for KdV
refuses; raw-only evidence is provisional. The filtration and source
comparison are explicit, not a claim of a universal inductive algorithm.

## LFRI-2. The local exactness gate

Define the Euler operator on A by

```
E(P) = sum_{j>=0} (-X)^j (partial P / partial u_j).
```

Every sum is finite for a polynomial. The identity E(P)=0 holds iff
P=P(0)+XQ for some differential polynomial Q.

**Proof.** Differentiating XP gives
partial_j(XP)=X(partial_j P)+partial_{j-1} P for j>=1, with the second
summand zero at j=0. The alternating Euler sum telescopes, so E(XP)=0.
Constants also vanish.

For the converse use the scaling map P_lambda=P(lambda u_0,lambda u_1,...).
Then dP_lambda/dlambda=sum_j u_j (partial_j P)(lambda u).
Repeated integration by parts is the polynomial identity

```
u_j B = u_0 (-X)^j B + X sum_{l=0}^{j-1} u_{j-1-l} (-X)^l B .
```

It follows by telescoping the total derivative of the sum on the right.
Scaling commutes with X, since every jet scales together. Hence
dP_lambda/dlambda=u_0 E(P)(lambda u)+X R_lambda for an explicit polynomial
R_lambda in lambda with differential-polynomial coefficients. If E(P)=0,
integrate in lambda from 0 to 1; coefficientwise integration stays rational
and yields P-P(0)=X integral R_lambda dlambda. □

For generators with no constant term, T_K rho has zero constant term.
Therefore E(T_K rho)=0 is **equivalent** to the existence of a local flux.
For any two densities, equality of Euler signatures is equivalent to
equality of their class modulo derivatives/constants. Nonzero Euler
signature certifies a nontrivial class, not physically measurable energy.

## LFRI-3. Adaptive recognition of the complete finite density quotient

Given a finite trial basis rho_i, form the linear operator
L_i=E(T_K rho_i). The local law kernel is exactly ker L. An adaptive
evaluation kernel initially over-approximates it. Any false candidate
relation of sampled residuals has a nonzero polynomial Lc; the source
proof detects it and supplies a contrast jet by LFRI-1. Each contrast
raises observed rank and retains all earlier observations. The algorithm
terminates with exactly the coefficientwise kernel inside the trial.

**Proof.** Exact relations vanish on every acquired row, so the true kernel
is contained in the observation kernel. Each verified nonzero contrast
strictly reduces its dimension. If a basis of the observed kernel passes
coefficientwise zero comparison, linearity proves the reverse inclusion.
By LFRI-2, the map E on the resulting density kernel has as nullspace
exactly its trivial classes. Selecting an independent basis of the image
gives the complete nontrivial quotient for that trial, with exact flux for
each representative by LFRI-2. □

For these source fixtures, T_K increases weight by at most three and
X by one. Grading the homotopy primitive in LFRI-2 shows a density of
weight at most W with Euler-zero time derivative has a primitive of
weight at most W+2 (all positive-weight components match separately).
Thus the exact finite flux solve used by the replay is complete for the
chosen fixtures and trial ceilings. It independently checks XJ=T_K rho.

A conventional direct symbolic coefficient kernel supplies a matched
baseline, with no raw probes necessary if the full K is already known.
The replay certifies equality with that baseline, not a superiority claim
over symbolic computation. At KdV weights 2,4,6,8,10,12, the candidate
counts are 1,2,4,7,12,21; adaptive residual evaluations 1,1,2,3,4,7;
and each complete weighted quotient has dimension one. The all-weight completeness theorem below proves why. Every relation and
point is preserved in the replay certificate. Raw-only reports refuse,
and a fabricated all-zero raw response contradicts the exact contrast.

## LFRI-4. Symbolic characterization of total derivatives

For ordinary homogeneous polynomial degree d>=1 (each u_j has degree one),
map a product u_{j1}...u_{jd} to the symmetric polynomial

```
sigma_d(u_{j1}...u_{jd}) = Sym (xi_1^j1 ... xi_d^jd),
```

where Sym is the average over the d! variable permutations. This is
a vector-space isomorphism onto Q[xi_1,...,xi_d] under permutation symmetry:
the distinct multisets of jet indices give scaled monomial-symmetric bases.
Under X this symbol is multiplied by s_1=sum xi_i, by the product rule.

**Proof.** The product rule for X increments one jet index at a time, which
before symmetrization is multiplication by sum xi_i. Consequently the
density is a total derivative iff its symbol is divisible by s_1:
the quotient of a symmetric polynomial by the symmetric nonzero s_1,
when polynomial, is itself symmetric by cancellation and maps back
to a differential polynomial. □

For the linear evolutionary field K=u_k, its action on the degree-d
symbol is multiplication by s_k=sum xi_i^k; a minus or nonzero scalar
coefficient contributes that scalar. It increments a single jet index by
k, proving the formula by the same product-rule argument. The quotient
by the linear polynomial s_1 is a domain. This exact recognition
representation exposes what survives the derivative quotient.

## LFRI-5. Complete all-degree heat conservation classification

For T_{u_2}, every translation-invariant local polynomial density,
modulo total derivatives and constants, is a scalar multiple of u_0.

**Proof.** In each ordinary degree d, a conserved density satisfies
s_1 divides s_2 sigma_d(rho). For d>=2, s_2 is not zero in the quotient
by s_1: substitute (1,-1,0,...,0), obtaining 2. The quotient domain
therefore forces s_1 to divide the density symbol, making it trivial.
For d=1, s_2 is divisible by s_1 and the quotient has only the linear
class u_0: all higher derivatives are exact spatial derivatives. Ordinary
degrees cannot cancel under a linear evolution or under X. This proves
completeness for arbitrary finite polynomial degree and derivative order. □

This class is mass; its local flux is u_1. It does not assert that heat
systems lack any nonlocal, explicitly time-dependent or nonpolynomial
invariants.

## LFRI-6. Complete all-degree Airy conservation classification

For T_{-u_3}, the complete translation-invariant local polynomial density
quotient is spanned by u_0 and the countably many u_j^2 for j>=0.

**Proof.** For d>=3, s_3 is not zero modulo s_1, as shown by
(1,1,-2,0,...,0) giving -6; the domain argument forces triviality.
For d=1 the only class is mass. For d=2, s_3=(xi_1+xi_2)
(xi_1²-xi_1 xi_2+xi_2²) is divisible by s_1, so every quadratic symbol
is a conservation class. Restriction to (t,-t) maps the symmetric
quotient bijectively onto even polynomials in t: the kernel is exactly
divisibility by s_1 and the symbol of u_j² gives (-1)^j t^{2j}.
These are a basis. □

Thus a linear dispersive flow already has infinitely many independent
local differential-polynomial conservation classes, though they are
quadratic rather than the nonlinear KdV hierarchy.

## LFRI-7. Viscosity obstruction: complete Burgers and viscous KdV classifications

For K=2u_0u_1+u_2, and for K=6u_0u_1-u_3+epsilon u_2 with any nonzero
rational epsilon, the complete translation-invariant local polynomial
conservation quotient is exactly the span of mass.

**Proof.** X preserves ordinary polynomial degree. The linear part of T
preserves degree; the quadratic field part raises it by one. Mass is
conserved because each field K is a total derivative. Suppose a
nontrivial conservation class other than mass existed. Remove constants,
the linear mass class and all trivial homogeneous components below
its first nontrivial degree d>=2. These removals preserve conservation
because T commutes with X. The degree-d part of T rho is then precisely
the linear field action on rho_d; no nonlinear contribution from a lower
degree remains. Its symbol is s_2 sigma for Burgers, and
(-s_3+epsilon s_2) sigma for viscous KdV. For d>=2 the multiplier is
nonzero modulo s_1 by evaluation at (1,-1,0,...) giving respectively
2 and 2epsilon. The domain property forces rho_d to be a total
derivative, contradicting its selection. □

The epsilon dependence is exact: however small but nonzero viscosity
is, all non-mass polynomial local conservation classes are lost for
this model. At epsilon=0 the KdV hierarchy below is infinite.
This does not imply arbitrarily small viscosity has a large
finite-time physical effect. The executable uses epsilon=10^-12 and
supplies a nonzero stale momentum residual, rather than rounding it away.
This is an all-degree result, not inferred from the finite weight search.

## LFRI-8. Infinite KdV law generation by a formal Riccati seam

Let z be a formal parameter, and define the unique Laurent series
r=z+sum_{n>=1} r_n z^{-n} by

```
Xr + r² = u_0 + z²,
r_1 = u_0/2,
r_{n+1} = -(X r_n + sum_{i+j=n, i,j>=1} r_i r_j)/2.
```

Comparing formal coefficients proves the recurrence and uniqueness.
Each r_n is a finite differential polynomial of weight n+1. For the
KdV field, every coefficient satisfies the exact conservation law

```
T_K r_n = X J_n,     J_n = 2u_0 r_n - 4r_{n+2}.
```

**Proof.** Extend T_K coefficientwise to Laurent series with T_K z=0.
Since X and T commute, differentiation of the Riccati identity yields
(X+2r)T r=K. Define B=X[(2u_0-4z²)r-u_1]. Direct expansion gives

```
(X+2r)B =
4u_1(Xr+r²)+(2u_0-4z²)(X²r+2rXr)-u_3
= 4u_1(u_0+z²)+(2u_0-4z²)u_1-u_3
= 6u_0u_1-u_3.
```

Thus (X+2r)(Tr-B)=0. On formal Laurent series bounded above in powers of
z, X+2r is injective: if a nonzero series has leading term c z^k,
the product 2z times that term contributes 2c z^{k+1}; no other term
has that exponent. Therefore Tr=B. At z^{-n}, n>=1, the displayed flux
identity follows. This is an all-order formal algebra proof, with no
convergence or boundary condition needed for the local identities. □

The recurrence is the classical Riccati generating construction, used
here as a proof-carrying open-depth extension of the discovered finite
classes. The source remains KdV, not a newly proposed natural law.

## LFRI-9. Infinite independent nontrivial classes, even-coefficient removal and all-degree completeness

Every odd coefficient r_{2j+1}, j>=0, is nontrivial, and these classes
are linearly independent. Every even coefficient is a total derivative.

**Proof (nontriviality).** Ordinary polynomial degree one part L of r-z
solves (2z+X)L=u_0, so
L=sum_{k>=0} (-1)^k u_k/(2z)^{k+1}. The degree-two part Q solves
(2z+X)Q=-L². Modulo X, Q=-L²/(2z) because the remaining terms of the
formal inverse (2z+X)^{-1} contain X. In the symmetric degree-two
symbol quotient of LFRI-4, restrict to (t,-t). The product L² has symbol
(2z+t)^{-1}(2z-t)^{-1}, hence

```
sigma_2(Q) modulo s_1 = -1/[2z(4z²-t²)]
                      = -sum_{j>=0} t^(2j) / [2^(2j+3) z^(2j+3)].
```

For each r_{2j+3}, the indicated nonzero quadratic symbol proves its
class cannot be a total derivative. r_1=u_0/2 is the mass class.
Each odd member has a distinct weight, and X preserves the weight
decomposition up to its uniform +1 shift. Therefore a finite linear
combination of distinct nontrivial weights cannot be trivial unless
all coefficients are zero. This proves infinitely many independent
conservation classes.

**Proof (even triviality).** r(z) and r(-z) solve the same Riccati relation.
Subtracting them gives
X[r(z)-r(-z)]+[r(z)+r(-z)][r(z)-r(-z)]=0.
The difference has leading term 2z. In formal Laurent series,

```
r(z)+r(-z) = -X log[(r(z)-r(-z))/(2z)].
```

The normalized argument has constant term one; the formal logarithm
therefore has well-defined differential-polynomial coefficients by its
formal power series. The left side contains precisely twice the even
coefficients. Each is a total derivative. □

**Proof (completeness of the local polynomial quotient).** KdV is homogeneous:
T raises the weight by three; X raises it by one. Thus every weight
component of a conserved density is conserved separately, since the ideal
of total derivatives is graded. Fix one weight w>0 and a nontrivial class.
Remove all trivial lower-degree homogeneous parts, using commutation of
T and X. Its lowest ordinary polynomial degree d cannot exceed two:
if d>=3, the lowest-degree part of the conservation condition is the
linear Airy action (the quadratic KdV field term raises degree).
LFRI-6 shows its symbol is multiplied by a nonzero s_3 modulo s_1
for d>=3; the quotient domain forces that lowest component to be a
total derivative, contradicting selection. A linear term contributes
only mass at weight two, since u_j=Xu_{j-1} for j>=1. Thus for w>2 any
nontrivial homogeneous class has a nontrivial quadratic component.
The map from weight-w conservation classes to their quadratic symbol
class is linear and injective by the preceding lowest-degree obstruction.
At weight w its symbol has degree w-4 in xi_1,xi_2. Restriction to
(t,-t) is even (by symmetry), so the image space has dimension zero
if w<4 or w is odd, and at most one if w>=4 is even. For each even
w>=4 the generated r_{w-1} has nonzero quadratic symbol by the proof
above, supplying exactly one dimension. Weight two is mass; weight zero
is constant/trivial and weight one contains nothing. Summing finitely
many weight components proves that the odd Riccati coefficients form
a complete vector-space basis of **all** translation-invariant local
differential-polynomial conservation densities modulo total derivatives
and constants for the declared KdV equation. □

This classification does not cover nonlocal, explicitly space/time
dependent, nonpolynomial or multi-field densities. The finite replay is
an independent check of the class dimension and generator agreement,
not the basis of the all-order proof.

## LFRI-10. Discovery/generation agreement and source-change refusal

The adaptive search and Riccati recurrence are separate routes to the
same six weight-2 through weight-12 KdV density classes. The finite search
supplies explicit representatives and fluxes; independent Euler signatures
match the generated representatives up to nonzero rational scalars.
Generated coefficients r_1 through r_15 pass exact local flux equality,
with eight odd nontrivial classes and seven even trivial classes. Odd
weights 3,5,7,9,11,13 are independently searched and have zero nontrivial
classes, as predicted by the all-weight classification.
The proof of LFRI-8–9 covers every finite order, not just these checks.

The mutation to viscous KdV produces a nonzero Euler residual for the
previous momentum class. LFRI-7 proves why all non-mass local polynomial
classes are then unavailable. In addition, the replay rejects a nonzero
total-derivative density as a new fundamental law, refuses raw-only law
promotions and rejects a falsely reported zero residual oracle.

## Evidence and framework integration

- [Replay certificate](CERTIFICATE.json) contains exact source identities,
  generator observations, basis relations, quotient densities, fluxes,
  rank counts, generated-coefficient hashes and negative controls.
- The source-oracle separation follows ODRL/ADRL; the adaptive kernel
  construction continues [IRDD](../invariant/THEOREM.md); exact-vs-small
  residue is consistent with [UARL](../uncertain/THEOREM.md).
- The derivative quotient is a precise representation-specific blind
  ideal: retain Euler signatures and complementary flux records instead
  of counting trivially different densities as independent laws.
- The Riccati recursion is a formal, source-specific open-depth generator.
  It does not redefine the Śūnya cut, assume a universal Lambda tower,
  or derive the physics of an arbitrary field.
- Formal observation counts and algebraic ranks measure information;
  no claim of physical joules saved is made.

Normal and optimized Python replays must agree byte-for-byte with the
certificate. The implementation has explicit finite jet/weight budgets;
the open-depth result follows from the written induction/formal proof.
Actual physical-law identification still requires independent measured
source validation, model discrimination, boundary conditions and error
contracts, rather than trusting arbitrary black-box observations.
