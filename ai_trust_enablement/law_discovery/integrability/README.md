# Generalized field integrability discriminator (GFID)

[Seven source-scoped theorems](THEOREM.md) · [Exact certificate](CERTIFICATE.json)

For the declared generalized KdV polynomial family, classify **all** local
translation-invariant polynomial conservation densities of derivative order
at most two. Exactly four independent classes exist if f'''=0, otherwise
exactly three. Adaptive exact source recovery, universal formal chain-rule
certificate, normal-form fluxes, third-derivative obstruction and controls
include a tiny cubic perturbation. This is not an unrestricted
nonintegrability theorem or a new physical law.

```sh
python -B -m ai_trust_enablement.law_discovery.integrability.cli --fixture tiny_cubic
python -B -m ai_trust_enablement.law_discovery.integrability.replay
python -OB -m ai_trust_enablement.law_discovery.integrability.replay
```
