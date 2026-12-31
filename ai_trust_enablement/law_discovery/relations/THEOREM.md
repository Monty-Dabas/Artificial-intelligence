# Observational Recognition Quotient (ORQ-1–8)

**Scope:** finite grouped observations, rational polynomial trial spaces and interval arithmetic. This is an application-level extension, not a new foundational axiom or a redefinition of Śūnya. The existing differential/invariant law identities and OCAL proofs are unchanged. A source-free search discovers *candidate observed stationarity*, not a governing physical law; trajectory labels, coordinate choices, degree/library, and error bounds are input conditions, not inferred truths. No empirical error bars are invented.

## ORQ-1 — Stationary sample kernel

Let V be the space of polynomials in n coordinates of total degree at most d with rational coefficients, in the declared monomial basis, including 1. Each trace i is a nonempty finite list of points x_ij. Let e(x) be its monomial evaluation row. Define E by stacking all e(x_ij), D by stacking e(x_ij)-e(x_i0), and A by stacking e(x_i0)-e(x_00) for all i>0. Then K=ker D consists exactly of polynomials taking one constant value on each trace. B=ker E consists of polynomials vanishing on every observed point; B⊂K. Proof: each matrix row is precisely the displayed linear evaluation constraint. Conversely, each such constraint is satisfied by a polynomial stationary on the indicated points. B is the degree-truncated part of the vanishing ideal, not an ideal closed under multiplication inside V.

## ORQ-2 — Recognition modulo sample blindness and constants

Let C=span(1). B∩C=0 because at least one sample exists. The signature map A restricted to K has kernel B+C: if all trace anchor values are equal and all within-trace differences vanish, the polynomial has one common value c on every sample, so p-c belongs to B. Conversely each element of B+C has zero signature. Consequently

    K/(B+C) ≅ A(K),       dim = dim K − dim B − 1 = rank E − rank D − 1.

Choose independent columns of the signatures of any basis of K. Their associated polynomials are independent representatives of this quotient. This construction removes exactly the sample blindness and global constants, not all off-sample ambiguity. A zero quotient on a single trace is inevitable: stationarity on that trace alone cannot produce a nontrivial trace-separating signature. It is not evidence that a genuine invariant is absent. A positive quotient means distinct observed trace values, not a universal conservation theorem.

## ORQ-3 — Finite data cannot establish unrestricted extrapolation

For any finite nonempty rational point set S, the nonzero polynomial H(x)=∏_{s∈S} Σ_j (x_j−s_j)² vanishes on all S and is strictly positive at any real point not in S. Thus any candidate p and p+H have identical evaluations on S but differ elsewhere. The degree may exceed the declared trial library; the conclusion concerns unrestricted extrapolation, not within-library uniqueness. With exact observations even on an entire trajectory, the OCAL-6 off-trajectory construction gives different polynomial fields with identical observed trajectory but different global conservation laws. The source-free quotient cannot resolve this ambiguity. A single-circle trace has candidate 1 and x²+y², but x²+y²−1 vanishes on its samples. Two circles of distinct observed radii yield a nonzero signature; exact replay uses rational points, with stationary dimension 2, blind dimension 0 and quotient dimension 1. This latter result is a finite-degree sample statement.

## ORQ-4 — Adaptive recognition rank update

For a new point of an existing trace, append d=e(x_new)−e(x_i0) to D and e(x_new) to E. The first row reduces dim K by k∈{0,1}, where k=1 iff that row is nonzero on K. On B, e(x_new) equals d, since e(x_i0) vanishes there. It reduces dim B by b∈{0,1}, where b=1 iff nonzero on B; B⊂K implies b≤k. Hence Δdim Q=−k+b. A point may remove only blindness (k=b=1, quotient rank unchanged) or eliminate a trace-separating direction (k=1,b=0); it cannot create a new separating rank on the same trace. For the first point of a new trace, no D row is added, while E gains one row and B loses b dimensions, so Δdim Q=b. This identifies distinct measurement roles using exact rank, without assuming a dynamical field or selecting a preferred equation.

## ORQ-5 — Held-out class lift, not merely representative scoring

