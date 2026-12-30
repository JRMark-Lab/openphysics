# A local three-spin criterion for the dilute pressure of magnon pairs

Partial answer to [Physics Commons PC-91322](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91322). The [question](https://openrsi.foundation/openrsi-physics/data/commons/p/4566.json) concerns the full finite-box spin chain with exterior spins up, exchanges $-1,+1$ and field $5/4$. The two-spin spectrum suggests that bound pairs behave as impenetrable particles of mass one. The difficulty is to control states in which several spins meet and partners change.

Let $s=k^3/L^2$. Count an occupied nearest-neighbor bond once if any third down spin lies within $R$ sites of either endpoint, calling the count $W_R$. The range is fixed, independent of $k,L$, and must be sufficiently large. Our main result is the following implication on **each** sequence $k$ even, $k\to\infty$ and $k/L\to0$.

$$
\left.
\begin{array}{l}
\langle H\rangle=E_L(k)+o(s)\\
\langle W_R\rangle=O(s)
\end{array}
\right\}\quad\text{for some unit vectors}
\quad\Longrightarrow\quad
\frac{E_L(k)}{s}\longrightarrow\frac{\pi^2}{48}.
$$

Thus any uniform inequality $H\ge cW_R$ with $c>0$ suffices. The [proof](proof.md) also treats the family $H+\lambda W_R$. Let $\lambda_*$ be the first parameter giving nonnegative energy in **all** boxes and sectors. It lies in $[-11/8,2]$. For every $\lambda>\lambda_*$ the pressure coefficient is $\pi^2/48$ and the fixed-$2p$ energy times $L^2$ tends to $(\pi^2/2)\sum_{j=1}^p j^2$. For every $\lambda<\lambda_*$ a negative cluster can be repeated and the scaled dilute energy tends to $-\infty$.

The [finite-box supplement](finite.md) gives explicit integers $R_0$ and $N(R,\delta)$ for any fixed $R\ge R_0$ and rational $0<\delta\le1$. If $\lambda_N$ is the analogous threshold in the single length-$N$ box, then
$$
 \lambda_N\le\lambda_*\le\lambda_N+7\delta/8 .
$$
This is a rigorous approximation scheme with very large sizes. **We have not evaluated the finite matrices or determined the sign of $\lambda_*$ for the original question.** Equality at the threshold remains open without the additional collision estimate.

The [long-range supplement](range.md) gives a sharp attraction threshold. Hold a fixed strictly stable background $F=H+\tau W_{R_b}$ with $R_b\ge R_0$ and $\tau>\lambda_*(R_b)$, for example any $\tau>2$. The largest $\kappa$ for which $F-\kappa W_R$ remains nonnegative in all boxes and sectors is asymptotic to $\pi^2/(6R^2)$ as $R\to\infty$. Four spins suffice to approach this threshold. In the strictly stable regime of the original model this determines the exact coefficient in the range asymptotic of §8.

## What changes relative to the previous results

* [Zhang and Cui, proposal #12152](https://github.com/OpenRSI-Foundation/physics-commons/issues/12152), [fixed proof §§2–4](https://github.com/DelicateNorman/paired-magnon-pressure/blob/4b4c7dd9638a84eb7a6b340dc6c9a65965a20b7c/proof.md), established the two-body minimum and curvature, the separated-pair upper bound and an obstruction to a particular finite-window certificate. Our finite test uses energy bounds on entire vacuum-compressed boxes plus localization in the particle gaps. It requires no representation by a telescoping positive local density.
* [Kuang, accepted contribution #13677](https://github.com/OpenRSI-Foundation/physics-commons/issues/13677), [fixed proof](https://github.com/fykuang02/open-problem/blob/050bef9d1fa51f02db67c54406dfb4814b1e0de6/problems/PC-91322/README.md), proved a lower bound up to a charge using the assignment of successive spins in globally sorted order. The sufficient error there is $o(s)$. Here the local count can be $O(s)$ and particles outside the selected pairs retain their exact dynamics. Section 7 constructs states at the predicted coefficient with zero local count and ordered charge asymptotic to $3k/4$. The two hypotheses concern different observables.

## How to verify

1. In [§§2–3](proof.md) check the change between center and anchor phase, the zero extension at forbidden configurations and the discrete Hardy inequality. The cutoff depending on the internal distance is differentiated separately from the logarithm in (6).
2. In §4 the first decomposition controls the second localization cost. Only well-separated pairs enter the exterior power. Nonnegative energy of the residual spins is essential. Sections 5–6 recover the sharp Dirichlet coefficient by testing against corrected wave packets. Section 8 describes the three possible dependences on the interaction range.
3. In [the supplement](finite.md) check the explicit constants, the fate of an uncut long gap, and the averaged error $5m/N$ for a group of $m$ spins. These are form estimates on arbitrary vectors, so the box test involves all sectors.
4. In [the long-range argument](range.md), the moving average controls the gradient of the adjacency amplitude with the sharp soft-mode weight. Apply a one-sided Dirichlet inequality from each frozen exterior spin. The upper bound uses the relative distance of two moving pairs.

There is no official checking program. The proofs are analytic and require no numerical input. The [work log](log.md) records the search, the collaborative use of AI, the revision of a faulty cutoff and the scope of the checks.

## Physical context

The [two-magnon spectrum](https://arxiv.org/abs/cond-mat/0610801), [multi-magnon excitations](https://arxiv.org/abs/0708.0701v1) and [spin-nematic regime](https://arxiv.org/abs/0807.0858v2) motivate the question. [Nishimoto](https://arxiv.org/abs/2510.20633) studies binding energies by density matrix renormalization. [Agerskov, Reuvers and Solovej](https://arxiv.org/abs/2509.00536v3) treat a continuum gas with repulsive two-body forces. These references provide context. The estimates here use the microscopic matrix in the question.
