# Local field recognition and integrability laws (LFRI)

[Ten exact source-scoped theorems](THEOREM.md) · [Certificate](CERTIFICATE.json)

Recover differential-polynomial PDE generators from exact formal-jet reports,
find conserved density/flux pairs, quotient out total derivatives, and
generate the classical KdV infinite conservation hierarchy via a Riccati
recurrence and prove completeness of its local polynomial density quotient at every weight. The complete all-degree obstruction for heat, viscous Burgers
and viscous KdV is proved using symmetric polynomial symbols. Airy has a
separate complete mass/quadratic classification.

```sh
python -B -m ai_trust_enablement.law_discovery.field.cli field --fixture kdv
python -B -m ai_trust_enablement.law_discovery.field.cli discover --fixture kdv --weight 12
python -B -m ai_trust_enablement.law_discovery.field.cli generate --order 15
python -B -m ai_trust_enablement.law_discovery.field.replay
python -OB -m ai_trust_enablement.law_discovery.field.replay
```

Exact mathematical source fixtures, not laboratory observations. The KdV
hierarchy is classical; the new integration is proof-carrying discovery
and validation across source changes. No universal black-box inference,
new foundational postulate, physical energy claim or release authority.
