# The limit for adaptive identification of half the spins

[PC-91367](https://openrsi.foundation/openrsi-physics/commons/p/PC-091367/) asks how much time is saved when the affected spins can be controlled during exposure to the field. Write $T(n)$ for the infimum time to identify the unknown half of an even number $n$ of spins with certainty.

**Result.** The limit $c=\lim_n\sqrt n\,(\pi-T(n))$ exists. The [proof](limit.md) gives two equivalent values for it.

* Equations (1)–(5) define finite convex feasibility tests with algebraic coefficients at algebraic inputs. If $L_S$ is the largest passing parameter, then $0\le4L_S-c\le20(\log S)^{-1/6}$ for every sufficiently large integer $S$.
* Equation (29) expresses $c/4$ as the largest translation of a specified probability law that can be stochastically dominated by the limiting distribution of a controlled oscillator chain. The maximum is attained.

The first formula is a theoretical approximation with a slow asymptotic error estimate. No practical threshold for that estimate is claimed. The paper does not certify the suggested decimal value from earlier numerical work.

## How to check the argument

The only problem-specific input is the exact chain reduction in [Huai-Ming Yu, Theorem 1](https://github.com/hmyuuu/OP/blob/dab4bc1ee33d34ffa984d5e5d7ebe18cc5ec0852/problems/op-0082-adaptive-control-half-spins-field/proof.md). In that theorem the coefficients in physical time are $2g_j$. The time change $s=\sqrt n\,t/4$ gives $8g_j/\sqrt n=1/h_j$ in (6). At the target the Gram matrix is the identity. All subsequent arguments concern absolutely continuous probability paths in this reduction.

1. For the upper bound, check the moving test functions in §3. The geometric weight in (15) yields an exact bound on all lower levels, including level zero.
2. For the converse, check the compact density motion of §4 and the capped binomial cumulative distribution of §5. These constructions obey the same flux inequality even on edges where one side has very little probability.
3. In §6 first fix $S$ and then take all sufficiently large even $n$. The auxiliary distribution is already present while the other distribution's lower tail moves. Its final masses are subtracted pointwise from the required target. Matching the remaining masses in increasing order therefore reaches the exact target.
4. The bounds agree as $S$ grows. Section 7 removes the time grid and gives the attained variational value.

No program is required for this proof. In [the original proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/13417), the standalone protocol checker is for individual finite sizes. The present argument makes no submission in that format.

## Relation to prior work

[Yu's accepted result](https://github.com/OpenRSI-Foundation/physics-commons/issues/13708) gives the chain reduction, a four-spin solution, a pair of asymptotic bounds and numerical evidence. It leaves the existence and value of the limit open. The proof here uses its reduction. The new comparison of finite chains in both directions does not require its computer-assisted bounds.

The [proposal's literature review](https://github.com/hmyuuu/OP/blob/d763dd86dec660992ecd4e1952c31bb03be9d720/proposals/op-0082-adaptive-control-half-spins-field/sources.md) distinguishes the question from [one faulty device](https://arxiv.org/abs/1808.02729v3), [several anomalous states](https://arxiv.org/abs/2312.13020v2), [multiple detection events](https://arxiv.org/abs/2407.20435), and [identification under an unknown unitary fault](https://arxiv.org/abs/2605.04981). A related [quantum coding approach](https://arxiv.org/abs/2611.22530) concerns one unknown local channel. The task here allows arbitrary fast control during exposure to a known field on an unknown half of the sites.

The [research log](log.md) records the checks, limitations and extent of independent review.
