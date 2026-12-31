# Adaptive Differential Recognition Laws (ADRL-1–8)

31 December 2026. Additive extension of [ODRL](../open_depth/THEOREM.md),
merged AI PR #31 (main 0ab230b8ca2d574d39b32c522a78e5725e525fee).
The prior finite and open-depth certificates are untouched. The source is
now an infinite-dimensional space of observables and nonlinear vector
fields, rather than only polynomial maps on a scalar state.

## Source and mathematical lineage

Use merged [SREX](https://github.com/Monty-Dabas/Publications/blob/a088ae6a1ddb17be641094da145690db222c83dd/papers/shunya-relational-exactness/THEOREM.md)
(invertible recognition transport), [SDRE](https://github.com/Monty-Dabas/Publications/blob/14470bf6d62618593c3d281934dd664cb2a2c000/papers/shunya-dynamic-relational-exactness/THEOREM.md)
(source-faithful complete records), and the already integrated ODRL
(proof/contrast split). The newest Publications PRs
[#439 SNRA](https://github.com/Monty-Dabas/Publications/pull/439),
[#440 SRAE](https://github.com/Monty-Dabas/Publications/pull/440), and
[#441 SCAR](https://github.com/Monty-Dabas/Publications/pull/441) were
inspected as unmerged drafts. SCAR freezes the dynamic cut and derives
complementary comparison acts; local silence need not eliminate the
unbounded residue. This motivates the signed contrast and refinement
below. None of the prime–Gamma contour or RH-specific claims is used as
a premise of this application. No change to the frozen cut definition,
no new axiomatic postulate, and no arbitrary physical law is assumed.

## ADRL-1. An infinite-dimensional source and recognition acts

Let D=d/dx and X be multiplication by x on Q[x]. A declared opaque
port is a finite sum T=sum_(i,j) a_ij X^i D^j with integer coefficients.
The source is explicitly represented by a finite coefficient contract;
the learner receives a raw oracle that applies ports to chosen monomial
inputs, plus an optional independently computed proof/contrast service.
Chronological words w=a1...ak mean T_w=T_ak ... T_a1; the empty word is I.
The fixture (SOURCE.json) uses ports a=D, b=X, c=X²D, d=X³D.

The raw observable is the full polynomial T_w x^n, retaining every signed
coefficient. A recognition act comparing a linear combination of paths is
R_n(lambda)=sum_w lambda_w T_w x^n. Its reversal changes sign and it is
additive in lambda. These are derived from linear operator evaluation;
a zero response on one monomial is not a zero operator.
The carrier Q[x] is infinite-dimensional (monomials are independent);
the source operator algebra is also infinite-dimensional, since X^k
are independent by acting on 1. No finite state or global differential
order bound or closure of the full operator algebra is assumed.

## ADRL-2. Exact noncommutative proof system

For j,k nonnegative integers the iterated Leibniz rule gives

    D^j X^k = sum_(r=0..min(j,k)) binom(j,r) (k)_r X^(k-r) D^(j-r),

with (k)_r=k(k-1)...(k-r+1). The formula follows by the product rule,
induction on j and Pascal's identity. Thus multiplication of normal
forms X^i D^j is exactly the finite convolution

    (X^i D^j)(X^k D^l)
      = sum_r binom(j,r) (k)_r X^(i+k-r)D^(j+l-r).

The separate checker constructs the normal form of any candidate
word by induction on word length. Raw monomial application, in
contrast, performs elementary differentiation/multiplication on a
polynomial at each port. For a linear relation, add the normal forms
with the discovered rational coefficients. A zero coefficient vector
proves operator equality on Q[x], and on every smooth function on
any real open interval, because Leibniz holds there as well. All
compositions with arbitrary finite surrounding words preserve an
exact equality by linearity. No extrapolation from numerical samples
is needed. The executable has input and resource ceilings and refuses
outside them; the mathematical statement concerns finite-order
operators of arbitrary finite order.

## ADRL-3. A finite separating record for each candidate, not a fixed bound

Let A=sum_(j=0..J) p_j(x)D^j be any finite polynomial differential
operator. If A annihilates x^0,...,x^J, then p_0=0 from A1=0.
Inductively if p_0,...,p_(k-1)=0, applying to x^k kills all
higher derivatives and gives A x^k=k! p_k(x)=0. Thus every p_j=0.
Conversely zero coefficients annihilate every monomial. This proves
faithfulness and gives a constructive complementary witness: if the
normal form is nonzero, at least one monomial of degree at most J
has a nonzero full response. The witness degree is selected by the
checker and its signed raw response is then acquired independently.

No degree J is imposed on the unknown global algebra. A varying
finite candidate has its own finite J. In particular D^(N+1) kills
every test x^0,...,x^N yet is nonzero on x^(N+1), whatever N.
This is the exact differential counterpart of the finite-resolution
silence obstruction; replacing the retained comparison with a single
zero observation deletes the distinguishing record. It also proves
that finite raw monomial tests alone, with no verified order bound
or certificate, cannot infer a universal operator law.

## ADRL-4. Adaptive discovery of linear law kernels

Fix a finite bank W of words. On each acquired monomial, collect
all polynomial coordinates of the signed output (not a scalar
summary). These form a rational matrix E whose columns are words.
The raw learner computes a basis of ker E by incremental exact
column elimination with no source coefficients or targeted
commutator equations. Every true operator relation belongs to
ker E. Check each raw kernel basis element with ADRL-2. If a
nonzero operator appears, acquire a witness monomial from ADRL-3.
The raw matrix gains a row functional that is nonzero on the old
kernel, so rank increases strictly. Retain prior observations.
Repeat; refuse if the purported contrast is not confirmed.

At termination every basis element of ker E is a true identity,
hence all of ker E is the true linear relation space for W.
Any vectors outside ker E already have a raw counterexample.
This proves exact completeness for the enumerated bank; no
claim of discovering every relation among arbitrary-length
words in finite time. Rank can increase at most |W| times,
and no more than J_max+1 distinct separating monomial degrees
are required, where J_max is derived from this bank's operators.
The proof service is trusted for the declared exact source, not
a source-free law oracle. Without it, every apparent relation
is explicitly PROVISIONAL.

The direct symbolic normal-form rank is a matched conventional
reference. It need not query raw observations at all if the source
contract is provided. Report counts do not establish runtime or
energy advantage over that reference.

## ADRL-5. Discovery of differential identities, not just word equalities

No candidate laws are hard-coded in the learner. The raw kernel
automatically yields, for example, ba-ab-I=0 (i.e. DX-XD=I),
ca-ac-2ab=0, da-ad-3c=0, and cb-d=0.
For this fixture, X^2D=c and X^3D=d. These are classical
differential identities discovered afresh by the program,
not new claims of previously unknown Weyl algebra laws.
An exact vector-space relation basis gives every linear
identity among the finite bank by linear combination.
The earlier ODRL word equality is a special pairwise case.

## ADRL-6. Inventing new generators through exact act differences

For vector fields V_p=x^p D and V_q=x^q D, apply the product
rule to an arbitrary smooth f:

    V_p V_q f = q x^(p+q-1) f' + x^(p+q) f''
    V_q V_p f = p x^(p+q-1) f' + x^(p+q) f''
    [V_p,V_q] = (q-p) V_(p+q-1).

The highest derivative cancels, but the signed first-order
difference remains. Enumerating all unordered port-pair
commutators from the source yields [c,d]=x^4 D, a generator
not in the input alphabet, as well as other first-order
commutators. The checker verifies their exact normal forms.

For n>=3, [V_2,V_n]=(n-2)V_(n+1). Since V_3 is supplied,
divide by the known nonzero integer n-2 and induct to generate
every V_n, n>=3. Applying a linear combination of these to x
gives a combination of distinct monomials x^n, so they are
independent. Hence the Lie closure is infinite-dimensional.
The certificate constructs ten successive bracket-generated
fields through V_13, but the induction, not that finite check,
proves arbitrary finite depth. There is no claim of novel
unknown physics or noncommutative algebra.

## ADRL-7. Nonlinear ODE dynamics from a discovered generator

For the new V_4 and original V_2,V_3, let x'(t)=x(t)^p,
x(0)=x0. For any smooth observable f, the chain rule gives
d f(x(t))/dt=V_p f evaluated at x(t); by induction the kth
derivative at 0 is V_p^k f(x0). For f(x)=x the exact coefficient is

    [t^k] x(t) = (1/k!) product_(r=0..k-1)(1+r(p-1))
                         x0^(1+k(p-1)).

The formula follows because V_p x^m=m x^(m+p-1).
For p>=2 the explicit local solution is

    x(t)=x0 (1-(p-1)t x0^(p-1))^(-1/(p-1))

on the real branch near t=0 with positive parenthesis; for
x0=0 use the constant zero. Direct differentiation verifies
the differential equation and initial condition; the polynomial
vector field is locally Lipschitz, giving local uniqueness.
There is no global-in-time or PDE existence claim. This closed
form is derived for these monomial vector fields, not arbitrary
nonlinear ODEs.

The replay generates nine exact Taylor coefficients for each p
and each x0 in {-2,0,1,2}, comparing operator action with the
independently implemented recurrence [t^(k+1)]x=[t^k]x^p/(k+1).
The entire solution identity rests on the analytic derivation,
not a finite Taylor fit. This connects algebraic generator
discovery to a specific nonlinear dynamics law.

## ADRL-8. Replay, mutation, and scope

The 85-word bank (depth 3) yields rank 30 and 55 independent
linear identities, four adaptive monomial anchors.
The 341-word bank (depth 4) yields rank 50 and 291 independent
linear identities, five anchors, 1,705 raw bank queries plus
four explicit contrast rechecks, and 356 proof calls.
The matched direct symbolic kernel agrees exactly; 2,037
independent raw arithmetic law checks supplement the proofs.
The larger full bank is committed by a SHA-256 digest and
reconstructed on demand. The exact source and implementation
hashes bind the certificate. A changed source adding X to c
invalidates 49 primary identities; each has a new exact nonzero
normal form. The original and changed source hashes differ.
Negative controls include raw-only refusal, fake raw source
refusal, and the silent delayed derivative.

Run from repository root:

    python -B -m ai_trust_enablement.law_discovery.differential.replay
    python -OB -m ai_trust_enablement.law_discovery.differential.replay

For another declared source, use --source before the CLI subcommand.
Examples:

    python -B -m ai_trust_enablement.law_discovery.differential.cli discover --depth 4
    python -B -m ai_trust_enablement.law_discovery.differential.cli prove '[["ba","1"],["ab","-1"],["","-1"]]'
    python -B -m ai_trust_enablement.law_discovery.differential.cli discover --depth 2 --raw-only

The new layer is an offline diagnostic; no release authorization,
physical-data inference, PDE solution, general arbitrary-source
law discovery, or physical energy measurement is asserted.
