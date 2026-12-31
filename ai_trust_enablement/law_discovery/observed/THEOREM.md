# Observation-constrained adaptive law recognition (OCAL-1–9)

31 December 2026 — extension of [IRDD](../invariant/THEOREM.md),
[UARL](../uncertain/THEOREM.md), [GFID](../integrability/THEOREM.md)
and the [Recognition Law Discovery Laboratory](../lab/README.md).
Unlike a declared exact-source comparison, this layer begins with
measured state/rate intervals and a library of possible polynomial
sources. It neither knows the true coefficients nor has a true-source
proof oracle. Exact mathematical deductions are conditional on the
explicit model library and observation contract. Exploratory error bands
are not certified metrology, and no physical law is certified.

The connection to adaptive recognition and complementary memory is
specific: the feasible source set retains information not resolved by
observations; the common law kernel recognizes only relations shared
by that whole outer set; an adaptive probe is selected by the exact
worst ambiguity of the desired target, not by raw response magnitude.
The framework foundations, dynamic Śūnya cut and previous proof
certificates are unchanged.

## OCAL-1. Sound observation-first outer constraints

A candidate autonomous polynomial field is

```
F_theta(x) = sum_j theta_j B_j(x),  theta in a bounded rational box P0.
```

The B_j are declared vector polynomials, but theta is unknown. Candidate
libraries may include several different such families. Assume a particular
true trajectory of a member of the library exists over the reported time
windows, and the measured intervals really contain its state or rate.
These are the model/data contract, not a universal foundational axiom.

For a point-rate report, let X bound the true state, and R_i bound
component i of its true rate. For each term let [l_j,u_j] enclose
B_{j,i}(X), using ordinary exact interval polynomial arithmetic.
Let m_j=(l_j+u_j)/2, r_j=(u_j-l_j)/2 and
A_j=max(|theta_j,lo|,|theta_j,hi|). Every true coefficient vector satisfies

```
R_i,lo - sum_j A_j r_j <= m dot theta
                            <= R_i,hi + sum_j A_j r_j.
```

**Proof.** Write the actual basis value as m_j+delta_j with
|delta_j|<=r_j. The unknown difference between the actual rate and
m dot theta is bounded by sum |theta_j|r_j. Applying the interval
triangle inequality proves the two inequalities. Every true member is
retained; uncertain predictor values have not been replaced silently
by their midpoints. □

This is a necessary condition, not generally sufficient. All arithmetic
is rational with exact interval endpoints. Box prior and model
library are explicit; a missing model cannot be certified by this rule.

## OCAL-2. Derivative-free observations and a proved time-tube

Suppose two observed state boxes X0,X1, at exact times t0,t1, enclose
the same trajectory, h=t1-t0>0. If a box H encloses the entire hidden
trajectory segment, integrating the vector field gives

```
(x(t1)-x(t0))/h = sum_j theta_j (1/h) integral B_j(x(t)) dt.
```

Each averaged basis value lies in the interval evaluation B_j(H).
The displacement divided by h lies in (X1-X0)/h componentwise.
Consequently OCAL-1 applies to averages instead of point derivatives.

**Proof of the tube options.**

1. In one-dimensional autonomous polynomial flow, every nonconstant
   trajectory is monotonic on a connected time interval. Indeed an
   equilibrium cannot be crossed or reached in finite interior time
   by a nonconstant solution: local Lipschitz uniqueness would make
   the trajectory equal to the equilibrium solution. Therefore the
   endpoint hull encloses the whole trajectory. Across a series of
   snapshot intervals, a reversal is impossible if both monotone
   orientations are ruled out. A nondecreasing choice is impossible
   if some earlier lower endpoint exceeds a later upper endpoint.
   The reverse inequality rules out nonincreasing choices. The
   replay records those pairs as an explicit contradiction.

