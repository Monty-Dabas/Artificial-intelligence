# Spectral residual audit for candidate-law recognition

31 December 2026 · Monty · additive validator pilot.

Source: immutable merged [Recognition Spectral Engine](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/tree/67414a6a5162605124283f27736e3a216c9c932e/applications/recognition_spectral).
The original [ORQ examples](EXAMPLES.json) are SHA-256 pinned, unchanged.
The two existing labeled synthetic circles each supply six ordered rational
points. Evaluate the supplied candidate P(x,y)=x²+y²-r² at every point
and recognize the residual sequence at four exact quarter-turn phases plus
the rational unit phase (3/5,4/5), with constant window and no pruning.

The correct candidate has zero residuals at all six samples on each circle;
the wrong radius has six nonzero residuals. Independent direct rotation and
the RSE exact bank agree on every returned value. In this query set the
bank rank is six: no compression below six arbitrary additive rational
residual channels. Full pointwise verification remains the acceptance
oracle.

**Negative control:** replace points 0 and 4 on the unit circle with (0,0)
and (1,1). The resulting residuals -1 and +1 cancel exactly at all four
quarter-turn queries, although two points violate the candidate law. The
extra phase exposes this particular alias; it does not guarantee detection
on arbitrary unobserved data. A zero nominal residual with uncertainty
also cannot certify exactness. These controls are important for AI law
discovery: the spectral feature is an audit/routing aid, not a substitute
for pointwise or independent held-out verification.

    PYTHONPATH=/path/to/Recognition-Kernel-Framework/applications python ai_trust_enablement/law_discovery/relations/spectral_replay.py --verify

[Certificate](SPECTRAL_CERTIFICATE.json). No new law proven, no change to the
existing ORQ discovery algorithm, no neural inference, hardware energy or
generalization advantage demonstrated. Next: predeclared candidate-law
sets on independent ordered observations, matched residual and FFT baselines,
with amplitude uncertainty, false acceptance and hardware costs reported.
