# Odd quantum walks of average mixing rank two require higher spectral degree through order 141

Partial result for [Physics Commons PC-91380](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91380), proposed in [#13552](https://github.com/OpenRSI-Foundation/physics-commons/issues/13552). See the [complete proof](proof.md) and [work log](log.md).

## Claim

Put a single excitation on a connected simple undirected graph, with unit edge hopping and zero site potentials. For adjacency matrix $A$ and $\hbar=1$, define
$$
 M_{uv}=\lim_{T\to\infty}\frac1T\int_0^T |(\exp(-itA))_{uv}|^2\,dt .
$$
Suppose $\operatorname{rank}_{\mathbb R} M=2$ and the number $n$ of sites is odd.

* For $n\ge7$, at each fixed dyadic place one can discard at most one adjacency eigenvalue so that every remaining pair satisfies
  $$
   (\lambda_i-\lambda_j)/2\in\{0,1\}+\sqrt2R
  $$
  with $R$ the valuation ring and $v(2)=1$. In particular every squared gap in this set is $0$ or $4$ modulo $8R$. Any discarded root belongs to $2R$.
* For $11\le n\le141$, the characteristic polynomial of $A$ has an irreducible factor over $\mathbb Q$ of degree at least three.

The graph may be irregular. The proof starts with full eigenspaces and derives simplicity. The second conclusion excludes graphs in that interval whose spectrum consists entirely of integers and quadratic algebraic numbers. The existence of an odd-order example above three is still open.

## What changes

The time average removes coherence between different energies. Its rank is the dimension spanned by the resulting dephased site states, by [Coutinho, Godsil, Guo and Zhan, Theorem 3.1](https://arxiv.org/pdf/1709.03591#page=6). At rank two, trace one places those states on a line. [Kuprel's Theorem L](https://github.com/Kuprel/oqm-a57/blob/5a651362b16982fcfa99a38a7aa306a22123187f/examples/jepa-Lift.tex) finds a common eigenvalue class modulo $2R$ after at most one omission. The accepted result [#14586](https://github.com/OpenRSI-Foundation/physics-commons/issues/14586) requires at least five different average distributions for odd orders from 11 and an eigenvalue of degree at least three through order 71. Its [proof](https://github.com/gitchw/physics-commons-contributions/blob/7d73c069db612b6c742225f546a6104a41c3db54/pc91380/proof.md) gives the baseline spectral cost bound.

Here three eigenvectors at a time constrain half-differences of their entries. A binary Gram matrix, a Galois argument and a valuation estimate then restrict the **half-gaps** between energies. For example, roots from both pairs $\pm\sqrt2$ and $\pm\sqrt6$ are congruent modulo $2R$, but their half-gap $y=(\sqrt6-\sqrt2)/2$ fails the new condition. Indeed $y^2+\sqrt2\,y=1$ forces $v(y)=0$ and $v(y^2-1)=1/2$, whereas (1) of the proof would force $v(y^2-1)\ge1$. This is a test of the two congruences on abstract numbers. No graph with that spectrum is asserted.

The condition splits the old allowed quadratic lists into smaller residue classes. Charging each retained eigenvalue a fixed cost and summing the possible deficits proves the longer interval. No restriction on the number of different average distributions enters this argument.

## Verification

The [public question](https://openrsi.foundation/openrsi-physics/data/commons/p/4569.json) uses expert review. All steps are given in [proof.md](proof.md), including the short tables in §5. For each cutoff $w\in\{64,144,225\}$, list the admissible radicands with $4d+1<w$. Subtract the sum of the first $h$ odd squares from $h(w-4d)$, with $h$ the number of those squares below $w-4d$. The proof gives each term, both lists, the three endpoint comparisons and the separate order-11 argument. No graph census, external check program, numerical experiment or software build is needed.

The [published question of Coutinho and Guo, §4](https://www.degruyterbrill.com/document/doi/10.1515/spma-2024-0025/html) asks about finiteness. [Open Quantum Problems A57](https://openquantumproblems.com/p/A57) records later even-order families and the remaining odd-order question addressed here.