2. In multiple dimensions, take a declared domain box D and interval
   bounds M_i on |F_theta,i| over D and all prior theta. If
   H=X0+product_i[-h M_i,h M_i] is strictly inside D, the trajectory
   cannot exit D before time t1: up to a hypothetical first exit it
   obeys the integral speed bound, hence remains in H, a contradiction.
   The polynomial field is locally Lipschitz and bounded on D, so
   the solution can be continued on the window for the initial state.
   Disjointness between H and X1 in any component proves that no
   compatible trajectory exists for that window.

When the multidimensional strict margin cannot be established, the
algorithm retains the previous outer set and explicitly records an
unprocessed tube; it does **not** exclude the family on that basis.
No unmeasured derivative or assumption that a trajectory remains
in a region is silently substituted. □

## OCAL-3. Second-order quadrature enclosure without estimated derivatives

For g(t)=F_theta,i(x(t)) along a solution, suppose |g''|<=M on the
whole window. Then

```
| (1/h) integral_0^h g(t) dt - (g(0)+g(h))/2 | <= M h^2/12.
```

**Proof.** Integrate twice by parts with w(t)=t(h-t):

```
(1/h) integral g - (g(0)+g(h))/2
 = -(1/(2h)) integral_0^h t(h-t) g''(t) dt.
```

The integral of the nonnegative weight is h^3/6, proving the bound.
The chain rule for polynomial autonomous dynamics gives

```
g'' = Hess(F_i)[F,F] + DF_i (DF F).
```

Exact interval arithmetic over H and the coefficient box encloses
this expression without needing hidden velocity or acceleration
reports. The endpoint trapezoid feature intervals are
(B_j(X0)+B_j(X1))/2. Apply OCAL-1 to those feature intervals and
add M h^2/12 to the error radius. Both this trapezoid slab and the
natural tube-integral slab are necessary; intersect them to retain
every true coefficient. □

This is mathematically different from fitting numerical finite differences
as exact derivative values. At coarse time resolution the enclosure can
be conservative. Its failure to exclude a model is not a fit proof.

## OCAL-4. Exact incremental polytope clipping, without an assumption of
full dimension

Let P be a bounded rational polytope represented by its exact vertices
V and all processed halfspaces. To intersect P with a new halfspace
a dot theta<=b, retain old vertices in the halfspace. Also intersect
the cutting hyperplane with every chord connecting a strictly inside
vertex to a strictly outside vertex. Among those candidates retain
the feasible points whose active constraint normals have full ambient
rank. The resulting set is precisely the vertex set of the intersection.

**Proof.** Any vertex of a bounded polytope has full ambient active
rank, even when the polytope has lower affine dimension. If the active
normals failed to span, a nonzero direction orthogonal to them could
be perturbed in both signs while keeping all finitely many strict
inequalities satisfied, contradicting extremality. Conversely full
active rank makes the point the unique solution of the active equations,
hence extreme. For a new vertex not already an old vertex, take the
minimal face of P whose relative interior contains it. If the point
is not on the new hyperplane, it cannot become a vertex. If the face
has dimension at least two, there exists a nonzero direction tangent
to its affine hull and to the cut, yielding a segment on the cut
through the point, contradicting extremality. Thus the face must be
an old edge, whose endpoints are old vertices. Its cut appears among
the crossing chords. Every generated point is feasible by convexity,
and the full-rank test removes intersections that are not vertices.
If no vertex is inside, convexity proves emptiness. □

Start from all corners of the coefficient box. Apply the two halfspaces
of each reported slab incrementally. This handles equality/singleton
sets and removes the earlier fixed active-set count cap for the
small-dimensional laboratory. There are explicit resource budgets:
coefficient dimension at most four, at most 1024 inequalities and
a vertex budget of 400 per clipping step; this is not a claim of
unbounded computational scalability. The certificate compares 128
incremental results against the older, independent exhaustive
active-set enumeration on small closed rational systems and checks
60 redundant slabs plus degeneracy and inconsistency.

