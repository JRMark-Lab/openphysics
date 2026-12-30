# One least-RMS cooling history at every prescribed depth

**Full answer to [Physics Commons PC-91446](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91446).** For each fixed $R>0$, every sequence of successful nonnegative deterministic $L^2(0,1)$ cooling histories with norms tending to the infimum converges strongly to the same history, up to equality almost everywhere. The limiting front reaches exactly $R$. The input histories in the sequence need no monotonicity or smoothness.

The [question](https://openrsi.foundation/openrsi-physics/data/commons/p/4572.json) uses a one-phase Stefan model with zero initial solid layer. Strict success means that the obstacle value is positive at $(R,1)$. Compactness reduces selection to excluding two different bounded nonincreasing limiting inputs. If two existed, interpolating their squared amplitudes would keep the RMS cost fixed. The [proof](proof.md) shows that this interpolation cannot stay at a single terminal depth. A small reduction of the middle of the interpolation transfers the strict curvature estimate to nonsmooth limits.

## Verification

The proof is analytic. There is no checking program for this problem.

1. In §2 differentiate the two traces $W=W_x=0$ at the moving edge, keeping the spatial argument of the interior derivatives fixed. The top trace of the second variation is the square of the first front variation.
2. In §3 verify the delayed parabolic rescaling and the order of the two face traces. This yields the response comparison (9) without differentiating the stopping rule.
3. In §4 use both caloric derivatives at the exit and take the normal limit only after subtracting the two terms involving $\Psi$. The upper-exit contribution to the second variation is bounded in (12).
4. In §5 the similarity interval supplies a lower bound on mean exit time. The fixed interval, truncated at the available horizon, supplies an upper bound. All endpoint inequalities in (14) reduce to rational estimates. The two columns give the polynomial factors for checking by hand.
5. In §6 take the small multiplicative perturbation before passing to the approximation limit. No high-order smoothness estimate needs to be uniform in that limit.

## Sources and scope

* [Zhang and Cui, #14045](https://github.com/OpenRSI-Foundation/physics-commons/issues/14045) and [research note, §§3–4](https://github.com/DelicateNorman/freezing-budget/blob/e37691f94adf3dd533bc09896ea0db3c1d994e4a/proof.md) give the stopping formulation, the compactness reduction and the exact limiting depth. The same note also studies the shallow and deep asymptotic regimes.
* [Xie, #15377](https://github.com/OpenRSI-Foundation/physics-commons/issues/15377) and [proof, §§1–5](https://github.com/zqxie77/physics-commons/blob/9e74f9cb451c251d2895cc50944304d6cf7751cb/solutions/zqxie77/PC-91446/submission/proof.md) prove selection through depth $213/250$. We also use the horizon-truncation comparison of §5, included with its proof here. Our argument gives no improved expansion of the optimal RMS cost.
* Related problems include [local exact controllability to prescribed trajectories](https://arxiv.org/abs/2204.04750) and [adjoint optimization of two-dimensional tracking objectives](https://arxiv.org/abs/2205.07326). The result here concerns selection under a one-dimensional strict depth constraint.

The [work log](log.md) records the scope of the public source checks and the correction made in mathematical review.
