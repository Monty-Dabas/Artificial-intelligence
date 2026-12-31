# Invariant Recognition and Dynamics Discovery (IRDD-1–12)

31 December 2026 · continuation of [ODRL](../open_depth/THEOREM.md) and
[ADRL](../differential/THEOREM.md), merged AI PRs #31 and #32.
This stage turns conservation laws, symmetry generators, governing vector
fields, observer transformations and target-relative memory into exact
recognition problems. In specified nonlinear dynamical systems it proves
**complete polynomial invariant rings and a complete polynomial symmetry
module at all degrees**, rather than extrapolating from a finite list.

## 0. Source audit, scope, and what is not assumed

The 31 December Publications main was inspected at
`9b5248e1a12918110862729b33b3d291f2cc9bdd` (SDRE #438).
Use the source-faithfulness and invertible-observer distinction of
[SDRE](https://github.com/Monty-Dabas/Publications/blob/14470bf6d62618593c3d281934dd664cb2a2c000/papers/shunya-dynamic-relational-exactness/THEOREM.md)
and [SREX](https://github.com/Monty-Dabas/Publications/blob/a088ae6a1ddb17be641094da145690db222c83dd/papers/shunya-relational-exactness/THEOREM.md).
The newest [SNRA #439](https://github.com/Monty-Dabas/Publications/pull/439),
[SRAE #440](https://github.com/Monty-Dabas/Publications/pull/440) and
[SCAR #441](https://github.com/Monty-Dabas/Publications/pull/441) were
inspected as unmerged drafts. The last separates an exact local zero
reading from the complete complementary act. Here the analogous
distinction is between a vanishing finite observation and a zero
polynomial operator. None of their arithmetic conclusions or RH
equivalences are assumed as premises.

Specific framework connections at merged
`bb6aac5f08f8ca6d2d8312ecb85eda57a2fc5e3b`:
[AEG](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/bb6aac5f08f8ca6d2d8312ecb85eda57a2fc5e3b/calculus/04-emk-connection/ADAPTIVE_EMK_GEOMETRY.md)
retains the positive joint residue and least rank innovation;
[ARG](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/bb6aac5f08f8ca6d2d8312ecb85eda57a2fc5e3b/calculus/04-emk-connection/AUTONOMOUS_RECOGNITION_GEOMETRY.md)
distinguishes forced from ambiguous continuation;
[RDT](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/bb6aac5f08f8ca6d2d8312ecb85eda57a2fc5e3b/calculus/05-emk-vector-tensor/RECOGNITION_DEPENDENT_TENSORS.md)
keeps tangent and dual slots coupled by inverse-transpose transport;
[CRF](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/bb6aac5f08f8ca6d2d8312ecb85eda57a2fc5e3b/calculus/04-emk-connection/COMPLEMENTARY_RECOGNITION_RETURNS.md)
and [IMC](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/bb6aac5f08f8ca6d2d8312ecb85eda57a2fc5e3b/calculus/04-emk-connection/INTRINSIC_MEMORY_CALCULUS.md)
retain intermediate memory rather than equating identical present
observations with identical futures. SMRC and ROML are pinned development
sources for the adaptive separation and learned-operator pattern. Their
finite linear statements are not unqualified claims about an arbitrary
nonlinear carrier. This work derives the appropriate analogue directly.

Mathematical source: a declared polynomial autonomous vector field
F over Q in n variables, with a repeatable full point jet oracle
(F(z), JF(z)), and an independent symbolic proof/contrast service bound
to the same source. The learner initially sees only these raw point
reports, not the polynomial coefficients. This is an exact synthetic
source contract, NOT a claim that an unknown physical system is
polynomial or that exact derivatives can be extracted from noisy data.
The time parameter below belongs to this conventional ODE source, not
to a new foundational framework clock. No new foundational postulate
is introduced. The finite Python budgets delimit execution, not the
written all-degree theorems. The algebraic results are proved here
using elementary mathematics; no claim of literature priority.

## IRDD-1. Discover the governing vector field before assuming its laws

For a polynomial p of total degree at most d, the integer simplex
S_d={a in N^n: |a|<=d} contains binom(n+d,d) points and is unisolvent.

Proof. The binomial polynomials B_a(x)=product_i binom(x_i,a_i),
|a|<=d, form a basis since each has leading monomial x^a/(a!)
and lower total-degree terms. Ordered by total degree, the evaluation
matrix on S_d is lower triangular with diagonal 1: at b with
|b|<=|a|, B_a(b)=0 unless a=b (a_i<=b_i for every i is required).
Thus evaluations determine every polynomial of degree <=d.

The learner starts at d=0 and grows the trial degree, retaining all point
data. It solves exact interpolation on S_d plus previous contrasting
points. If inconsistent, it increases d. If an interpolant agrees on
the retained record, it asks the independent source checker to test the
polynomial difference. A nonzero difference of finite degree D has a
witness in S_D by the lemma; the raw report there must confirm the
discrepancy. If the difference is zero coefficient-wise, the field is
admitted for this source throughout Q^n and R^n. Since the actual
field has some finite degree, the theoretical search reaches it without
needing a fixed prior degree bound; practical search budgets refuse if
too low. This is source-specific exact reconstruction, not universal
induction from raw observations alone.

Counterexample: for any finite set of sampled points A, the nonzero
polynomial product over the distinct first coordinates (x_1-a_1)
vanishes on A. Add it to a vector-field component; all sampled
field values agree and the governing dynamics differ. If first jets
are also retained, square every factor: its gradient also vanishes
there. More generally powers m+1 hide all derivatives through order m.
The same construction applies to an adaptively acquired finite
transcript. No choice of finite samples by itself removes the
need for a degree/source contract or a proof. In raw-only mode the
field learner refuses global admission.

## IRDD-2. Conservation and symmetry are exact recognition kernels

Let D_F p=grad p dot F. For a polynomial trial space P_d, a conservation
law is an element of ker(D_F|P_d). For the vector trial space P_d^n,
a commuting symmetry G is an element of the kernel of

    B_F G = [F,G] = JG F - JF G.

Both maps are linear in the candidate coefficients although F is
nonlinear. A storage-balance candidate (p,s) is similarly governed by

    C_F(p,s)=D_F p+s.

The candidate sink is a declared span of monomial squares; nonnegative
coefficients in this span suffice for s>=0. This is a sufficient
restricted certificate, not a complete nonnegative-polynomial test.

All three candidate kernels are recovered by raw point queries of these
maps using only the supplied jets. Each nonzero source-verified residual
has a separating simplex point by IRDD-1. Exact coefficient elimination
on the accumulated observations gives a basis for the current blind
space K. A false kernel direction yields a new point whose raw report
is nonzero on K; hence the observation rank increases strictly. Retain
previous reports and stop only when every basis element is independently
verified as a zero polynomial. Every true law is in the observation
kernel; conversely its verified basis spans only true laws. Thus the
kernel is **exactly** complete in the declared finite trial space.
A source of degree f gives residual degree at most d+f-1 for both
conservation and bracket, with the sink bound included for balances.
Finite closure for each trial is therefore guaranteed in exact
mathematics; no global invariant degree ceiling is presumed.

For raw-only operation return PROVISIONAL, global laws empty. A
declared proof channel alone does not authenticate an external
sensor or identify the actual physical system. In this prototype
the source is a pinned algebraic fixture.

## IRDD-3. Adaptive complementary rank and exact cost comparison

Let A be the current stacked evaluation matrix on candidate coefficient
space W. G=A^T A is the positive joint recognition Gram in this
explicit finite rational sector. For real/rational v,
v^T G v=||Av||², so ker G=ker A. A signed sum of responses can vanish
while individual rows are nonzero; the positive joint record avoids this
false cancellation. A new probe B gives G_new=G+B^T B. On K=ker A,
the innovation rank equals dim K-dim(K intersect ker B)=rank(B|K).
This is the precise number of new independent scalar constraints,
not the number of raw values, energy in joules, or a physical metric.

If target T is a linear function of candidate coefficients, the
remaining target ambiguity is T(K); projected observations cannot
be recognized as target-complete merely because other components
were recovered. The least extra linear coordinates to determine T
on each compatible fibre have count rank(T|K): necessity follows by
kernel inclusion; sufficiency by selecting a basis of T's restrictions
to K. This is the finite coefficient-space application of the
SMRC/AEG/IMC recognition innovation principle, not a new general EMK
curvature identity for arbitrary nonlinear systems.

The replay matches direct symbolic normal-form elimination (no raw
queries required if source coefficients are already given) and also
a complete fixed simplex evaluation grid with the derived residual
degree ceiling. The adaptive count includes raw points but the symbolic
proof service has a cost. All candidate rows at a point can be computed
from one raw source jet; do not count them as independent measurements.
No measured energy or superiority over direct symbolic computation is
claimed. Benchmarking would need to meter field/jet acquisition,
exact rational arithmetic, proof cost, and retained data.

## IRDD-4. Complete invariant ring of a polynomial Newtonian oscillator

Consider any nonconstant V in Q[x] and the specified vector field

    x'=y, y'=-V'(x),    E=y²+2V(x).

Then D_F E=0 by direct differentiation. More strongly,

    ker(D_F : Q[x,y] -> Q[x,y]) = Q[E].

Proof. Split a polynomial p into its even and odd powers of y.
D_F exchanges parity, so if D_F p=0, each piece is invariant.
For an odd invariant p=sum_(k>=0) a_(2k+1)(x)y^(2k+1), the
coefficient of y^0 is -V' a_1 and vanishes, forcing a_1=0 since
V' is a nonzero polynomial. In ascending even powers of y,
the coefficient equation a_(2k-1)'-(2k+1)V'a_(2k+1)=0
forces each odd coefficient to vanish. For an even invariant of
highest y degree 2r, its leading coefficient a_(2r)(x) has
derivative zero (coefficient of y^(2r+1)), hence is constant.
Subtract a_(2r) E^r, which is invariant and monic in y^(2r).
The resulting even invariant has smaller y degree. Induction reaches
a_0(x) whose derivative must vanish. All invariants are therefore
polynomials in E. Conversely every polynomial in E is invariant
by the product rule.

This proof is all-degree, not an extrapolation of trial dimensions.
For the quartic fixture V=x²/2+x⁴/4, the replay's integer
normalization is E4=2E=x⁴+2x²+2y². The total degree of E4^k
is exactly 4k, so at degree d there are floor(d/4)+1 independent
invariants, a dimension formula for the *entire* trial space.
The sextic hardening fixture uses V=x²/2+x⁴/4+x⁶/6;
its nonconstant generator has degree 6. These are exact
synthetic polynomial dynamics, not new laws of an actual machine.

## IRDD-5. Complete polynomial centralizer of even hardening potentials

Now specialize the same source to
V(x)=sum_(j=1..m) c_j x^(2j), c_j>=0, c_1>0, and at least one
c_j>0 for j>=2 (a declared hardening-potential class).
The polynomial commuting vector fields are exactly

    {G in Q[x,y]^2 : [F,G]=0} = Q[E] F.

Proof. Each positive energy level is a regular compact closed orbit:
V is strictly increasing for x>0, only the origin is critical,
and the two graphs y=+-sqrt(2(V(A)-V(x))) join at turning points
+-A>0. The motion is periodic with minimal period

    T(A)=4 int_0^1 du /
              sqrt(2 sum_j c_j A^(2j-2)(1-u^(2j))).

Separate dx/dt=y on a quarter orbit and substitute x=A u.
The integral is finite because V'(A)>0 and the only endpoint
singularity is order (1-u)^(-1/2). For every 0<=u<1 the
denominator strictly increases with A, thanks to a positive
higher-order term; hence the minimal period strictly decreases
with A. A smooth commuting field G yields a local flow commuting
with the F flow. For small G-time it is defined on the compact
orbit and has a local inverse there; it takes the orbit to an
F orbit and preserves its *minimal* period (apply the inverse
to rule out a smaller period). Strict period monotonicity forces
it to preserve A, hence E. Differentiating at G-time zero gives
G(E)=0 away from the origin, and polynomial identity extends
this everywhere.

Writing G=(g,h), tangency is V' g+y h=0. The coprime
polynomials y and V'(x) imply y divides g; let g=y k,
then h=-V' k. Hence G=kF with polynomial k. Now
[F,kF]=(D_F k)F=0, and F is nonzero over the polynomial
integral domain, so D_F k=0. IRDD-4 gives k in Q[E].
Conversely every k in Q[E] commutes with F. Thus no other
polynomial symmetry fields exist in this exact source class.

For the quartic source F has degree 3 and E4 degree 4,
so the vector-space dimension through degree d is zero for
d<3 and floor((d-3)/4)+1 otherwise. For the sextic field
replace 3 and 4 by 5 and 6. No prior finite symmetry catalogue
is assumed. All kernel claims are for polynomial vector fields;
general nonsmooth or nonpolynomial symmetries are not classified.

Negative control: for the purely harmonic V=x²/2 the period
is constant, and G=(x,y) commutes with F but changes E.
Therefore period injectivity is essential, and generalizing
the hardening centralizer to all oscillator sources would be false.
It is not an extra foundational axiom: it was proved from the
explicit hardening source.

## IRDD-6. Hamiltonian reconstruction and a distinct dissipation law

For any planar polynomial vector field F=(P,Q), a polynomial
Hamiltonian H with F=(H_y,-H_x) exists iff div F=P_x+Q_y=0.

Necessity follows from mixed partials. For sufficiency integrate
-Q with respect to x termwise to obtain H_0. Then
partial_x(P-partial_y H_0)=P_x+Q_y=0, so this discrepancy
is a polynomial in y alone. Integrate it in y and add to H_0.
The resulting polynomial H is unique up to constant. This
constructs the Hamiltonian instead of guessing that a field is
Hamiltonian. In the quartic fixture H=E4/4, and for the
sextic fixture the integer normalized E6 is 12H.

Change the quartic source to F_d=(y,-x-x³-2y).
The same E4 is no longer conserved:

    D_(F_d) E4 = -8y².

The adaptive balance kernel recovers the storage/sink pair
E4, 8y² from the declared monomial trial banks; the coefficient
signs certify nonnegative storage and sink. E4 is radially
unbounded. Along forward solutions E4 is nonincreasing, hence
each forward trajectory stays in a compact sublevel set,
which ensures global forward existence by local ODE existence
and continuation. The only invariant subset of {y=0} is the
origin (because y'=-x-x³ there). Thus the standard invariance
principle, or the compact limit-set argument, gives convergence
to the origin. This is an exact Lyapunov result for the fixture,
not a measured thermodynamic energy result.

In fact the entire polynomial invariant ring of F_d is Q.
To prove it algebraically, subtract the constant of a purported
nonconstant invariant and isolate its lowest nonzero homogeneous
piece p_k with k>0. In linear coordinates u=x, v=x+y the linear
part becomes (-u+v,-v), whose derivative operator on homogeneous
degree k is -k I+v partial_u. The second term is nilpotent at
degree k (k+1 iterations kill every monomial); the sum is
invertible for k>0 by a finite geometric inverse. The nonlinear
part -u³ partial_v raises degree by 2, so the lowest-degree
condition D_(F_d) p=0 forces p_k=0, a contradiction.
This is a proof of nonexistence at *all* positive degrees,
not an inference from failure to find a degree-six law.

## IRDD-7. A coupled three-dimensional system and its complete invariant ring

For nonzero rational a,b,c, consider

    F=(a yz, b xz, c xy),
    U=b x²-a y², V=c x²-a z².

Differentiation gives D_F U=D_F V=0.
Then in the polynomial ring over Q,

    ker D_F=Q[U,V].

Proof. Decompose any polynomial by the parity vector
epsilon in {0,1}³ of its three exponents:
p=sum_epsilon x^epsilon1 y^epsilon2 z^epsilon3
                         R_epsilon(X,Y,Z), X=x²,Y=y²,Z=z².
D_F maps each parity class into the class with all bits flipped,
a bijection. Thus every separate parity component of an invariant
is invariant. On even polynomials
D_F=2xyz(a partial_X+b partial_Y+c partial_Z).
Use polynomial coordinates t=X, U=bX-aY, V=cX-aZ,
invertible over Q since a!=0. This constant directional derivative
is a partial_t at fixed U,V, so the even invariants are Q[U,V].
If a nonzero odd-parity component (epsilon!=0) were invariant,
its square would be an even invariant. In Q(U,V)[t] that square is

    t^epsilon1 ((bt-U)/a)^epsilon2 ((ct-V)/a)^epsilon3
                         R_epsilon(t,... )².

Because a,b,c are nonzero, its degree in t is at least
|epsilon|>0, contradicting independence of t. Thus all nonzero
parity sectors vanish. Every polynomial in U,V is invariant.
U,V are algebraically independent (linear independent coordinates
in X,Y,Z; the square substitution is injective), and homogeneous of
degree 2 in x,y,z. So the exact dimension through total degree d is
binom(floor(d/2)+2,2). This covers all degrees.

The fixture F=(yz,-2xz,xy) has a=1,b=-2,c=1. The recovered ring
generators may differ by invertible linear combinations/signs,
e.g. the replay recovers 2x²+y² and z²-x². The algorithm derives
their basis from raw observations; the general ring proof determines
that there cannot be an additional algebraically independent
polynomial invariant at a later degree. A second source with all
three coefficients changed tests the same general theorem.

## IRDD-8. Reconstruct the field geometry from conservation laws

For the coupled system,

    grad U cross grad V = 4a F.

This follows directly from the gradients. For any independent linear
change of invariant generators the cross product changes by its
determinant, so the field reconstruction has the corresponding
reciprocal constant factor. The program computes the cross product
of the two *actually discovered* quadratic laws and verifies an
exact scalar coefficient against the independently learned field.

More generally, if G is any polynomial vector field preserving both
U,V, then G=hF for a polynomial h. Indeed the two tangency conditions
give b x G_x=a y G_y and c x G_x=a z G_z. Since a,b,c!=0 and
variables x,y,z are pairwise coprime, y and z both divide G_x,
so yz divides it. Write G_x=a yz h; the equations force
G_y=b xz h, G_z=c xy h. Conversely every hF preserves U,V.
Thus the complete polynomial tangent geometry to these two
conserved relations determines a rank-one module, not the clock
or rate of motion.

For every nonzero polynomial h, ker D_(hF)=ker D_F because
D_(hF)p=h D_F p and the polynomial ring is an integral domain.
The scaled source h=1+x² is positive and has exactly the same
polynomial invariant ring but a different flow rate; at (1,1,1)
the field is doubled. Conservation laws alone therefore cannot
identify the source dynamics or time scale. The missing directional
response must be acquired (IRDD-1). This is a clock/recognition
distinction, not a new physical time theory. A vanishing h can
introduce extra stationary points even while the polynomial invariant
ring stays the same. No claim of unique reconstruction from only U,V.

## IRDD-9. Nonlinear observer transport and typed recognition

Let phi be a polynomial coordinate automorphism with a polynomial
inverse, and let F'=Dphi F composed with phi^{-1}.
For p'=p composed with phi^{-1}, the chain rule gives

    D_(F') p' = (D_F p) composed with phi^{-1}.

Consequently invariant rings are isomorphic. Likewise
[phi_*F,phi_*G]=phi_*[F,G], since the action on every smooth
observable is conjugation and commutators conjugate. Tangent
vectors transform by J=Dphi, dual vectors by J^{-T}, retaining
the exact contraction lambda(v)=(J^{-T}lambda)(Jv). This is
the corresponding typed RDT transport law. No Euclidean metric
invariance under arbitrary phi is asserted; an admitted metric
would also have to transform. A fixed total-degree cutoff is
generally not invariant under nonlinear charts, so a faithful
trial space should itself be pulled back or enlarged.

The replay transports the oscillator by the nonlinear shear
(u,v)=(x,y+x²), inverse x=u, y=v-u². The exact field is
(u',v')=(v-u²,-u-3u³+2uv). Its energy is
u^4+2u²+2(v-u²)². It reconstructs the field from point jets
again, finds the transported complete invariant kernel through
degree eight, verifies the tangent/dual pairings at rational
anchors and rejects the stale untransported energy. This is
a polynomial chart subcase of recognition covariance, not a
general native EMK curvature or gravity derivation.

## IRDD-10. Target-dependent memory and adaptive recognition depth

Return to the quartic oscillator and suppose only h=x² is visible.
The first two successive recognition acts are

    h1=D_F h=2xy,
    h2=D_F² h=2y²-2x²-2x⁴.

Neither observation at a fixed x alone nor h alone determines
the signed state or energy. On the stratum h>0, the energy
E4 is recovered exactly by

    E4=h²+2h+h1²/(2h).

On the seam h=0, h1=0 for all y, but h2=2y²=E4.
Hence use depth one away from the seam, and depth two at
the seam. The latter is required in worst case, e.g.
(x,y)=(0,1),(0,2) have identical h,h1 but different energy.
Even depth one is necessary away from the seam, e.g.
(1,0),(1,1). These are lower bounds for this ordered jet
protocol, not for arbitrary independently accessible sensors.

The same observations determine the full state modulo simultaneous
sign reversal: if h>0, x=+-sqrt(h), y=h1/(2x); if h=0,
y=+-sqrt(h2/2). Since F is odd, the reflection commutes with its
flow, so these two states produce identical h-futures as long
as the flow exists. Conversely the recorded jets separate the
reflection classes, and therefore determine every future
visible h-report by uniqueness. The sign itself is genuinely
unobservable under this protocol, but the target E4 is not.
No need to reconstruct an unobservable sign to preserve the
energy law. This is a nonlinear, stratified counterpart of
target-relative recognition and complementary memory.

For a different readout u=x in the shear chart, u'=v-u²,
so the hidden coordinate is recovered as v=u'+u². A fixed
u without its derivative has arbitrary v; one extra scalar
suffices and is necessary within that source/observation
contract. This is a source-specific complement, not a
postulated state memory device.

## IRDD-11. Actual executable source tests and negative controls

The standard-library Python replay includes:

- Exact inverse reconstruction of six declared source fields, with
  no supplied degree to the learner, and explicit rejected trials.
- Raw adaptive conservation kernels for quartic and sextic
  hardening sources, matched direct symbolic checks, and independent
  point-jet arithmetic controls. Full quartic polynomial invariant
  trial spaces through degree 8 and symmetry trial spaces through
  degree 7 match the theoretically complete ring/module.
- Damped source rejects both nonconstant old degree-eight invariant
  basis elements, discovers a nonnegative storage/sink balance,
  and retains the algebraic all-degree nonexistence proof.
- 3D coupled sources have complete polynomial invariant rings
  verified through several finite degrees; the two discovered
  quadratic generators reproduce the field up to a constant scale.
- Clock change preserves the ring and provably changes field values;
  harmonic dilation breaks the overly broad centralizer inference.
- Raw-only refusal, false raw report refusal, finite observation
  collision, source identity hashes and nonlinear observer drift.
- 49 adaptive readout test points: 42 require first-depth retention;
  seven lie on the seam and need the second act. Reflection
  ambiguity and target recovery are both retained.
- Fixed-grid and conventional direct symbolic comparators. No
  raw point count is claimed as physical joules.

The compact certificate contains every representative law in
selected primary trials and every contrast-point rank change;
larger trials are reproducible with full replay hashes, and the
CLI emits their complete law proofs. Numeric counters supplement
the all-degree written arguments, not replace them.

## IRDD-12. Limits and reproduction

Exact polynomial-source proof service remains essential.
Neither arbitrary unknown physical ODEs, unrestricted PDEs, noisy
derivative estimates, nor the complete algebra of all possible
nonpolynomial invariants are solved. The examples are deliberately
chosen exact diagnostic systems, not experimental results. No
new foundational axiom or source-free induction is proposed.
Existing energy economy, Śūnya, C-IEL, and ADRL results are untouched.
A law's certificate binds the exact source; it supplies no external
authority to execute actions.

From the AI repository root:

    python -B -m ai_trust_enablement.law_discovery.invariant.replay
    python -OB -m ai_trust_enablement.law_discovery.invariant.replay

CLI instructions appear in the adjacent README. No third-party CAS
or numerical tolerance is used.
