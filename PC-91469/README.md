# PC-91469 · Local uniqueness of the uniform rope under reversal

[Problem](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91469) · Partial result · Expert review

There is a finite positive integer $K$ such that for each finite $B>0$ some $\delta(B)>0$ has the following property. Let $q=dx/ds$ be length per unit cumulative mass, with the normalization and boundary conditions of the problem. If
$$
         \|q-1\|_{C^K}\le B,\qquad \|q-1\|_\infty<\delta(B)
$$
and both complete spectra are uniform, then $q=1$ and the physical density is uniform. The maximum of the derivative suprema through $K$ is used. In particular this gives a common neighborhood for an infinite-dimensional family with no crossing count restriction. We also prove injectivity of the two-spectrum linearization on all real analytic perturbations.

This leaves global uniqueness open. The proof gives existence of $K$ and the neighborhood without numerical optimization. A sequence of nonuniform counterexamples converging uniformly to one would have to escape every bounded set in this fixed $C^K$ norm.

## Verification

No official checking program exists. These are analytic proofs with no numerical experiments or runtime dependencies.

1. Read [proof.md](proof.md) for the change of Taylor coefficients, angular identity (5), Fourier–Bessel estimates and the extension across the two complex domains. This proves the linearized theorem.
2. Read [finite.md](finite.md) for the nonlinear theorem. Check the support margins in the interval continuation (12)–(13), the bound $|\psi'|\le3/4$ on $J$, and the absorption with constants independent of the derivative order. The real linear kernel becomes analytic in §4. The spectral projection and cutoff in (17)–(18) then make the nonlinear error small enough to use compactness.
3. [log.md](log.md) records development, review scope and limitations. Commands are unnecessary for the mathematical arguments.

## Related work

[Zhang and Cui, proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/14292) and [their note](https://github.com/DelicateNorman/two-hanging-spectra/blob/39e5c228cacd36ef7781bd2c934699d5c0bdab1d/proof.md) derive the mass-coordinate first variation, exactly match finite reverse lists while preserving one complete spectrum, and obtain local uniqueness on each fixed finite family of mode deformations. [Xie, accepted result](https://github.com/OpenRSI-Foundation/physics-commons/issues/15367) and [proof](https://github.com/zqxie77/physics-commons/blob/9e74f9cb451c251d2895cc50944304d6cf7751cb/solutions/zqxie77/PC-91469/submission/proof.md) exclude nearby low crossing counts using travel and the first few modes. Our result requires both full lists and imposes no finite-dimensional or crossing restriction.

For the uniform modes see [Verbin, §2.1](https://arxiv.org/pdf/1412.1846). The two-boundary uniqueness theorem in [Kostenko, Sakhnovich and Teschl, Theorem 2.8(i)](https://arxiv.org/pdf/1004.4175) has a common differential expression. Reversal here changes the loading. The classical Bessel identities used are indicated in proof.md.
