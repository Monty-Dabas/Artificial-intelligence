# RSE v0.2 — Alias-safe candidate residual gate

31 December 2026 · Monty · additive exact nominal audit.

Source: unchanged [ORQ examples](EXAMPLES.json), SHA-256 pinned in replay;
core: [RSE v0.2 at its merged commit](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/9b8709fda15130109ca8cab4163b7e354f0b31a5/applications/recognition_spectral/MODULAR_GRIDS.md).

For the two six-point rational circle fixtures evaluate the supplied
candidate x²+y²-r². Grid pair (3,4) has rank 6 on consecutive support
0,...,5, by the core's independent graph-incidence and LCM proof.
Seven occupied bins admit exactly six additive channels; the fixed support
and decoder are shared. Thus all zero bins imply every recorded residual
is zero. Both correct radius candidates pass; both wrong radius candidates
give nonzero energy and all six pointwise violations. Exact leaf recovery
matches the direct pointwise vector.

The previous control with two invalid points (-1 and +1 residual) has DC
zero and passed the absolute DC tolerance of zero, yet the injective grid
verdict is NONZERO. A smaller pair (2,3) is demonstrably blind to the
nonzero sequence (-1,-1,0,1,1,0); it reports BLIND_ZERO_POSSIBLE rather than
accepting. This closes a finite audit blind spot without changing ORQ's
underlying law candidate discovery algorithm.

    PYTHONPATH=/path/to/pinned/RKF/applications python ai_trust_enablement/law_discovery/relations/modular_grid_replay.py --verify

[Certificate](MODULAR_GRID_CERTIFICATE.json). Direct pointwise verification
ties on required input and information; no generalization, neural compute
advantage, autonomous physical-law proof or energy measurement.
