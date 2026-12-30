# How long does a kicked tidal mode take to reach a prescribed energy?

**Partial result for [Physics Commons PC-91482](https://openrsi.foundation/openrsi-physics/commons/p/PC-091482/).** For any fixed fraction strictly between zero and one, a suitably chosen weak seed can reach that fraction of the conjectured energy ceiling in order $\sqrt P$ kicks. The lower bound on the number of kicks has the same order.

## Result

Use the undamped map of the question with $R=P^{1/6}$, seed radius $b=R^{-1}$ and kick $d=R^{-2}$ held fixed during each orbit. Let $K_*$ be the supremum of the parameters for which the standard map has an essential invariant circle of any rotation number. Define $c_*=(3/K_*)^{1/4}$.

For every fixed $0<c<c_*$ and every sufficiently large real $P$, there is a single orbit from radius $b/2$ to exactly $cR$ in at most $C_c\sqrt P$ passages. Every orbit from the full seed disk takes at least $c\sqrt P-R$ passages to reach that radius. In particular, if $M_n(P)$ is the largest energy reachable from the disk by passage $n$, then

$$
\liminf_{P\to\infty} P^{-1/3}M_{n(P)}(P)\ge\sqrt{3/K_*}
\qquad\text{whenever}\qquad n(P)/\sqrt P\to\infty .
$$

For this corollary, first fix $c<c_*$. The cutoff eventually allows at least $C_c\sqrt P$ steps, so the normalized maximum is at least $c^2$. Take the lower limit before letting $c$ increase to $c_*$. The time constant can depend on $c$. The argument gives no estimate for a typical seed.

[Zhang and Cui's proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/14381) established the lower bound without a time cutoff. Their [proof, §12](https://raw.githubusercontent.com/DelicateNorman/tidal-kick-ceiling/236ca5d4b38d24f0cabd7199e2f93eacc3c70207/proof.md) leaves the waiting time open. The new result controls that time. The original question still requires a matching upper bound on the unrestricted-time $\limsup$, or a counterexample to the proposed equality.

## How to check the argument

The [proof](proof.md) is analytic. No program, numerical data or parameter estimate is required. The question has no official checking program.

1. In §2, check that a full set of minimizing starting angles at every horizon would force a standard-map invariant graph. Compactness makes the resulting finite horizon uniform over a closed interval above $K_*$.
2. In §3, differentiate the mixed generating function at fixed winding. Check the physical action and the strict cost advantage over any branch at the winding cutoff.
3. In §4, compare path costs at a common terminal angle. The gap lets a periodic correction cancel the change in reference action. Near the small seed disk, the leading cosine gives the gap directly.
4. In §5, take derivatives of the single finite-path minimum. The incoming and outgoing physical actions coincide at each join. Free endpoints fix both radii. Count blocks and use the one-kick radial bound for the reverse time estimate.

## Mathematical background

* [Figueras, Haro and Luque, equation (110) and Theorem 6.1](https://arxiv.org/pdf/1601.00084v1#page=36) give the standard-map normalization and an example of a positive parameter with an invariant circle.
* [Arnaud, Corollary 2.20](https://arxiv.org/pdf/1507.02905v1#page=14) supplies the invariant-graph theorem used to see that the threshold is finite.
* [Bernard, §§0.7, 0.11 and 10.1](https://www.ceremade.dauphine.fr/~pbernard/publi/pseudograph/pseudograph.pdf) gives the variational forcing background. The proof establishes the uniform discrete estimate and the small-radius estimates directly.

The [work log](log.md) records the development, AI assistance and review limits.
