# AI you can check

**A future in which the answer comes with evidence, and the AI can tell you exactly when it needs more information.**

The [Covariant IEL application gate](https://github.com/Parveen117/IEL-Information-Entropy-Ledger/blob/343299ca7ecaa84d58caf1017660dc7ba11ac415/covariant/APPLICATION_GATE.md) is now integrated into AI Trust Enablement as a separate, strict structured-value release path. It uses the actual pinned IEL implementation. A novel numeric answer may be calculated from observations without quoting a stored answer. It must nevertheless follow from the declared mathematics and evidence.

## Use the endpoint

Use Python 3.12. Start from the AI repository root.

```sh
python3.12 -B -m ai_trust_enablement.iel_release setup
python3.12 -B -m unittest ai_trust_enablement.iel_release_suite -v
```

Setup prints the path to the pinned IEL checkout. Its `covariant/examples/applications/registry.json` contains synthetic sample contracts. The verifier operator controls the registry path and source contents. Set `AI_TRUST_IEL_REGISTRY` to its absolute path, and configure a private `AI_TRUST_API_TOKEN`. Set `AI_TRUST_HOST=127.0.0.1` and `AI_TRUST_PORT=8080`, then run `python3.12 -B -m ai_trust_enablement.server`. The server defaults to all interfaces, so set the loopback host explicitly before using example evidence. For CLI use, save an answer request as JSON with exactly two fields.

```json
{"claim_id":"grid-site","value":50}
```

```sh
python3.12 -B -m ai_trust_enablement.iel_release check /path/to/registry.json request.json
```

For the HTTP path send that same object to `POST /v1/evidence-release` with the configured bearer token. This endpoint is disabled without both operator registry and token configuration. It returns a typed `answer` only when the exact gate releases. A client must inspect `release`, not the HTTP success status. A model cannot submit context, observation rows, replacement source data, claim text or an altered evidence path. To ask a different question, use a different registered claim identifier.

| Candidate | Observation | Decision |
| --- | --- | --- |
| 2 books | Policy reports two | Release |
| 5 books | Policy reports two | Reject |
| 2 extra books | Extra borrowing unknown | Request evidence |
| 120 MW total | Two-site sum is 120 | Release |
| 50 MW at site B | Only combined total known | Request evidence |
| 50 MW at site B | Total 120 and site A 70 | Release |
| INR 1,000 | Two items, INR 250 and 750 | Release |
| 120 MW | Same meter reported 120 and 121 | Recheck source |

The receipt commits the exact registry digest, value, decision and witness. Replay it using the pinned IEL checkout and an independently retained head. Each blocked or deferred answer has a record too. Exact application tests and HTTP authorization and injection controls run in CI.

This is a structured answer path. It does not turn arbitrary AI prose into trusted facts or independently authenticate the operator's evidence. Callers must select the intended claim from a trusted question mapping. Prior natural-language estimates, fusion certificates, FEVER results and legacy release endpoints are retained. Integrators who need this strict guarantee must use the new path and do not treat the older scoring endpoints as equivalent. No change is made to the deployed AI service in this branch.