## OCAL-5. Conditional model exclusion, held-out validation, and robust laws

For every candidate family M, construct its training outer set P_M
by the necessary constraints of OCAL-1–3. If it is empty, the family
is excluded under those declared data/box assumptions. If nonempty,
it is merely **not excluded**. An actual compatible trajectory witness
is a separate claim. Held-out constraints act on a copy of the training
set; a disjoint result excludes that family on the held-out evidence,
but does not silently refit the training set. A nonempty intersection
does not certify an actual trajectory, and an unprocessed window is
reported as unresolved.

For a fixed polynomial candidate law L(x), conservation under the
whole family means Lie_{F_theta} L=0 for every theta in P_M.
This expression is linear in theta. It is therefore enough to enforce
coefficientwise zero at all vertices of P_M; equivalently at one
vertex and a spanning set of vertex differences of its affine hull.
Stack the finite-degree polynomial residual coefficient matrices
and take their rational kernel. For a library, stack residuals of
every family not excluded by the training evidence.

**Proof.** Every feasible true theta is in the necessary outer set
by OCAL-1–3. Its vector field is a convex linear combination of the
vertex fields, so the Lie derivative vanishes if all vertex derivatives
vanish. Conversely every vertex belongs to the mathematical outer
set, thus a common law on that set must vanish at each. The spanning
affine-hull version follows by linearity. Stacking the equations
is exactly the intersection of the corresponding law kernels.
If there is no surviving outer set, no law is admitted. □

The resulting finite trial-space kernel is **complete for the outer
sets**, not for the unknown physical system or for arbitrary laws.
An outer set can be larger than the true compatible set, so the
procedure can refuse an actual true law; this is intentional. A
nonempty outer set also does not prove that the data contract is
satisfiable. Proofs of compatible trajectories use a different gate.

## OCAL-6. Off-trajectory blind directions: perfect trajectory observations
can leave global laws unidentified

For a polynomial vector field F and a trajectory x(t) lying entirely
in the algebraic zero set phi(x)=0, let

```
G(x)=F(x)+phi(x) Q(x)
```

for any polynomial vector Q. The trajectory x(t) is also an exact
trajectory of G. For the same initial state, uniqueness of polynomial
ODE solutions proves indistinguishability of the whole observed
trajectory (not just finite samples). Yet for a candidate invariant
L of F,

```
Lie_G L = phi(x) grad L dot Q.
```

The extra term need not vanish as a polynomial. Thus even a noiseless,
continuously observed trajectory can be insufficient to identify a
global conservation law without a family restriction or additional
off-trajectory observations. □

Concrete test: write S=x^2+y^2, F=(y,-x) and
G=F+beta(S-1)(x,y). Every beta produces the same unit-circle trajectory
from (1,0). But Lie_F S=0 and Lie_G S=2 beta (S-1) S. Therefore S is
not a global law for beta!=0, despite its exact value on the shared
trajectory. The certificate verifies two explicit analytic compatible
members, beta=0 and beta=1/10, in both training and held-out outer
sets. The rotation-only library member has the two-dimensional
degree-2 law space span(1,S); the off-orbit library member leaves only
constants. A radial-only negative control is excluded.

This is an exact realization of an observation-relative blind
direction. It does not postulate a new native curvature or
claim a solution of a separate arithmetic problem.

## OCAL-7. Exact target-directed minimax one-measurement design

Let P be a nonempty rational parameter outer polytope. The quantity
of interest is the affine target q dot theta (its offset does not
affect width). A proposed direct scalar linear report has row r and
additive error |e|<=epsilon. For a future received value s the surviving
set is P_s={theta in P: |r dot theta-s|<=epsilon}.

The worst remaining target width, over every possible report, is
exactly

```
max { q dot (theta-theta') :
       theta,theta' in P, |r dot (theta-theta')|<=2 epsilon }.
```

