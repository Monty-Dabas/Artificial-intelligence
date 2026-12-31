# Generalized field integrability discriminator (GFID-1–9)

31 December 2026 — extension of [LFRI](../field/THEOREM.md) and
[UARL](../uncertain/THEOREM.md). The generator discovery now asks not only
what laws survive for one known source, but what algebraic condition on
an unknown polynomial nonlinearity permits an additional higher-order
local conserved density. The complete answer below is for an explicit
differential-polynomial family and derivative-order ceiling. Standard
variational algebra is used; no new foundational assumption is introduced.
No mathematical-priority or new natural-law claim is made.

## Source contract and result

Let u_j be the formal spatial jets as in LFRI, X the total derivative,
and T the evolutionary derivation for

```
K = f(u_0) u_1 - u_3,       f in Q[u_0].
```

Consider all translation-invariant polynomial densities rho(u_0,u_1,u_2)
with a local differential-polynomial flux, modulo total derivatives and
constants. There are exactly **four independent conservation classes
if f'''=0, and exactly three otherwise**.

The additional class has a genuine second-order representative; the
first three are mass, momentum and the generalized energy/storage
functional. Here primes refer to differentiation in u_0, not time.
The theorem does not assert absence of all higher-order, nonpolynomial,
nonlocal or explicitly time/space-dependent laws for nonquadratic f.

## GFID-1. Variational determining equation

For Q=E(rho), conservation is equivalent to

```
L(Q) := TQ + X³Q - f XQ = 0.
```

**Proof.** LFRI gives conservation iff E(T rho)=0, since the chosen K
and its prolongations have zero constant term. The Fréchet derivative
of K in a formal variation v is
K_* v = -X³v+f Xv+f' u_1 v.
Its formal adjoint is X³-f X, because the multiplication term cancels
the derivative of f in integration by parts. The identity
E(T rho)=T(E rho)+K_*^dagger E rho follows directly by varying T rho:
extend T to fix the auxiliary independent variation jets v_j and let
delta_v u_j=X^j v. Then
delta_v(T rho)-T(delta_v rho)=sum_j (partial_j rho) X^j(K_*v).
Modulo X, delta_v rho is Qv, and T commutes with X. Integrating the
last sum by parts gives Q K_*v, then (K_*^dagger Q) v. Consequently
delta_v(T rho) is congruent to (TQ+K_*^dagger Q)v; applying the Euler
operator in the independent v variables identifies the coefficient of
v exactly. This proves the claimed identity and equivalence. □

## GFID-2. Highest-jet recognition forces a constant leading coefficient

For any finite-jet polynomial Q satisfying L(Q)=0 with highest active
jet index m, its derivative Q_{u_m} is constant.

**Proof.** Write TQ=sum_j Q_j[-u_{j+3}+X^j(fu_1)].
By the chain rule,

```
X³Q = sum_j Q_j u_{j+3}
     + 3 sum_{i,j} Q_{ij} u_{i+2} u_{j+1}
     + sum_{i,j,k} Q_{ijk} u_{i+1} u_{j+1} u_{k+1}.
```

The first sum cancels the linear Airy part of TQ. The highest-order
nonlinear parts of TQ-fXQ have order at most m+1 (and in fact the
u_{m+1} terms cancel). Thus u_{m+2} occurs only in the second sum, with
coefficient 3 sum_j Q_{mj}u_{j+1}=3X(Q_m). The determining equation
forces XQ_m=0. A finite differential polynomial in ker X is constant:
if it depended on a highest jet u_i, the coefficient of independent
u_{i+1} in its total derivative would be its nonzero u_i derivative.
Therefore Q_m is constant. □

This is a general necessary condition for any order of cosymmetry in
the stated source family, not just the finite implementation trial.

## GFID-3. Complete second-order normal form

Every local conserved polynomial density of derivative order at most
two is equivalent modulo total derivatives to

```
rho = c u_2²/2 + A(u_0) u_1² + B(u_0),
A(u_0) = 5c f(u_0)/6 + C,
```

where c,C are constants and B is a polynomial.

**Proof.** For an arbitrary polynomial rho(u_0,u_1,u_2), its Euler
signature has order at most four and the highest coefficient
Q_{u_4}=rho_{u_2u_2}. If this is nonzero, GFID-2 shows it is constant
c; if zero, take c=0. Thus rho=c u_2²/2+a(u_0,u_1)u_2+b(u_0,u_1).
Choose a polynomial p with p_{u_1}=a. Because
Xp=p_{u_0}u_1+a u_2, the a u_2 term can be removed modulo X.
Hence rho is equivalent to c u_2²/2+F(u_0,u_1). Its Euler signature
is Q=c u_4+R, R=E(F) of order at most two.

The coefficient of u_4 in L(c u_4) is 5c f' u_1:
expand X^4(fu_1)-fu_5 by Leibniz, with the terms containing u_4
arising from 4(Xf)u_4 and (X^4 f)u_1. The coefficient of u_4
in L(R) is 3X(R_{u_2}) by the chain rule used in GFID-2, which also
works when R has order less than two. Therefore
X(3R_{u_2}+5c f)=0. The kernel of X is constant, so
R_{u_2}=-5c f/3+constant.
But R_{u_2}=-F_{u_1u_1}; integrate twice with respect to u_1 to obtain
F=(5c f/6+C)u_1²+D(u_0)u_1+B(u_0).
The linear term is X of a polynomial primitive of D, hence trivial.
This proves the complete normal form, including the cases c=0 and
R_{u_2}=0. □

There is no hypothesis that the original density is quadratic in
derivatives: the determining equation forces the quotient normal form.

## GFID-4. Exact remainder and the third-derivative gate

For the normal form with initially arbitrary A,B and constant c,
there is an explicit local polynomial flux J with

```
T rho - X J =
  (5c f'/2 - 3A') u_1 u_2²
  + (A''' - c f''') u_1^5/4
  + (A f' - B'''/2) u_1³ .
