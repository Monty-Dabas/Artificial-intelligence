# IRDD – invariant recognition and dynamics discovery

[Exact proofs](THEOREM.md) · [Certificate](CERTIFICATE.json) · [Fixture bank](SOURCES.json).

This source-bound offline tool discovers governing polynomial fields, conserved
polynomial functions, commuting polynomial symmetry fields and storage/sink
balances by adaptive exact recognition. It does not claim to identify an
arbitrary external physical source or infer a law from noisy finite samples.
The written results prove all-degree ring/module statements for specified
mathematical source families; finite Python trials independently verify them.

From the AI repository root:

    python -B -m ai_trust_enablement.law_discovery.invariant.replay
    python -OB -m ai_trust_enablement.law_discovery.invariant.replay
    python -B -m ai_trust_enablement.law_discovery.invariant.cli field
    python -B -m ai_trust_enablement.law_discovery.invariant.cli discover --degree 8
    python -B -m ai_trust_enablement.law_discovery.invariant.cli discover --kind symmetry --degree 7
    python -B -m ai_trust_enablement.law_discovery.invariant.cli --fixture damped_oscillator discover --kind balance --degree 4 --sink-degree 2
    python -B -m ai_trust_enablement.law_discovery.invariant.cli --fixture coupled_nambu discover --degree 6
    python -B -m ai_trust_enablement.law_discovery.invariant.cli discover --raw-only

The CLI prints full proofs and retained contrasts. Other named fixtures:
harmonic_control, sextic_hardening, general_nambu. A declared exact JSON
source may be supplied through --source before the subcommand. It uses
schema exact-polynomial-vector-field/1, dimension n (1..4), field as n
polynomial coefficient lists, each term [exponent_list, exact_rational].
Execution budgets refuse excessive space size. --raw-only emits no
global law certificate. No release or financial authority is supplied.
