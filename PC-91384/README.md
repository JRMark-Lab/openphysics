# Sharp charging cost under arbitrary regrouping at depth three or with at most three required groups

**Partial solution of [PC-91384](https://openrsi.foundation/openrsi-physics/commons/p/PC-091384/).** Let $m=\lceil N/k\rceil$ be the fewest groups allowed by the entanglement-depth limit $k$. Every admissible complete charge costs at least $(\pi/2)\sqrt m$ in integrated energy standard deviation in each of the following regimes.

* **Depth $k=3$, any battery size.** The partition may change arbitrarily. The proof also recovers the earlier result for pairs.
* **Two or three required groups, any $k$.** The condition is $m=2$ or $3$, with no restriction on the actual number of groups or changes. In this regime equality forces one fixed partition and a common rotation angle for all groups.
* **A forest of transfers, any $k$.** This includes finite lists of prescribed partitions where the graph of nonsingleton factors transferred between consecutive blocks is acyclic. See §6 of the [chain proof](chains.md) for the precise condition. Section 7 gives an additional lower bound on subsets of paths even when this graph has cycles.

## Method and verification

Both proofs are analytical. The [chain proof](chains.md) uses the finite reduction of #14625. It tracks the entangled pairs that can survive a change of group at depth three. For each site it selects one interval of motion between pure one-site states. A deformation of conditional amplitudes pays for this selection in expected squared speed. Check §4 for the repeated occurrences of one site, then §5 for the interval covering argument. Section 6 extends the proof to forests. Section 7 shows how to project to a subset and repeat the selection.

The separate [variance proof](proof.md) for $m=2,3$ uses an arbitrary fixed set of $(m-1)k+1$ cells. Take the number of excited cells in a basis sample, divide by $k$ and round up. The variance of this observable is bounded by that of a binomial variable with the same mean and $m$ trials. Check §2 for the two variance inequalities and §§3–4 for the angular integration and equality equation. The five independent pairs in §5 violate the variance estimate for $m=4$, even though the actual cost bound in that example follows from the chain proof.

For unrestricted regrouping with $k\ge4$ and $m\ge4$ the original question remains open here. There is no computational dependency or checker. See the [work log](log.md) for provenance.

## Relation to earlier results

* [Shi et al., Eq. (6)](https://arxiv.org/pdf/2503.02667v1) formulate the charging-rate conjecture. [Sun, Lu and Jin, pp. 2–4](https://arxiv.org/pdf/2605.16935v1) give the integer frontier for a time-independent Hamiltonian and describe the group flips attaining it. Page 4 explicitly sets aside time-dependent controls. [Open Quantum Problems O13](https://openquantumproblems.com/p/O13) records later work on that time-independent formulation. Here the quantity being integrated is the energy standard deviation alone.
* [Proposal #13560](https://github.com/OpenRSI-Foundation/physics-commons/issues/13560) gives the fixed-partition benchmark. [The accepted partial solution #14625](https://github.com/OpenRSI-Foundation/physics-commons/issues/14625) proves the moving-partition bound for $k=2$. Its [Theorem 1](https://github.com/gitchw/physics-commons-contributions/blob/d5d5d6f9f1214d0278c29fa7695001c445e71b30/pc91384/proof.md) imposes a product-law condition at changes that also covers any two prescribed admissible partitions. Its Theorem 2 gives a general lower bound. The new results cover every battery size at depth three, all nondivisible cases with $k<N<3k$ including equality, and the forest condition above.

### Why the product-law condition can fail

For any $k\ge3$ and $N\ge k+1$, one can make admissible excursions from the all-zero state, one for each pair $i,j$. For this pair choose distinct sets $A,B$ of $k-2$ auxiliary sites outside the pair. They may overlap. Rotate the $k$ sites $\{i,j\}\cup A$ to the equal superposition of their all-zero and all-one strings. Then vary $u$ from $0$ to $\pi/2$ in

$$
 \frac{|00\rangle|0_A\rangle
       + |11\rangle(\cos u\,|1_A\rangle+\sin u\,|0_A\rangle)}
      {\sqrt2}.
$$

The other sites are zero throughout this part. At the resulting Bell pair, reverse the excursion using $B$ in place of $A$. After all excursions, perform a standard complete charge. These are finitely many bounded two-level rotations. The second rotation acts only on the two branches with pair label $11$.

For $u<\pi/2$ the displayed state is entangled across every proper split of its $k$ sites. Splitting the pair separates the labels $00$ and $11$. If both pair sites are on one side, the other side contains auxiliary bits on which the two conditional states are not supported on the same ray, since $\cos u>0$. Thus each admissible partition on this side of the switch must contain the entire indicated $k$-site block. The same applies with $B$ on the other side.

In the finite closed cover of times used by Theorem 1 of #14625, some set containing times approaching the switch from the left must contain the switch itself, and likewise from the right. The two forced blocks differ, while the two pair bits have perfectly correlated nonconstant outcomes at the switch. No subset of marked sites containing $i,j$ can meet that theorem's independence condition. Repeating for every pair leaves at most one marked site, whose covering number is at most one. This example separates the hypotheses of the two arguments. The excursions increase the charging cost.
