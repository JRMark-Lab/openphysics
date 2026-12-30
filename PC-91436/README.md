# A finite term after the three-defect logarithm

Proposed full answer to [PC-91436](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91436). At $q=1/N$, subtracting $Jq^4$ from the gap difference, dividing by $q^5$ and subtracting $9\sqrt3 A\log N/(16\pi)$ gives a sequence converging to a finite real number.

The answer is $\beta_2-\beta_1$ in [equation (2) of the proof](proof.md). It uses local geometric sums, Poisson integrals and two quadratic optimizations, one on ordered configurations with a continuum generator and one on a discrete graph. Section 10 gives two-sided truncations to arbitrary accuracy. The bounds are conservative. No decimal value is claimed.

## How to check the answer

1. In §§2–3 transfer the term linear in the triple difference before minimizing the local quadratic polynomials. This makes the Rayleigh correction a dual norm with a bounded limit.
2. In §§4–6 compare the squared energy and the pairing against an arbitrary variation on the same annulus. The angular energy integrates to a logarithm. The action on a variation reduces to two faces, with summable errors at the two ends.
3. In §§7–8 check the cyclic signs in the integrated void functions and the graph weights for three and four sites. When a distant singleton acquires a neighbor, the discrete test must follow the midpoint to avoid an additional energy.
4. In §§9–10 use the spectral gap off the first reference eigenfunction before passing to the limit in the negative mass term. The upper and lower variational approximations on the graph have different boundary conditions.

The proof builds on [Zhang and Cui](https://github.com/DelicateNorman/facilitated-ring-gap/blob/f408540ef5e4d1d719bd84a6ed603c4e38071dd5/proof.md) and [Eriksson](https://airr.science/papers/ARR-2026-5KJF7KDFN58S5AHG/ARR-2026-5KJF7KDFN58S5AHG-v1.pdf). There is no official checker. The proof requires no computed spectral data. The [work log](log.md) records the source and review scope.