```

**Proof.** The Euler signature is c u_4-A' u_1²-2A u_2+B'.
Integration by parts of T rho gives that signature times K,
plus X(2A u_1 K+c u_2 XK-c u_3 K). For the product with K, reduce
the terms as follows modulo X:

- c f u_1 u_4 is congruent to (5c/2)f' u_1 u_2²
  minus (c/4)f'''u_1^5; -c u_4 u_3 is a derivative.
- The A terms multiplying f u_1 are congruent to A f' u_1³.
  The A terms multiplying -u_3 are congruent to
  -3A' u_1u_2² + A''' u_1^5/4.
- B' f u_1 is a derivative of the polynomial primitive of B'f;
  -B' u_3 is congruent to -B'''u_1³/2.

For instance the first identity follows by integrating
f u_1 u_4 once, then moving the derivatives in
-f' u_1²u_3 and -f u_2u_3, and finally using
f''u_1³u_2 congruent to -f'''u_1^5/4. Each step is an exact product-rule
identity. Adding the displayed derivative terms yields J in the
implementation; the formal certificate verifies the full identity
with independent formal derivative slots for f,A,B and c. □

Let the three coefficients of the remainder be C1,C2,C3. The Euler
operator of C1 u_1u_2²+C2 u_1^5+C3 u_1³ has u_4 coefficient
2C1 u_1. Thus it can vanish only if C1=0. With C1=0 its u_2
coefficient is -20 C2 u_1³-6 C3 u_1. Independent powers force
C2=C3=0. These are also sufficient. The formal symbolic replay
checks both highest-coefficient identities. Substituting the
GFID-3 value of A, the three conditions become exactly

```
c f''' = 0,
B''' = 2 A f'.
```

The obstruction is therefore a genuine nonzero local law residual,
not a numerical tolerance or an unverified regression.

## GFID-5. Full dimension and explicit basis through derivative order two

The previous conditions integrate to

```
A = 5c f/6+C,
B'' = 5c f²/6+2C f+b_2,
B = I²(5c f²/6+2C f)+b_2 u_0²/2+b_1 u_0+b_0,
c f''' = 0.
```

I denotes the polynomial primitive with integration constant zero.
Thus the complete quotient basis is:

1. u_0 (mass),
2. u_0²/2 (momentum),
3. u_1²+2 I² f (first-order energy/storage),
4. u_2²/2+(5/6) f u_1²+(5/6) I²(f²), **only when f'''=0**.