Let J be the joint stationary kernel after adding withheld points to existing labeled traces. J⊂K. For a training class [p], an observationally stationary lift exists iff Ap∈A(J), since equality of A signatures on K is precisely equivalence modulo B+C. Solve the rational linear system A restricted to a basis of J against Ap. A solution yields an explicit z∈J lifting [p]; an inconsistent system excludes that class in the declared trial. The dimension of the surviving training quotient is rank A(J). This is stronger and different from merely checking the originally returned representative. Example: training anchors a=(0,0), b=(1,0), trial {1,x,y}; x is a representative and y is blind. Holdout a=(1,1), b=(2,1) rejects x itself but x−y lifts the same class. Adding another point a=(0,1) excludes the class entirely in this degree-one trial. Training rows are retained. The output includes both representative and class status; rank describes the full surviving subspace even if individual basis representatives fail. Holdout remains retrospective unless separately prospectively registered.

## ORQ-6 — Normalized interval outer charts

For actual coordinates inside hard input boxes, evaluate each nonconstant declared monomial m_j by rational interval arithmetic. For each pair of points from the same trace, the difference m_j(b)−m_j(a) is in [l_j,u_j], with midpoint t_j and radius r_j. For a nonconstant stationary polynomial, discard its constant coefficient, divide the rest by their maximum absolute value, and if needed negate them; there exists a pivot i with normalized c_i=1 and |c_j|≤1 for all j. Actual stationarity gives Σ_j c_j (m_j(b)−m_j(a))=0. Therefore

    |Σ_j c_j t_j| ≤ Σ_j |c_j| r_j ≤ Σ_j r_j.

Intersect each of the finitely many pivot coefficient boxes with these exact slabs (the existing OCAL rational polytope engine). Every possible nonconstant stationary coefficient vector admits one of these charts. If all are empty, no such stationary polynomial exists in the declared monomial span under the hard input intervals. Nonempty charts are necessary outer candidates only: interval dependency and shared-state constraints can make them loose. The argument requires true hard boxes for physical exclusion, not guessed confidence intervals. Implementation limits the chart to four nonconstant monomials, with explicit sample/pair budgets.

## ORQ-7 — Fixed polynomial exclusion and distinction from exactness

For each record box X_ij and fixed polynomial p, interval evaluation yields an enclosing range R_ij. A stationary trace would require one value belonging to every R_ij. Empty intersection excludes p on that trace, conditional on correct hard boxes. If every R_ij is the same singleton, p takes that value for every possible state in all the supplied boxes. Otherwise a nonempty intersection is merely non-exclusion, not existence or proof. No one of these cases proves time-continuous or global stationarity. The noisy synthetic linear control has all normalized charts empty; exact circle point boxes retain the normalized x²+y² direction.

## ORQ-8 — Public observation interpolation negative control

The six NIST StRD BoxBOD published pairs used by OCAL are treated here as exact *file records*, not experimentally exact quantities, nor authenticated observations of one autonomous trajectory. Using (day, recorded BOD) as two coordinates, degree 3 gives ten monomials. For the four training records (days 1,2,3,5), the exact evaluation rank is four; the within-record difference rank is three. Thus dim K=7, dim B=6, dim Q=0. All six records give ranks six and five, so dim K=5, dim B=4, dim Q=0. Exact replay checks these ranks and candidate bases independently. Many polynomial interpolants survive by construction; none constitutes a source-free universal biochemical law. No new sample, causal mechanism or hard metrological uncertainty is claimed.

## Replay and evidence boundaries

Run normal and optimized Python replay; both byte-match CERTIFICATE.json. The replay checks 128 grouped trial configurations against independent rational row elimination, rank updates for appended samples and new traces, explicit heldout lift and its exclusion, finite interpolant failure, interval positive/negative controls, and the NIST record control. This is an exact algebraic certificate for the scoped statements, not independent metrology, exhaustive unbounded search, evidence of energy savings, or release authority. To turn a candidate into a law, independently justify a source class and hard uncertainty model, perform held-out interventions, and pass the existing source-level proof and counterexample gates.
