# Recognition Law Discovery Laboratory

A single offline entry point for the proof-carrying mathematical discovery
stages [IRDD](../invariant/THEOREM.md), [RERL](../rational/THEOREM.md),
[UARL](../uncertain/THEOREM.md), [LFRI](../field/THEOREM.md) and
[GFID](../integrability/THEOREM.md). The laboratory accepts **your own
exact mathematical source**, not only the named research fixtures.
It is an advisory engine, not a model that infers unrestricted laws of
nature from a finite dataset.

From the repository root:

```sh
python -B -m ai_trust_enablement.law_discovery.lab.cli --example ode
python -B -m ai_trust_enablement.law_discovery.lab.cli --example pde
python -B -m ai_trust_enablement.law_discovery.lab.cli --example generalized_kdv
python -B -m ai_trust_enablement.law_discovery.lab.cli --example uncertain_oscillator
python -B -m ai_trust_enablement.law_discovery.lab.cli my_source.json
python -B -m ai_trust_enablement.law_discovery.lab.replay
python -OB -m ai_trust_enablement.law_discovery.lab.replay
```

[Four concrete example source specifications](EXAMPLES.json) ·
[Exact dispatch replay certificate](CERTIFICATE.json).

## Four source profiles

Every profile is a JSON object with `schema: "recognition-law-lab/1"`
and one of the following `kind` values. Numbers that represent exact
rational coefficients or report bounds must be integers or rational
strings such as "1/3". Binary floats are not accepted. Unknown fields,
over-budget trials and malformed inputs refuse. No executable expression,
arbitrary import or online request is accepted.

| Profile | Inputs | Result |
|---|---|---|
| ode | dimension 1–4; field coefficient arrays; operation list; degree 0–6 | Field recovery, fixed-degree invariant/symmetry/balance exact kernels, rational wedge search with decomposability/denominator guards |
| pde | compact jet generator of weight at most 5, no constant; weight 2–12; operation list | Exact weighted PDE generator recovery and density/flux quotient in the selected trial |
| generalized_kdv | polynomial nonlinearity in u0, degree <=8; nonzero dispersion | Recover normalized nonlinearity, classify **all** local polynomial density classes through derivative order two |
| uncertain_oscillator | 3 rational parameter intervals; <=12 report slabs; degree 0–6 | Feasible vertices, exact common polynomial law kernel, parameter-dependent storage and uncertainty/refusal |

ODE field wire format: each component is a list of `[exponent_vector,
coefficient]` terms, e.g. `[[[1,0],"1"]]` is x. Operations may be
`field`, `invariant`, `symmetry`, `balance`, `rational`. A rational
operation also obeys the earlier wedge count budget. Balance accepts
optional `sink_degree` (0–3); consult IRDD for interpretation of sink
signs, not every balance is a positive dissipation law. The source field
degree ceiling is six; polynomial candidate dimensions are bounded.

PDE and generalized-KdV compact jet format: a term is
`[[[jet_index,exponent],...], coefficient]`, e.g.
`[[[0,1],[1,1]],"6"]` means 6u u_x. PDE operations are `field` and
`density`; optional `through:true` searches all weights up to the
specified ceiling. For generalized KdV, the declared source is
F(u)u_x-bu_xxx, where `nonlinearity` encodes F and optional
`dispersion` is b (defaults to 1). The classifier runs on F/b and
returns normalized fluxes; multiply each returned flux by b for the
original source. The density classes are unchanged by this nonzero
time scale.

The uncertain oscillator takes `box:[[klo,khi],[alo,ahi],[glo,ghi]]`
and `observations:[{"point":[x,y],"lo":"...","hi":"..."}]`.
A report bounds the negative second vector-field component
kx+ax³+gy. Empty compatible sets refuse law admission. Parameter
and observation caps are explicit, not claims of global scalability.

## Evidence and admission

- Default `mode:"declared_exact"` runs the declared mathematical source
  through exact synthetic point/jet reports and its separate exact
  coefficient-comparison service. This does not establish that the source
  describes a physical system.
- `mode:"raw_only"` disables exact proof admission for ODE/PDE/generalized
  KdV profiles. Raw-only output is provisional and no certified law is
  exported. It is a simulation of absence of proof access, not a port
  for real experimental datasets.
- The uncertainty profile requires declared interval evidence and does
  not accept raw-only mode.
- Each response binds a canonical input digest, a normalized/source
  identity, evidence mode and explicit no-release authority. Module
  proofs include their own source IDs (which can use their own
  schema-specific encoding), residuals and counterexamples. The replay
  fixes the whole resulting output digest for each example and verifies
  refusal and provisional paths.
- Existing mathematical theorems and frozen historical certificates are
  not changed by this dispatch layer. The new certificate is integration
  evidence, not a new mathematical theorem.

An [observation-first laboratory](../observed/README.md) now accepts
state/rate intervals and time snapshots without known source coefficients,
retains/excludes a declared source library and designs target-directed
probes. It includes an exploratory public-data pilot, not metrological
certification. Authenticated measurement/error contracts, broader source
families, independent empirical validation and physical hardware benchmarks
remain separate development tasks.
