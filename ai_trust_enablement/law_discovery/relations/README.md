# Source-free observed relation discovery

The observer supplies grouped coordinate records, not a governing equation. Exact rational sample kernels distinguish apparent stationarity from sample blindness; a quotient describes between-trace observable signatures. A second, interval-valued mode can exclude whole declared polynomial coefficient libraries under stated hard bounds. Neither mode automatically certifies a physical law.

- [ORQ-1–8 proofs](THEOREM.md)
- [Exact replay certificate](CERTIFICATE.json)
- [Runnable input examples](EXAMPLES.json)

From the repository root:

```bash
python -B -m ai_trust_enablement.law_discovery.relations.replay
python -OB -m ai_trust_enablement.law_discovery.relations.replay
python -B -m ai_trust_enablement.law_discovery.relations.cli --example circles
python -B -m ai_trust_enablement.law_discovery.relations.cli --example lift
python -B -m ai_trust_enablement.law_discovery.relations.cli --example noise
python -B -m ai_trust_enablement.law_discovery.relations.cli --example exact_boxes
python -B -m ai_trust_enablement.law_discovery.relations.cli --example boxbod
python -B -m ai_trust_enablement.law_discovery.relations.cli your_data.json
```

JSON modes: `exact_points` (rational coordinate records, integer degree 0–5, optional heldout existing trace labels), or `interval_boxes` (rational endpoint pairs, 1–4 named nonconstant monomials by exponent vector, optional fixed candidate polynomial wire). Binary floats are refused; use integer or rational-number strings. A truthful provenance label is required, but not independently authenticated. Explicit trial and record budgets apply.

The circle example separates two observed levels rather than treating a single-circle interpolant as a discovery. The heldout example recovers a blind correction after the original representative fails, and then rejects the entire class after a further sample. The NIST data example is an interpolation control, not a new biochemical law. The [observation-first source audit](../observed/) provides complementary model-family and intervention gates.
