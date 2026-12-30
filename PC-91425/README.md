# PC-91425 · Necessary endpoint conditions at rank four

[Problem](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91425) · Partial result · Expert review

In the original infinite-depth Michell model, take an invisible polynomial change of separation rank four. The longitudinal pivots are all possible endpoint vanishing orders of nonzero polynomials in the longitudinal space. If the four pivots have a single parity, the least nonzero total derivative orders at the keel and waterline obey $n_1=n_0+1$. The four pivots cannot all be odd. If all are even, the adjacent derivative ratios at the longitudinal endpoint are affine functions of the pivot, with prescribed slope $3/56$.

Together with the mixed-parity result in [Titov's contribution](https://github.com/OpenRSI-Foundation/physics-commons/issues/15502), the order identity is required in every rank-four case. Neither the all-even nor the mixed case is excluded. The general minimum remains between four and nine.

## Verification and provenance

There is no official checking program. [proof.md](proof.md) is an analytic argument for arbitrary real coefficients. No integer example, numerical sampling or runtime command is required.

1. Start with [Zhang and Cui, original proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/14106) and [proof §§3–4](https://github.com/DelicateNorman/wigley-wave-twins/blob/31bc86e72b9dac8131354ee0677c97ce49fde086/proof.md). Their all-speed tests supply the separate phases and critical points. They give the rank interval above.
2. Compare [Titov §4](https://github.com/DTitovAI/physics-commons-research/blob/1a9280c25082ebb7da3550f274e6caccec7d3044/pc-91425/proof.md) for the first endpoint relations and the mixed-parity case. Our proof uses the next endpoint coefficient and the integrated constant phase.
3. Check (2)–(7) before taking any parity specialization. For all odd pivots the sign contradiction uses (9)–(12), in particular $3/2<8/5$ at the smallest even last gap. Section 6 checks the all-even derivative restriction.
4. [log.md](log.md) records development and the scope of review.

The signed change described after Proposition 3.12 in [Dambrine, Pierre and Rousseaux, p. 11](https://arxiv.org/pdf/1410.2800) addresses a fixed speed. The question here requires one change independent of speed and concerns the angularly integrated resistance.