**Proof.** Any two members of the same report slab have measurement
difference at most 2 epsilon by the triangle inequality. Conversely
if that difference is at most 2 epsilon, their two possible-report
intervals overlap; the midpoint of the two predicted reports is
a common feasible observation. Thus the pairs in the maximum are
exactly the pairs that can survive together for some observation.
Compactness ensures the maximum exists. □

The two-dimensional image
(r dot (theta-theta'), q dot (theta-theta')) is the convex hull of
the images of all vertex pairs of P: P x P is the convex hull of
all vertex pairs and affine images preserve convex combinations.
Intersect this planar hull with the slab |horizontal|<=2 epsilon;
the maximum vertical ordinate is the required exact width. Hull
construction and line intersections are rational. Interpolation of
the endpoint vertex-pair witnesses produces an explicit maximizing
pair and a report consistent with both. The independent baseline in
the certificate directly optimizes in the four-dimensional product
parameter polytope for four probe cases and verifies identical results.

Select the probe with smallest such width among the declared finite
probe bank. This is an exact one-step minimax guarantee over the
**outer set**, not an empirical assertion that a physically realizable
experiment reaches it. It is not a theorem of multistep optimality.

Example: the off-orbit coefficient beta remains in [-1/10,1/10].
On-circle direct rate observations carry zero beta response, leaving
target width 1/5. At (2,0), the first component is exactly 6 beta.
With bounded rate noise 1/100, the worst remaining beta width is
1/300, a reduction factor of 60 in this interval width, not in energy
or runtime. The procedure selects this off-trajectory measurement.
A second controlled example distinguishes largest raw response width
from smallest worst remaining target width; the direct target probe
wins even when an irrelevant channel has gain 100. Its positive-width
noise floor is certified, not rounded to exact identification.

## OCAL-8. Separate validated compatible witnesses

For the scalar affine source x'=a+b x and initial state x0, the exact
trajectory is x0+a t if b=0; otherwise

```
x(t) = exp(b t)(x0+a/b)-a/b.
```

**Proof.** Direct differentiation verifies the equation and the
initial condition, and local Lipschitz uniqueness identifies the
solution. For z>=0, the finite exponential Taylor sum is a lower
bound, and if z/(N+2)<1 its omitted positive tail is at most the
first omitted term divided by 1-z/(N+2), since all subsequent
term ratios are no larger. For negative z invert the positive
enclosure. Rational interval multiplication (including sign changes)
and outward rounding give a valid position enclosure. □

If every such enclosure is contained in its observed interval, the
fixed parameter/initial-state proposal is an explicit compatible
trajectory witness. If the enclosure is disjoint, that proposal
fails. If it overlaps without containment, the result is unresolved.
A failed proposal is not exclusion of a whole family. Candidate
proposals are fit to the training data only, and evaluated independently
on the held-out intervals.

A fixed grid search is only a proposal heuristic, not an exhaustive
optimality certificate for all affine fields. Source identification
and physical validation remain distinct.

## OCAL-9. Public-measurement pilot with exact conditional rejection thresholds

Source: NIST/ITL Statistical Reference Datasets (StRD), BoxBOD,
six observed biochemical oxygen-demand measurements in mg/L versus
incubation day:

- Dataset: https://www.itl.nist.gov/div898/strd/nls/data/boxbod.shtml
- Data: https://www.itl.nist.gov/div898/strd/nls/data/LINKS/DATA/BoxBOD.dat
- Metadata: https://www.itl.nist.gov/div898/strd/nls/data/LINKS/i-boxbod.shtml

[BOXBOD.csv](BOXBOD.csv) transcribes the six numerical observations.
NIST describes an exponential regression model and published
nonlinear least-squares results. It does not supply the per-point
hard error bands used here or establish that these incubation data
are repeated observations of one autonomous trajectory. We explicitly
use that as a hypothetical model; the intervals of radius 0,5,10,20,30
mg/L and parameter boxes are exploratory sensitivity choices, not
NIST-certified measurement uncertainties. The training days are
1,2,3,5; days 7,10 are held out. Day 5 is the common boundary anchor,
so this is not independent external replication.

