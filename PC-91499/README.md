# A strict lower bound for the Halbach peak error without a width floor

Partial result for [Physics Commons PC-91499](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91499). The [problem statement](https://openrsi.foundation/openrsi-physics/data/commons/p/4574.json) concerns the transverse field of an infinitely long, unit-permeability annular magnet of radii 1 and 2. It allows arbitrary positive widths and constant unit remanences on $n$ sectors. At least half the regular center field must be retained. The objective $D_n$ is the infimum of the peak relative vector error on $|z|\le e^{-1/n}$.

The [proof](proof.md) gives
$$
 \frac{2\operatorname{artanh}(e^{-1})}{\log 2}
 \;<\;\liminf_n nD_n
 \;\le\;\limsup_n nD_n
 \;\le\;\frac{-2\log(1-e^{-1})}{\log 2}.
$$
The strict inequality excludes an entire asymptotic endpoint. It holds without a minimum sector width, a cap on the density of cuts or a bound on the total variation of the normalized jumps. The improvement is nonquantitative. Whether the right endpoint is optimal remains open.

## How to check the result

* Sections 1–3 reduce a hypothetical equality sequence to two contact phases. The two rational test functions in (4) give control both inside and outside the measurement circle. The proof allows arbitrary complex normalized jump weights here.
* Sections 4–5 address coalescing cuts. Check the subtraction in (8), which uses exact orthogonality over the whole circle. This prevents concentration from being discarded just because a function converges in measure. Then (9) converts the angular averages into distinct contact neighborhoods.
* Section 6 assigns each such neighborhood a minimum contribution to a positive harmonic function of mean one. The total required mass exceeds one.
* Section 7 proves a separate physical compactness result. For bounded $n$ times the peak error, the normalized magnetizations have strongly converging subsequences even with arbitrarily narrow sectors. The limit and the local counting density satisfy (11). This section uses the unit-modulus assumption.

There is no official checking program. The arguments are analytic and require no computations or external data. The [work log](log.md) describes the checks and limitations.

## Earlier results

[Zhang and Cui, proposal #14435](https://github.com/OpenRSI-Foundation/physics-commons/issues/14435), [fixed proof §§2–3](https://github.com/DelicateNorman/segmented-dipole-field/blob/03f56040ac1e33d91427921ef5cf4d97f5bffc15/proof.md), gave the non-strict lower bound, the regular upper bound and a sharp result when the normalized jumps have total variation tending to one. Their preimage average leaves a free constant. The present strict bound uses the necessary behavior at both contact phases if that constant centers the curve optimally.

[Xie, submission #15300](https://github.com/OpenRSI-Foundation/physics-commons/issues/15300), [fixed proof](https://github.com/zqxie77/physics-commons/blob/0872291187b2cbcd11d75574accb3410dde6b58e/solutions/zqxie77/PC-91499/submission/proof.md), proves the regular coefficient under a lower gap condition together with a counting-density or full-strength assumption. That result includes sectors of at least 60 percent of the regular width. The comparison here is with unrestricted designs. Section 7 adapts Xie's local Blaschke argument to possibly singular counting limits.

[Ziemann, Eq. (1)](https://arxiv.org/pdf/2602.23104v1#page=2) supplies the unshielded field kernel. [Insinga, Bjørk, Smith and Bahl, Eqs. (11)–(16)](https://backend.orbit.dtu.dk/ws/portalfiles/portal/125044446/Globally_Optimal_Segmentation_of_Permanent_Magnet_Systems.pdf#page=7) derive the familiar equal-sector strength factor for a linear field objective. The near-wall relative peak error also depends on higher angular harmonics.
