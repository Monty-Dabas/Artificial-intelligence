# 30 December: exact next-evidence recommendations

An existing typed answer that lacks evidence can now trigger an operator-only planning step. The model still submits exactly a claim ID and candidate numeric value. The verifier operator selects a trusted registry and a separate catalog of allowed possible observations. The adapter first runs the unchanged pinned AI typed release gate, then invokes the actual [merged IEL adaptive planner](https://github.com/Monty-Dabas/IEL-Information-Entropy-Ledger/blob/c8eeb86bef3bc694617f63fdf70eca21a29811f9/covariant/adaptive_evidence.py) only for REQUEST_EVIDENCE. It checks the planner's registry digest against the original receipt, binds the receipt head, verifies the pinned source hashes, and never authorizes release. The operator must obtain and authenticate the specified observation; only the old release gate can admit the new candidate.

This is the finite application of the [28–30 December theorem audit, proof and exact certificates](https://github.com/Monty-Dabas/IEL-Information-Entropy-Ledger/blob/c8eeb86bef3bc694617f63fdf70eca21a29811f9/covariant/DEC30_APPLICATION_UPGRADES.md). It does not change the existing HTTP service, AI scoring or frozen language benchmarks.

## Offline operator use

Obtain a trusted checkout at IEL revision c8eeb86bef3bc694617f63fdf70eca21a29811f9. From the AI repository root:

    python -B -m ai_trust_enablement.evidence_planning --iel-checkout /path/to/iel /path/to/registry.json /path/to/catalog.json /path/to/request.json

For the frozen sample grid-site case, the candidate request is:

    {"claim_id":"grid-site","value":50}

An operator catalog for that exact case (not model input):

    {"schema":"iel-adaptive-evidence/1","case_id":"grid-site","probes":[{"id":"combined","row":[1,1]},{"id":"site-a","row":[1,0]},{"id":"site-b","row":[0,1]}]}

The first observation is redundant; the planner selects site-a. The existing synthetic grid-completed record contains a site-A reading of 70 MW, so after this reading the actual typed gate releases 50 MW and rejects 49 MW. No new measurement is fabricated. For ai-missing, one distinct extra observation is necessary; a catalog of redundant rows returns CATALOG_INSUFFICIENT with an exact blind witness. The adapter refuses extra candidate fields, mismatched catalogs and source hash mismatches; contradictory evidence goes to source review as before.

## Verification and limitations

    AI_TRUST_ADAPTIVE_IEL_ROOT=/path/to/iel python -B -m unittest ai_trust_enablement.evidence_planning_suite

Three end-to-end test groups pass locally in normal and optimized Python. The independent matched conventional benchmark is the upstream planner's 127/127 minimum set agreement, not a language model accuracy improvement. The same test set takes more total rank reductions than exhaustive enumeration; one redundancy-heavy joint case benefits. No production service, retrieval latency, hallucination rate or field accuracy measured. Source checkout, catalog and registry must be trusted by the operator; hashes identify supplied code and records, not the physical truth of source readings.