For the constant-rate source x'=a, a compatible trajectory must
have x(t)=x1+a(t-1). Let e be a uniform absolute error half-width.
The exact minimum feasible e under the specified prior is 10 mg/L
for training and 139/9 mg/L (approximately 15.44) for all six
observations.

**Proof.** For any affine-in-time trajectory and any three ordered
times, the central predicted value is a convex combination of the
endpoints. If all predictions differ from observations by at most e,
the deviation of the observed middle point from the line through
the observed endpoints has magnitude at most 2e. At training days
1,2,3 the deviation is |149-(109+149)/2|=20, so e>=10.
The line with initial state 119 at day 1 and slope 20 has training
errors at most 10, attaining the lower bound. For all data use
days 1,5,10:

```
e >= |191 - (5*109+4*224)/9|/2 = 139/9.
```

The line with initial state 1120/9 at day 1 and slope 115/9
has errors at most 139/9 at every published observation. Both
witnesses satisfy the priors. Hence the lower bounds are attained.
The independent exact incremental-polytope optimization in the
certificate verifies both minima and their witnesses. □

Thus at radius 10 the constant model passes the training feasibility
test but is excluded by held-out data; at radius 20 its all-data
compatible trajectory actually exists. At radius 0 the affine
feedback candidate x'=a+b x is excluded by necessary constraints;
with radius 5 and above the candidate is not excluded by those tests.
The quadratic library member is not ruled out even at radius 0,
which does NOT prove it has an actual compatible trajectory.
See the full sensitivity table in the certificate.

At the hypothetical radius 20, a separate training-only fixed grid
proposal (a=50,b=-1/5,x1=109) passes **all** the training and held-out
bands by the exact analytic enclosures of OCAL-8. The grid uses
a=0,10,...,250 and b=0,-1/10,...,-1; it minimizes the sum of
squared midpoint-enclosure residuals on the training states, with
the first observed midpoint fixed. No held-out values are supplied
to the proposal step. Two matched conventional least-squares
baselines fit secant rates to left-endpoint or average-endpoint
state on the same training intervals; both fail at least one
held-out band. The grid is itself a conventional proposal/search
baseline, not a claim of superiority over optimized nonlinear
regression. The exact contribution here is the sound exclusion,
minimum-band proof, explicit compatible trajectory, uncertainty
sensitivity and held-out evidence boundary.

Since the constant-rate model and the affine feedback model both
have valid witnesses under the hypothetical radius 20, even the
chosen small model library is not uniquely identified in that
scenario. This is an empirical pilot, not a new physical law or
experimental validation of Recognition foundations.

## Reproducibility and limits

The [certificate](CERTIFICATE.json) binds every implementation/input file,
complete controlled audit-output hashes, exact vertices, explicit
maximizing measurement witnesses, primal/dual-style interpolation
threshold witnesses, and the real-data sensitivity/proposal cases.
Normal and optimized Python replay the same bytes.

- The basis-library shape and coefficient/domain priors are specified.
- Exact snapshot times and interval endpoints are inputs; uncertain
  time stamps, hidden state coordinates, nonautonomous forcing,
  unknown observation calibration and stochastic inference are not
  supported by this proof layer.
- The model-selection result is an outer-set exclusion/retention
  statement, not a probability or model-validity estimate.
- Analytic synthetic cases establish correctness controls. The public
  pilot has no hard-calibrated measurement bounds.
- Raw datasets cannot identify unrestricted laws from finitely many
  samples; OCAL-6 demonstrates a stronger trajectory-level ambiguity.
- No physical joule count, hardware gain, external decision or
  deployment authority is inferred from these mathematics.
