# Rational Exterior Recognition Law Discovery (RERL-1–10)

31 December 2026 · continuation of IRDD polynomial invariant recognition
and ADRL differential law discovery. This module recognizes a class of
laws that a polynomial first-integral search can miss entirely: conserved
ratios whose numerator and denominator each change. It constructs the
correct exterior response, separates linear zero residues from representable
rational objects, and proves all-degree rational constant fields for
several declared dynamical source families.

## 0. Mathematical scope and lineage

Use IRDD's exact point-jet source, polynomial coefficient trial spaces,
adaptive nullspace refinement and source-bound symbolic proof service.
The earlier [RDT](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/bb6aac5f08f8ca6d2d8312ecb85eda57a2fc5e3b/calculus/05-emk-vector-tensor/RECOGNITION_DEPENDENT_TENSORS.md)
typed slots, [AEG](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/bb6aac5f08f8ca6d2d8312ecb85eda57a2fc5e3b/calculus/04-emk-connection/ADAPTIVE_EMK_GEOMETRY.md)
joint residual, [SREX](https://github.com/Monty-Dabas/Publications/blob/a088ae6a1ddb17be641094da145690db222c83dd/papers/shunya-relational-exactness/THEOREM.md)
observer distinction and RROC's typed object/representation boundary
motivate the construction. The recent unmerged [SCAR #441](https://github.com/Monty-Dabas/Publications/pull/441)
freezes the cut definition and separates complementary acts;
here numerator and denominator are kept as separate recorded
polynomials, and every ratio is guarded by its actual domain.
No claim about zeros of xi, Euclidean spacetime, or arbitrary
native EMK tensors is imported. The construction is ordinary exact
exterior algebra and rational differential algebra applied to
the declared polynomial sources. No new foundational axiom or
literature priority is claimed.

## RERL-1. A ratio law is a differential recognition relation

Let D=D_F be the derivation of Q[x_1,...,x_n] defined by an
exact polynomial vector field. Extend it by the quotient rule
to the rational function field. For p,q polynomials, q!=0,
the rational p/q is an invariant iff

    q Dp - p Dq = 0

as a polynomial. This follows directly from
D(p/q)=(q Dp-p Dq)/q² on the domain q!=0. Necessity for the
rational identity follows because the polynomial ring is an
integral domain. Along a smooth solution, the defined ratio is
constant on each connected time interval on which q!=0.
A quotient is not evaluated at a point with q=0; neither
0/0 nor cancellation is automatically admitted at that point.
An alternative chart or extension is a separate obligation.

If p and q are both invariant, the ratio is invariant. The
converse is false: for F=(x²,xy), Dx=x², Dy=xy, and x/y is
conserved wherever y!=0, although neither x nor y is conserved.
Their changes share a cofactor. This is a genuine new category
of candidate law for the AI, not an unobserved zero derivative.

## RERL-2. Linear exterior discovery instead of guessing fractions

Let W=P_d with ordered monomial basis m_i and let
p=sum p_i m_i, q=sum q_i m_i. The antisymmetric coefficient
lambda_ij=p_i q_j-p_j q_i, i<j, encodes p wedge q.
Then

    q Dp - p Dq
      = sum_(i<j) lambda_ij (m_j Dm_i - m_i Dm_j).

The displayed operator B: wedge² W -> Q[x] is linear in lambda
even though the original unknown ratio relation is bilinear.
At a raw anchor a, evaluate m_i(a) and Dm_i(a) using the raw
point jet; form signed pair responses and recover the current
linear kernel by exact elimination. A symbolic source checker
tests a candidate exterior residual. If nonzero, IRDD's
integer-simplex separation theorem supplies a fresh point,
whose raw signed residue must be nonzero. Each confirmed
point increases rank, and eventually the acquired linear
kernel is exact for the finite trial. This is a proof for
the complete linear exterior kernel, not a search over only
selected candidate numerator/denominator formulas. The
checker sees source coefficients, not the initial raw learner.

Without a source proof channel the output is PROVISIONAL,
no ratio admitted. The conventional direct symbolic exterior
map gives the matched exact reference; it need not query the
raw oracle if polynomial coefficients are known.

## RERL-3. The object-admission gate: exact decomposability

A general vector in ker B need not be the wedge of two vectors.
For nonzero lambda, select a pivot lambda_ij!=0.
Extend lambda by antisymmetry and zero diagonal. Set

    p_k=-lambda_jk/lambda_ij,   q_k=lambda_ik.

Then p_i=1, p_j=0, q_i=0, q_j=lambda_ij.
If lambda is decomposable, the Pluecker identity gives

    lambda_kl=(lambda_ik lambda_jl-lambda_il lambda_jk)/lambda_ij

for every k,l (expand any p wedge q to see it).
The constructed p,q therefore reproduce every coefficient.
Conversely if they do reproduce every coefficient, they are
an explicit decomposition. This proves a necessary and
sufficient exact gate and an explicit four-index failure
witness. The zero wedge only expresses dependent vectors,
so it is not admitted as a nonconstant ratio.

Thus the exact nonconstant rational laws with numerator and
denominator in W correspond precisely to nonzero decomposable
vectors of ker B (up to choice of basis for the associated
two-plane). The set is an algebraic rank-two locus inside a
linear space; the linear law basis alone does not enumerate
all its elements. A different basis of the same two-plane
gives a fractional linear reparametrization of the ratio
where its new denominator is nonzero. The implementation
checks every recovered linear kernel basis vector and can
check any supplied combination, but does not claim complete
enumeration of the rank-two locus.

**Negative control.** For radial D=x partial_x+y partial_y,
the two wedges x wedge y and x² wedge y² separately have
zero response because both of their factors have the same
homogeneous degree. Their sum also has zero linear residual,
but its four independent directions give alternating rank
four and its pivot Pluecker test fails. It is not a single
rational object. This explicitly separates a zero signed
response from lawful object representation.

## RERL-4. Shared Darboux cofactor and the retained guard

If p,q are coprime, nonzero and q Dp-p Dq=0, then p divides
Dp (from p divides q Dp and gcd(p,q)=1), and q divides Dq.
Both polynomial quotients agree:

    Dp=C p, Dq=C q.

This is the shared Darboux cofactor. When D is a degree-f
polynomial vector field and C is nonzero, deg C<=f-1 from
degree of Dp and the integral-domain multiplication rule.
The checker attempts exact polynomial long division of both
derivatives and retains the cofactor only if the divisions
have zero remainder and their quotients agree. Coprimality
is not assumed for an arbitrary discovered pair; the
rational invariant can hold even when that particular
representation lacks a polynomial cofactor.

For an admitted cofactor, along a solution q obeys
q'=C(x(t))q. On every finite interval of existence with
continuous C the solution is q(t)=q(0)exp(int C dt).
Thus if q(0)!=0 its zero set cannot be crossed on such an
interval, and if q(0)=0 the trajectory remains in that
denominator-zero set. This is a source-specific dynamic guard
certificate, not unconditional admission at a boundary.

For the scaled radial source F=(x²,xy), the discovered
ratio x/y has cofactor x. The reciprocal chart y/x has
cofactor x as well. On overlap the ratios multiply to 1;
on either axis one chart is defined and the other is not;
at the origin neither ratio is defined. The pair of charts
preserves a projective direction wherever at least one
coordinate is nonzero, but does not distinguish all signed
states or determine their clock speed. The program tests
both guards and their reciprocal overlap; no redefinition of
zero or division by zero is needed.

## RERL-5. Complete rational field of a radial and scaled-radial source

For D=x partial_x+y partial_y, use the independent rational
coordinates x and t=y/x. D x=x and D t=0. The rational
derivation on Q(x,t) is x partial_x at fixed t. Over any
characteristic-zero field K, the only rational functions
with ordinary x-derivative zero are constants in K: for
coprime numerator/denominator differentiate and use
divisibility/degree, or separate poles. Therefore
ker D=Q(t)=Q(y/x) as a rational first-integral field,
while the polynomial invariant ring is Q (each monomial
of positive total degree has positive Euler eigenvalue,
and distinct monomials are independent).

Multiplication of the field by any nonzero rational or
polynomial scalar leaves the rational kernel unchanged,
since the field of rational functions has no zero divisors.
In particular xD=(x²,xy) has the same complete rational
field and the same constant polynomial ring, even though
its speed and zero set differ. This is an exact example
where polynomial invariant discovery finds only constants
but rational recognition recovers a full one-generator
conservation field.

## RERL-6. Complete rational invariant field of the Newtonian oscillator

Use IRDD-4's F=(y,-V'(x)), with any nonconstant V in Q[x],
and E=y²+2V(x). The complete rational first-integral field
is

    ker D_F on Q(x,y) = Q(E).

Proof. x,E are algebraically independent, and let K=Q(E).
Set R=E-2V(x). The extension K(x,y)/K(x), y²=R,
is quadratic: R has odd valuation at the irreducible
linear factor in E over Q(x)[E], so it is not a square
in Q(x,E). Every rational element has unique form
A(x,E)+y B(x,E) with A,B in K(x). At fixed E the
derivation is D_F x=y, D_F y=-V'. Thus

    D_F(A+yB)=y A_x + R B_x - V' B.

The two coefficient equations for invariance are A_x=0
and R B_x-V'B=0. The first gives A in K. The second
implies partial_x(R B²)=0 since R_x=-2V'. If B!=0,
R B² would be a nonzero element of K. But R is a
nonconstant square-free polynomial in K[x]: any common
factor with V'(x) would give a root of V' algebraic over
Q at which E=2V(root), impossible for transcendental E.
Consequently each irreducible factor of R has valuation 1,
and multiplying by the square of any rational B changes
that valuation by an even integer, never to zero. This
contradicts R B² in K*. Hence B=0 and the only rational
invariants are rational functions of E. The reverse inclusion
is immediate from D_F E=0.

This strengthens the polynomial ring theorem at all degrees;
it is not inferred by the finite wedge candidate count.

## RERL-7. Complete rational invariant field of the coupled 3D source

For a,b,c nonzero and F=(a yz,b xz,c xy), set
U=b x²-a y², V=c x²-a z². Then

    ker D_F on Q(x,y,z)=Q(U,V).

Proof. The independent sign reflections act on the rational
field. The fixed subfield of all three sign flips is
Q(X,Y,Z), X=x²,Y=y²,Z=z²: for each variable use the
quadratic extension and the even/odd decomposition.
Equivalently the extension has the eight parity characters
x^epsilon1 y^epsilon2 z^epsilon3 times rational
functions of X,Y,Z. The derivation flips all three parity
bits, so every parity component of a rational invariant
is invariant separately. On the even subfield, divide
the relation D_F r=2xyz(a partial_X+b partial_Y+c partial_Z)r
by the nonzero rational factor. In independent coordinates
t=X, U=bX-aY, V=cX-aZ the remaining operator is
a partial_t. Its rational constants are Q(U,V).

If a nonzero parity component epsilon!=0 were invariant,
its square would have to belong to Q(U,V). Over the field
L=Q(U,V), the square is

    t^epsilon1 ((bt-U)/a)^epsilon2 ((ct-V)/a)^epsilon3 B(t)²

for some B in L(t) nonzero. The three linear factors
have distinct roots in L (U,V independent; a,b,c!=0).
At any factor with epsilon_i=1 the valuation is odd,
so this expression cannot be constant in t. Contradiction.
Only even rational invariants survive; the full field is
Q(U,V). The possibility of rational poles does not alter
the conclusion, because the argument uses valuations
rather than polynomial degrees.

## RERL-8. No rational hidden integral in the damped quartic source

For F=(y,-x-x³-2y) the rational invariant field is Q.
Suppose a nonzero invariant R=A/B with polynomials A,B
nonzero. In the IRDD linear coordinates u=x,v=x+y, let
A_m,B_n be their first nonzero homogeneous parts.
The nonlinear part of the vector field raises degree by 2,
so the lowest degree of B D A-A D B gives
D_0(A_m/B_n)=0, where
D_0=(-u+v)partial_u-v partial_v. Write t=u/v.
Then D_0 t=1 and D_0 v=-v. The homogeneous leading ratio
has the form v^(m-n) r(t), with r a nonzero rational
function over Q. Its zero derivative demands

    r'=(m-n) r.

The logarithmic derivative of a nonzero rational function
tends to zero at infinity, so m-n must be zero.
Then r'=0 gives a nonzero constant c in Q.
It follows that A_m=c B_n and m=n. If R were not exactly c,
subtract c; the nonzero invariant (A-cB)/B has a numerator
of higher lowest degree than n, contradicting the same
argument. Therefore R is constant.

The damped exterior linear kernel can still contain many
zero residues, but none corresponds to a nonzero decomposable
rational law. This is a particularly strong negative control:
absence is proved for all rational degrees, not only the
finite candidate basis. The finite replay explicitly rejects
all discovered nonzero kernel-basis vectors as
nondecomposable.

## RERL-9. Source-bound replay and matched controls

The fixture replay learns exterior kernels in the radial,
scaled radial, quartic oscillator, damped oscillator and
coupled 3D systems. It compares every linear kernel basis
to direct symbolic normal forms. It checks each basis
candidate for decomposability, independently recomputes
qDp-pDq for every admitted ratio, and refuses invalid
denominator evaluations. The linear kernel and its rank-two
locus are intentionally different results. The CLI prints
full retained linear proofs and finite ratio candidates.
The compact replay retains source hashes, full-wedge replay
hashes and admitted ratio proofs. For the damped source, all
13 basis vectors at trial degree 3 are zero in the linear
exterior map but not decomposable. The theorem above rules
out any nonzero decomposable linear combination throughout
all trial degrees, a stronger result than basis search.

For scaled radial trial degree 3, 45 exterior candidates
yield a 25-dimensional linear kernel; 10 basis vectors
yield exact nonconstant rational ratios while 15 fail the
decomposability gate. For the coupled source the replay
recovers three basis-ratio certificates, while the complete
rational field is Q(U,V), not three algebraically independent
generators. Different ratios can encode the same underlying
invariants.

A changed radial source F=(x²,xy+y) invalidates an old
ratio by a nonzero exact polynomial residual. Its source
identity changes. A forged rank-four zero wedge is refused;
raw-only and contradictory raw-oracle modes are refused.
No arbitrary noise tolerance is introduced.

## RERL-10. Reproduction and limitations

    python -B -m ai_trust_enablement.law_discovery.rational.replay
    python -OB -m ai_trust_enablement.law_discovery.rational.replay

The executable operates on finite trial spaces, not a search
over all rational functions. The complete rational field
theorems are particular mathematical derivations for the
specified source families. No universal black-box induction,
arbitrary nonpolynomial dynamics, physical law, new
foundational assumption or change to a frozen Śūnya
definition is proposed. Exact source verification is separate
from source authentication and experimental evidence. The
law book never authorizes external action.