**Proof.** Existence follows from GFID-4 with the explicit J.
Completeness follows from GFID-3 and integration of the two necessary
and sufficient equations. Independence follows by descending highest
jet of the Euler signatures: the fourth has u_4 coefficient one;
the third has u_2 coefficient -2; momentum has Euler signature u_0;
mass has constant one. No nonzero combination can be trivial.
The additive constant b_0 is a trivial density. Hence there are
four or three classes precisely as stated. □

For f=6u_0, the fourth density is u_2²/2+5u_0u_1²+
(5/2)u_0⁴, matching the weight-eight Riccati-generated KdV class
up to a nonzero scalar. For f quadratic the higher class exists as
well. For f=6u_0+10^-12 u_0³, f''' is exactly 6×10^-12 and
the attempted fourth representative has the exact obstruction
-f'''u_1^5/24. Thus an arbitrarily small nonquadratic component
changes this exact classification. This does not imply a large
finite-time dynamical change or prove full nonintegrability.

## GFID-6. Adaptive nonlinearity recovery before classification

The declared source family has K=f(u_0)u_1-u_3.
At formal jets u_1=1,u_3=0, the report equals f(u_0). The learner
selects successive distinct rational states, fits the least-degree
compatible polynomial via exact Vandermonde elimination, then uses a
separate coefficient proof/contrast service. A nonzero residual
provides a root-bound contrast excluding the current trial.
With exact comparison, a polynomial f of degree d can be recovered
from d+1 reports by this adaptive scheme for the replayed fixtures.

**Proof.** d+1 distinct evaluations give an invertible Vandermonde
matrix. A lower-degree compatible interpolant, if not the source,
provably differs at a new rational state since a nonzero polynomial
cannot vanish on every integer. Each contrast makes the fully determined
lower trial inconsistent and adds a distinct report. At degree d the
interpolant matches the source, so an exact comparison closes the proof.
For a polynomial of actual degree d and a trial increasing from zero,
the algorithm uses exactly d+1 raw values: at each level the lower
trial is incompatible after its additional contrast, and no extra
sample is required once the next Vandermonde system has size d+1. □

The replay checks degrees 0,1,2,3,4. A fixed degree-four Vandermonde
design takes five values; if the true degree is known in advance,
a matched direct design uses d+1 as well. An additional general
weighted-field recovery from [LFRI](../field/THEOREM.md) verifies each
fixture independently without using the target f-only report layout.
Raw-only recovery is provisional; a degree-two cap rejects the cubic
contrast, even with coefficient 10^-12.

## GFID-7. Exact family source discrimination and negative controls

The [deterministic Python certificate](CERTIFICATE.json) includes the
symbolic chain-rule identity with arbitrary function derivative slots,
all seven explicit source functions and their exact recovered coefficients,
normal-form density/flux representatives, Euler signatures, the
third-derivative obstruction, and the known KdV hierarchy match.

| Nonlinearity | Exact f-only probes | Complete dimension through order 2 |
| --- | ---: | ---: |
| constant | 1 | 4 |
| 6u | 2 | 4 |
| 6u² | 3 | 4 |
| 6u+3u² | 3 | 4 |
| u³ | 4 | 3 |
| 6u+10^-12u³ | 4 | 3 |
| u⁴+2u | 5 | 3 |

The certificate verifies all admitted fluxes, linear independence of
Euler signatures, explicit nonzero Euler obstruction for rejected
second-order classes, correct source recovery and raw-only/trial-cap
refusals. The proofs apply to every rational polynomial f, not
only the finite fixture bank. The implementation has finite resource
budgets; the all-f statement is the written normal-form derivation.

