# Rational exterior recognition laws (RERL)

[Exact mathematics and scope](THEOREM.md) · [Replay certificate](CERTIFICATE.json)

A rational conservation law may exist even if neither numerator nor denominator is conserved separately. Adaptively discover the linear exterior kernel, test its candidate bivectors for exact rank-two decomposability, and admit a ratio only with a coefficientwise zero Lie residual and explicit nonzero denominator guard. Integer/rational arithmetic only.

The exact source-class results classify the complete rational invariant fields of radial flows, Newtonian polynomial potentials, the three-variable coupled flow and the damped hardening oscillator. The implementation searches kernel **basis vectors**, not every nonlinear combination; its output is not an exhaustive rational-function search. A nondecomposable zero-wedge counterexample, source mutation, raw-only refusal and reciprocal chart controls are included.

From the repository root:

```sh
python -m ai_trust_enablement.law_discovery.rational.cli --fixture scaled_radial --degree 3
python -m ai_trust_enablement.law_discovery.rational.replay
python -O -m ai_trust_enablement.law_discovery.rational.replay
```

These are declared mathematical source fixtures, not empirical discoveries or authorization to act.
