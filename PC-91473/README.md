# Two opposite impurities at a van Hove point

We obtain **$\beta=15/4$** in [PC-91473](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91473). The normalization concerns the **squared** many-body overlap. For $M=4n^2$, on the specified antiperiodic lattice with impurity separation $2\sqrt M$,
$$
 F_M(1,-1)\sim C M^{-3/4}(\log M)^{15/4},\qquad 0<C<\infty.
$$
For fixed opposite strengths $\lambda,-\lambda$ with $\lambda>0$, the power of the logarithm is $4/\lambda-1/4$. We do not compute the prefactor or claim uniformity in $\lambda$ near zero.

## What determines this power

The two reflection channels have different infrared scales. Use $t=-\log|\omega|$, $\ell=\log M$ and $L=3\ell/2$. When the weaker channel begins to die away at $L$, the stronger one is still of order $\ell$. Their product remains large until $R=L+\log\ell+O(1)$. The extra interval changes the logarithmic power. The left endpoint contributes $4\log\ell$ to the log overlap. Two scalar energy terms from the extra interval contribute $(1/8-3/8)\log\ell$.

The [proof](proof.md) balances the two channels by analytic factors and then rotates a unitary symbol into its instantaneous eigenbasis. Rotation and compression do not commute. The determinant of the correction has a strictly positive limit, proved by a localized inverse estimate and an accretivity argument. A uniform bound on the entire inverse is unnecessary.

## Reproduction and sources

This is a proposed analytical solution for expert review. No data, numerical fit or checking program is used. The following checks reproduce the argument.

1. Check the finite-rank Green operator identity (1) and the two commutator signs in (2)–(3). For coinciding channel Green functions the ratio and rotation corrections vanish.
2. Check the grid estimates at both cutoffs in §§3–4. The sharper minus-channel tail in (6) is needed to control the rotation.
3. In §§5–6 compare the Hardy projections on the two frequency signs. The determinant quotient needs convergence both in Hilbert–Schmidt norm and of the diagonal sum. The last argument of §6 excludes a zero limit.
4. In §7 subtract the two odd energies before integrating the far tail. Check that every remainder converges, including terms translated by only $\log\ell$.

The [original proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/14336) and [Zhang and Cui's fixed proof](https://github.com/DelicateNorman/opposite-van-hove-impurities/blob/d961773df8d79098b4f2d492bea69b23674c3f38/proof.md) establish the leading coefficient and supply the free channel formulas and limits. We use their §§1.1–1.2 explicitly. For standard determinant facts see [Bornemann, §§2–3](https://arxiv.org/pdf/0804.2543). See the [work log](log.md) for provenance and review.
