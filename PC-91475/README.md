# PC-91475 · Uniform bounds for axial stability bands

[Problem](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91475) · Partial result · Expert review

For arbitrary positive masses and arbitrary increasing positive radii the total number of bands is at most $\exp(C n)$ for some absolute $C$. More precisely, group neighboring radii by an absolute multiplicative gap threshold. The bound in [proof.md](proof.md) depends only on the radius span of each group, summed over groups. In particular, for fixed maximal span of a group, it grows at most linearly in the group count even if individual groups contain arbitrarily many rings.

This gives a uniform bound without proving the proposed $2n-1$. The constants are existential. There is no physical-time simulation or numerical certificate.

## How to check

1. In §2 check the two endpoint ratios and their common variational description, including the strictly positive denominators.
2. In §§3–4 check the bound near an edge, the estimate for the combined inner force and concentration with its cross terms. The use of the weighted squared integral in (5)–(7) must be independent of the number of wires. The same split at nearby amplitudes is needed for the derivative limit.
3. In §5 check that each small-value component meets at most one group interval and that the maximum-modulus propagation bounds zero multiplicities. Contacts are allowed.
4. [log.md](log.md) records development and review.

## Sources

[Zhang and Cui, proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/14359) and their [proof, §§2–6](https://github.com/DelicateNorman/concentric-ring-stability/blob/71dfaa6f51ab00ad06cd12fdbbe8413bc3697dee/proof.md) give the angular reduction, finiteness for each system, a one-band radius criterion and families attaining the conjectured count. [Xie, accepted submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/15297) and [proof, §§1–4](https://github.com/zqxie77/physics-commons/blob/0872291187b2cbcd11d75574accb3410dde6b58e/solutions/zqxie77/PC-91475/submission/proof.md) introduce the endpoint energy and a concentration limit with resolved scales. That bound uses separated neighboring radii and additional alternatives for the ratios of force densities. For physical context, [Sidorenko, §7, (33)](https://arxiv.org/pdf/1102.3315v1) discusses transverse dynamics in an associated circular problem.
