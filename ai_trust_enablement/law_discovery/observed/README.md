# Observation-first Recognition Law Discovery Laboratory

[OCAL-1–9 exact proofs](THEOREM.md) · [Python certificate](CERTIFICATE.json)
· [Example profiles](EXAMPLES.json) · [NIST observed pilot data](BOXBOD.csv)

Discover which declared polynomial source families are ruled out by
measured state/rate intervals, derive laws shared by every source in
the retained **outer set**, and select the next measurement to target
the remaining ambiguity. The true equation is not supplied to the learner.
The source library and priors are explicit; no universal black-box
physical-law guarantee is made.

```sh
python -B -m ai_trust_enablement.law_discovery.observed.cli --example constant
python -B -m ai_trust_enablement.law_discovery.observed.cli --example rotation
python -B -m ai_trust_enablement.law_discovery.observed.cli --example boxbod
python -B -m ai_trust_enablement.law_discovery.observed.cli your_observations.json
python -B -m ai_trust_enablement.law_discovery.observed.replay
python -OB -m ai_trust_enablement.law_discovery.observed.replay
```

## Input contract

Strict JSON schema `recognition-observation-lab/1`. All measurements,
interval bounds and coefficients are integers or exact rational strings.
Binary floating values are refused. No executable input.

- `dimension`: 1–3 observed state coordinates.
- `contract`: `kind` is `exploratory` or `declared_hard_bounds`;
  provide provenance, explanatory notes, and unit labels ordered as
  [time, state1, ...]. Even declared hard bounds are not authenticated
  by this tool; results remain conditional.
- `domain`: rational state intervals; multidimensional trajectory
  windows need a proved strict exit-time tube margin.
- `models`: up to 12 models, each with an ID, 1–4 vector-polynomial
  basis fields and a corresponding coefficient box. Polynomials use
  the existing IRDD wire format [exponent_vector, rational_coefficient].
  The degree ceiling for each basis polynomial is 4. Zero polynomial
  is an empty list. A fixed source term may use coefficient box [1,1].
- `traces`: ID, partition (`train` or `heldout`), and time-ordered
  samples of `{"t":"1/2","state":[["lo","hi"],...]}`. Exact times,
  full state and common autonomous source per trace are required.
  A shared anchor is permitted; the heldout rows never modify the
  training set or candidate-proposal coefficients.
- Optional `rate_reports`: ID, partition, state interval box, rate
  interval box. State uncertainty participates in the constraints.
- Optional `law_degree` (0–4): fixed common polynomial laws.
- Optional `design`: model ID, linear target parameter row, and finite
  probe bank of ID, exact state, component (zero-based), and nonnegative
  rate noise radius. Choose one future direct scalar measurement by
  exact worst-case remaining target width. This is a hypothetical
  experiment design, not an executed experiment.

There is a 100 sample/rate-report budget, 1024 halfspace budget and
bounded parameter/vertex count. Unsupported or insufficient tube
information refuses or remains unresolved, not treated as falsification.
The engine provides exact necessary-condition sets, not exact nonlinear
trajectory feasibility in general.

## Results from the public pilot

NIST publishes six BoxBOD observations (incubation days 1,2,3,5,7,10).
The empirical use here is **exploratory**: no NIST hard uncertainty
bounds were reported; assuming a single autonomous trajectory is part
of the hypothetical model. The exact minimum error half-width needed by
a constant-rate trajectory is 10 mg/L on the training subset and
139/9 mg/L on all six data points. Thus the hypothetical 10 mg/L band
rules out the constant model on held-out data. At 20 mg/L both a
constant-rate trajectory and a specific training-only affine feedback
trajectory are compatible. No physical law is uniquely identified.

[Original NIST source](https://www.itl.nist.gov/div898/strd/nls/data/LINKS/DATA/BoxBOD.dat)
· [NIST dataset metadata](https://www.itl.nist.gov/div898/strd/nls/data/boxbod.shtml).

## Meaning of certificates

- Exact proof/exclusion is conditional on the specified family and
  observation bounds. `OUTER_NONEMPTY` is not a trajectory-existence
  certificate. A validated analytic trajectory witness is separately labeled.
- The robust common-law kernel is exact on the declared outer source set.
  Other true laws may remain unidentified.
- Model ambiguity can persist even for an exactly observed continuous
  trajectory; the off-orbit control proves this with two explicit
  fields sharing the entire unit-circle trajectory.
- Exact interval uncertainty and the minimax probe witness are not
  measurement authentication, physical energy estimates or deployment
  authorization.
- Existing declared-source laboratory modules and frozen certificates
  are preserved. This is a new observation-facing entry point.

For candidate discovery when no source library has yet been supplied, see [ORQ-1–8: source-free observed relations](../relations/README.md). Its sample-only quotient is complementary to, not a substitute for, the source and uncertainty gates above.