This is a model-family integrability discriminator at a specified
derivative-order ceiling. It neither assumes integrability nor proves
general nonintegrability from failure of one class. It connects adaptive
source recognition, exact residue, and classification: an exact coefficient
gate learns which family admits an additional law. No alteration of frozen
framework foundations or conversion of information counts to physical
joules is made. Physical application would require validation that
the observed field is governed by the declared family, with quantified
source errors and boundary conditions.

## GFID-8. Exact observational equivalence of entire conservation catalogues

For two polynomial sources with unit dispersion,
K_f=f(u_0)u_1-u_3 and K_g=g(u_0)u_1-u_3, the following are equivalent:

1. f-g is constant.
2. Their complete conservation-density quotients through derivative order
   two agree.
3. Their entire translation-invariant local differential-polynomial
   conservation-density quotients, at arbitrary finite order, agree.

If f-g is not constant, their common derivative-order-two conservation
quotient is exactly the span of mass and momentum.

**Proof.** If f-g=C is constant, T_f-T_g=C X on every generator u_j
and hence on every differential polynomial. For any density rho,
their residuals differ by the total derivative C Xrho; thus they
define exactly the same local conservation classes at all orders.
This proves (1) implies (3) and (3) implies (2).
If the order-two spaces agree, the first-order energy density of f
is also conserved for g. GFID-4 applied with c=0,A=1 gives
B'''=2g' whereas for f it gives B'''=2f'. Thus f'=g' and f-g
is constant, proving (2) implies (1).

For a common density, its normal form from GFID-3 gives
A'=5c f'/6=5c g'/6. If f' differs from g', the polynomial domain has
no zero divisors, so c=0. Then A=C and B'''=2C f'=2C g' forces C=0.
Consequently B is at most quadratic; modulo constants it is a
combination of mass and momentum. Those two classes are common
for every f,g by GFID-5. □

This is a complete equivalence test for the **entire** local polynomial
conservation catalogue without enumerating all its higher-order laws.
The blind direction is a genuine uniform spatial transport term.
A catalogue need not reconstruct the generator; a distinction between
the invariant law and the rate/transport of motion remains necessary.

## GFID-9. Inverse recognition, missing clock and minimum complementary reports

Extend the family to K=F(u_0)u_1-bu_3 with nonzero rational b.
Divide by b: the normalized coefficient is f=F/b.
Multiplying a derivation by a nonzero constant does not change its
conservation quotient, so GFID-8 gives the exact equivalence criterion
for sources (F,b),(G,d), b,d nonzero:

```
F/b - G/d is constant.
```

The normalized first-order density rho=u_1²+B(u_0) determines
f'=B'''/2 and hence its zero-constant representative f_*=I(B'''/2).
It can, for example, be normalized from the complete quotient through
derivative order one by setting the u_1² coefficient to one and
removing mass and momentum; adding those two classes does not affect
B'''. Thus a conservation catalogue identifies the normalized nonlinear
shape while leaving a clock scale and uniform transport unresolved.

Once f_* is known, all compatible sources have

```
K = b(f_* u_1-u_3)+a u_1,       b nonzero.
```

A formal jet with u_1=0,u_3=1 gives -b; a second at u_0=0,u_1=1,u_3=0
gives a, because f_*(0)=0. These two scalar exact observations recover
the full field uniquely.

**Proof.** Normalization by b is a nonzero scalar multiplication of the
evolutionary derivation, preserving precisely its local conservation
classes. GFID-8 proves both directions of the equivalence. The
normalized density condition from GFID-4 yields the exact derivative
f', and the only kernel of the ordinary derivative on polynomials is
the constant. Each formal scalar generator report in the declared
two-parameter family is a linear functional of (b,a). A single report
cannot identify two freely variable parameters: its nullspace has
dimension at least one and small rational displacements from any
b!=0 remain in the domain. Two independent specified rows recover
them, proving minimality within this exact scalar port contract. □

The replay checks the entire order-two common kernel using the earlier
complete representative basis, shows that a tiny cubic change leaves
only the two common mass/momentum classes while addition of a constant
preserves all classes, and recovers a field with b=3/2, a=-7/5 from two
reports. This is a precise target-relative complementary-memory/
observer-identification result; no assumption of arbitrary observer
invariance or physical clock-free dynamics is made.
