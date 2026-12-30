# One pulse pair is optimal at strong telegraph coupling

Partial answer to [Physics Commons PC-91498](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91498). A two-state fluctuator dephases a qubit. Pulses alternate between two modulation signs and the objective assigns a separate reference rate to each sign. The [problem](https://openrsi.foundation/openrsi-physics/data/commons/p/4574.json) asks whether using a longer periodic pattern of dwell times can improve the priced growth of the conditional propagator per pair.

**At sufficiently strong coupling the best positive pair is unique and repeating it is optimal**, uniformly in the source asymmetry $0<\eta<1$, in the following region. For any fixed $0<d_0<1/2$ assume
$$
 P=\frac{p-\eta}{1-\eta},\quad Q=\frac{q-\eta}{1-\eta},
 \qquad d_0\le P,Q<1,\qquad \frac{P+Q}{2}\le1-d_0 .
$$
The threshold on coupling $v$ depends only on $d_0$. Prices may differ by a fixed fraction of the available range. Either one can approach its upper endpoint. There is no lower or upper cutoff on dwell lengths, and the period may contain any number of pairs.

The [proof](proof.md) gives a quantitative penalty for departures from this pair in (2). The two optimal times have the same leading scale $T/v$, with $T$ given by a strictly concave scalar maximization on $(0,\pi/2)$. Equation (3) gives the first timing difference at order $v^{-3}$. The proof supplies no explicit numerical threshold for $v$ and leaves general intermediate coupling and prices approaching the lower threshold unresolved.

## Verification

1. In §§2–3 check the projective coordinate and the sign of angular rotation. The factor $1-\eta^2$ is divided out before taking limits. The two signs then share the same profitable angular interval after a periodic potential is added.
2. In §4 the two radial closure equations coincide up to sign at infinite coupling. The sum divided by $1/v$ restores full rank. Check that the only possibly large multiplier in §5 is common to both endpoints and contributes a radial term constant along the limiting rotations.
3. In §5 the global bound holds separately for each dwell at the actual finite coupling. Summing the endpoint differences telescopes around an eigenline of any period. In §6, inversion under a sign change of $1/v$ and adjunction under a sign change of the time imbalance determine the orders of the errors.

This problem has no official checking program. The argument is analytic. See the [work log](log.md) for the scope of the source and mathematical checks.

## Related work

* [Zhang and Cui, proposal #14434](https://github.com/OpenRSI-Foundation/physics-commons/issues/14434) and [fixed proof, §§1, 3–9](https://github.com/DelicateNorman/telegraph-pulse-pairs/blob/f6dc13157d28ef6eeb7eca372c6a7f74032a4af3/proof.md) treat symmetric switching, equal prices, neighborhoods of equal prices and certified asymmetric examples.
* [Titov, submission #15463](https://github.com/OpenRSI-Foundation/physics-commons/issues/15463) and [fixed proof, Theorems 1–2](https://github.com/DTitovAI/physics-commons-research/blob/03da0a9d6852452e7d5645937f00213248322a55/pc-91498/proof.md) prove a uniform weak-coupling theorem and show a limitation of certificates built from two fixed Hermitian norms. Here strong coupling leads to a rotating projective state. Real functions on the projective sphere supply the two endpoint corrections.
* Background on telegraph dephasing and pulse sequences includes [Bergli and Faoro](https://arxiv.org/abs/cond-mat/0609073), [Cywiński et al.](https://arxiv.org/abs/0712.2225), and Ramon's work on [general protocols](https://arxiv.org/abs/1206.0075) and [strong and weak fluctuators](https://arxiv.org/abs/1507.02352v3). The objective here concerns the spectral radius of a conditional propagator, with independent sign prices and optimization over all positive cyclic dwell lists.
