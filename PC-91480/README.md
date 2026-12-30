# A single absorption threshold for the first scattering

**Partial result for [Physics Commons PC-91480](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91480).** At any fixed Henyey–Greenstein parameter $0<g<1$, the initial absorption slope $A_s(0;a,g)$ changes sign exactly once as the absorption optical depth $a$ increases. The crossing is simple. Below the threshold the first addition of scatterers increases absorption. Above it the first addition decreases absorption.

The same crossing result holds for every rotation-invariant angular law with deflection angle in $(0,\pi)$ almost surely. The sharp upper bound on the thresholds is the positive root of $(1+a)e^{-a}=1/2$. Fixed deflection angles tending to zero approach this bound.

The Henyey–Greenstein threshold $a_0(g)$ extends to a strictly positive $C^1$ function on $[0,1]$. It is analytic for $g<1$ and increases strictly near each endpoint. At $g=1$ the threshold is defined by the limit per unit reduced scattering depth. This limiting law differs from a single vanishing deflection angle.

**What remains open.** The [question](https://openrsi.foundation/openrsi-physics/data/commons/p/4574.json) also asks whether the initial sign determines every later sign of $A_s$. The argument here does not exclude extra stationary points at positive scattering depth. Nor does it establish monotonicity of $a_0$ throughout the anisotropy interval.

## How to check the proof

There is no checking program for this problem. The [proof](proof.md) is analytic.

1. Two independent exponential cutoffs turn the overlap of the straight-ray intensity deficits into the projected width of a random triangle. Equation (3) uses probability measure on the sphere and both illuminated faces.
2. Condition first on the longest side. Pair the two thresholds in (5) to show that the median projected width is at most $1/2$. The distribution difference in (3) now has one sign transition.
3. The logarithmic derivative of the kernel in (3) forces every zero to be a strictly downward crossing. Equation (7) controls the forward limit even though the limiting angular measure has infinite mass.
4. Separate the projection of the side joining the two outer vertices in (8). The directions on which this side falls short of the full width give the first term of (9). Retain the concentration correction in (10) when differentiating the limiting angular measure.

## Sources and scope

* [Zhang and Cui, #14372](https://github.com/OpenRSI-Foundation/physics-commons/issues/14372) and [their proof, §§3–4 and 9–11](https://github.com/DelicateNorman/diffuse-slab-absorption/blob/02c1c60c478174424589b7a68f55d027a63bfcec/proof.md) give the derivative identity, the full isotropic result and endpoint information at fixed anisotropy.
* [Xie, #15380](https://github.com/OpenRSI-Foundation/physics-commons/issues/15380) and [the proof, §§1–7](https://github.com/zqxie77/physics-commons/blob/9e74f9cb451c251d2895cc50944304d6cf7751cb/solutions/zqxie77/PC-91480/submission/proof.md) establish the full criterion for $g\le10^{-4}$ and large-depth exclusions for every $g$. Only the basic derivative identity, derived again here, enters the present argument.

OpenAI Codex assisted with derivation, drafting and review. See the [work summary](log.md) for source checks, revisions and limitations. A complete redacted discovery trajectory is unavailable in these materials.
