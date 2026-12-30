# Pāṇinian AI trace source audit — 30 December 2026

The proposed [PG-RC-1–6 grammar adapter](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/pull/26)
is the canonical domain extension; [pinned draft source and replay](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/tree/6544d3cbaca48bba4dba7f7a8b444c473be726a9/research/panini_grammar/recognition_upgrade).
It gives a finite exact target recognition gate, typed mantra paths and
history receipts, not a general AI semantic parser. No benchmark transfer
or accuracy increase is established by linking these results.

## Observed trace provenance problem

At AI base c45ad11c98686c3dd2f53f35e9e2372303f9d1f7, `paninian_meta_engine.py` uses
a historical seed table; `paninian_certificate_adapter.py` attaches its
compact traces and hashes to claim reports. The following legacy identifiers
must not be represented as canonical Aṣṭādhyāyī citations:

| Legacy ID | Legacy label | Actual source address in canonical T58 |
|---|---|---|
| 1.1.3 | eco yavayavah | 6.1.78 |
| 1.1.4 | aico yan aci | 6.1.77 (iko yaṇ aci) |
| 1.1.5 | hal antyam | 1.3.3 |
| 1.1.6 | tasya lopah | 1.3.9 |

See the [T58 numbering audit](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/dbf58ed0b798a1939c909122d320d4352d7b0172/theorum/58_paninian_seam_calculus_theorem.md).
This is not a complete corrected table: some legacy operator glosses and
actual conditions also differ; changing identifiers alone cannot make a claim
checker into an Aṣṭādhyāyī engine. Existing traces and hashes stay intact
for compatibility; treat legacy IDs as internal archetype labels rather
than historical source citations. Do not grant grammatical source-credit
for an AI trace hash.

## Exact migration contract

For a declared candidate source bank and a required claim target, support
requires a nonempty evidence fibre and a constant target. Unknown scope
or nonconstant target requests the missing separating evidence. Inconsistent
readings contradict that declared bank. Empty support is never a positive
decision. Proof: a decoder of a reading to a unique target exists exactly
when the target is constant on its nonempty fibre. This is the scoped
recognition-completion property, not a proof of broad natural-language
understanding.

Before runtime promotion: define versioned trace IDs and explicit source IDs
as separate fields; validate against the source-pinned canonical rule
records, including anuvṛtti, adhikāra, semantics, rule visibility and options;
retain prior trace IDs for historical replay; test the changed schema
and source bindings plus rejected, ambiguous, unsupported and conflicting cases.
Do not change frozen certificate pins to achieve a pass. The canonical
PG-RC adapter's 18 checks, including the 9 vs 14 fixed-context comparison
(active-only comparator 7), belong to that grammar package, not to this AI
benchmark. AI runtime, tests, and previous evidence are unchanged here.

## Source inspection pins

- [Legacy rule metadata](https://github.com/Monty-Dabas/Artificial-intelligence/blob/c45ad11c98686c3dd2f53f35e9e2372303f9d1f7/ai_trust_enablement/paninian_meta_engine.py)
- [Historical certificate adapter](https://github.com/Monty-Dabas/Artificial-intelligence/blob/c45ad11c98686c3dd2f53f35e9e2372303f9d1f7/ai_trust_enablement/paninian_certificate_adapter.py)

These pins make the identifier audit reviewable independently of future schema changes.
