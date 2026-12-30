# Stability of dilute even graphs under component reweighting

Fix $0<x<\tanh K_c$, where $K_c$ is the nearest-neighbor simple-cubic Ising critical coupling in the convention $\exp(K\sum_{ij}\sigma_i\sigma_j)$. Throughout, the torus has side $L\ge3$ and the graphs $G$ are arbitrary subgraphs, including vertex deletions. On even edge sets $E$ (all degrees even, any homology) give the weight $x^{|E|}W(E)$, with $W>0$.

**Lemma.** There are $\delta_*(x),a,C>0$ independent of $L,G$ such that the following component-erasure condition suffices:

$$
|\log W(E)-\log W(E\setminus D)|\le\delta |D|,\qquad
0\le\delta\le\delta_*(x) . \tag{1}
$$

Here $D$ is any one connected component with edges, and sizes of even components count **edges**. Let $s_v$ count the edges of the component through $v$, zero for an isolated vertex. Let $Y_b$ count all edges in components of at least $b$ edges. Then, for positive integers $n,b$,

$$
\Pr_W(s_v\ge n)\le C e^{-an},\qquad
\mathbb E_W e^{aY_b/2}\le \exp(C |V(G)| e^{-ab/2}). \tag{2}
$$

The hypothesis allows nonlocal dependence between components. It does not require monotonicity, a product structure or a comparison between two edge sets differing by part of a component.

## 1. A reference coupling and a size tail

Use the free random-cluster measure on $G$ with $q=2$, $p=2x/(1+x)$, proportional to
$p^{|\omega|}(1-p)^{|E(G)|-|\omega|}2^{k(\omega)}$
where $k(\omega)$ counts all connected components, including isolated vertices. Given $\omega$, sample an even subgraph uniformly inside it. This standard coupling is discussed in [A General Coupling for Ising Models and Beyond, Proposition B.2](https://arxiv.org/pdf/2506.10765). Indeed the cycle-space dimension is $|\omega|-|V(G)|+k(\omega)$ by a spanning forest. Summing the joint weights over supersets of a fixed even graph leaves a factor $[p/(2-p)]^{|E|}=x^{|E|}$ up to normalization. We call this the reference law, $W=1$.

For the cluster $K$ of a specified vertex $v$ in $\omega$, put $k=|V(K)|$, counting **vertices**. Uniformly in $G$ and $v$, there exists $\eta>0$ with

$$
M=\sup \mathbb E_0[k e^{2\eta k}]<\infty . \tag{3}
$$

Here and below $\mathbb E_0$ includes the joint reference sampling. We derive (3) to handle winding clusters as well as deleted graphs. We use [Duminil-Copin, Raoufi and Tassion, Theorem 1.2, second bullet](https://arxiv.org/pdf/1705.03104). In a full graph-distance ball of radius $r$ in $\mathbb Z^3$ with wired boundary, the center connects to the boundary with probability at most $e^{-c_x r}$. The random-cluster parameter is $p=1-e^{-2K_{\rm I}}$ with $K_{\rm I}=\operatorname{arctanh} x<K_c$. The equality of the transition parameters follows by assigning independent signs to clusters, with the wired cluster fixed plus. Summing over bonds gives the Ising weight, and the magnetization at the center is the wired connection probability.

Conditioning on edges outside the ball can at most identify its boundary vertices. Full wiring and restoring deleted bonds give an upper bound. To see the needed monotonicity, given every other edge, the open probability is $p$ for connected endpoints and $p/(2-p)$ otherwise. Common uniform heat-bath updates on the remaining edges preserve inclusion for ordered wirings or added bonds. On a finite graph all allowed configurations communicate, giving the comparison at equilibrium.

Take $L>4r+2$. Use the ambient torus metric and choose a maximal set of centers in $K$ containing $v$ at pairwise distances $>2r$. Balls of radius $2r$ cover $K$, so there are at least $k/(4r+1)^3$ centers. Following a path in $K$ shows they are connected in the graph joining centers at distance at most $4r+1$. If $k\ge t>(4r+1)^3$, retain a connected subset of $m=\lceil t/(4r+1)^3\rceil$ centers containing $v$. Each has an open path to the boundary of its radius-$r$ ball because it connects to a different center. For a fixed set of centers these balls are disjoint. Conditioning on the outside of each ball in turn bounds the joint probability by $e^{-c_xrm}$. A depth-first traversal of a spanning tree bounds the number of candidate rooted sets by $(8r+3)^{6(m-1)}$. Choose $r$ once so that $6\log(8r+3)<c_xr$. This proves an exponential tail in $t$, and the finitely bounded $k$ for smaller tori is absorbed into the prefactor. Take $\eta$ small enough for (3).

## 2. Comparing a vertex deletion

For any subgraph $J$ of $G$, set $R_J=\mathbb E_{0,J}W(E)$, evaluating the **same** function with absent edges set to zero. In particular $R_{\varnothing}=W(\varnothing)$. We prove by induction on vertex count that for $H=G-v$,

$$
R_H\le e^\eta R_G . \tag{4}
$$

Couple the reference random-cluster graphs of $G,H$. Order the edges once. Starting at $v$, reveal an unexamined edge incident to the growing $G$ cluster, always the first available edge. In each graph use its marginal open probability conditional on its own revealed values, using the same uniform variable and treating absent edges as closed. The monotonicity just proved for conditional laws ensures inclusion. Although the next edge depends on the larger process, both marginals are correct. For each joint history the proposed continuation has the two respective conditional laws by backward induction on the number of remaining edges. The step is the law of total probability for the selected edge in each marginal.

Stop when every edge touching $K$ is examined. All cut edges are closed on both sides. No exterior edge has been examined. The exterior therefore has the same free law on $G-K$ for both continuations, since the cluster weight factors across a closed cut. Use an identical exterior sample and identical exterior even graph. Independently complete the two interior even graphs with their respective uniform cycle-space laws. This is possible since the cycle space is a direct sum across the cut.

Both full even graphs differ from the common exterior only by entire components on at most $k$ vertices and hence at most $3k$ edges. Apply (1) repeatedly. Both weights lie between $e^{-3\delta k}W_{\rm out}$ and $e^{3\delta k}W_{\rm out}$. Given the revealed history, the mean of $W_{\rm out}$ is $R_{G-K}$. By induction deleting $k-1$ vertices from $H$ costs at most $e^{\eta(k-1)}$. Therefore

$$
|R_G-R_H|
\le \mathbb E_0[2\sinh(3\delta k) R_{G-K}]
\le 6\delta M R_H ,
$$

provided $3\delta\le\eta/2$, using $\sinh u\le u e^u$ for $u\ge0$. Choose

$$
\delta_*=\min\{\eta/6,(1-e^{-\eta})/(6M)\}.
$$

Then $R_G\ge e^{-\eta}R_H$, closing (4), including the single-vertex base case. This compares the **normalized reference expectations**, so the entropy of the surrounding gas has not been discarded.

## 3. Tilting and many components

For the root tail, $s_v\ge n$ requires $k\ge n/3$. Apply the same exterior estimate and (4) to delete all $k$ vertices:

$$
\Pr_W(s_v\ge n)
\le \frac{\mathbb E_0[{\bf1}_{k\ge n/3} e^{3\delta k} R_{G-K}]}{R_G}
\le M e^{-\eta n/6}.
$$

Put $a=\eta/6$. Order vertices and assign each nonempty component to its least vertex. At vertex $v$ let $g_v=e^{a s_v/2}-1$ if $v$ is such an anchor with $s_v\ge b$, and zero otherwise. Then $e^{aY_b/2}=\prod_v(1+g_v)$ and

$$
\mathbb E_W g_v \le B_b := M e^{-ab/2}/(1-e^{-a/2}).
$$

For any specified set of $j$ distinct vertices the expectation of the product of their $g_v$ is at most $B_b^j$. Condition on the entire component of the first vertex. A nonzero contribution requires all other specified vertices to be outside it. Once the component is fixed, the rest is an even graph on the vertex-deleted graph, with weight function obtained by adjoining the fixed component. This function still satisfies (1). Induction gives the product estimate. Expanding the product over all anchors now gives at most $(1+B_b)^{|V(G)|}$, proving (2).

## 4. A strict gain without numerical Ising data

In the zero-field spin representation with all boundary spins fixed plus, identify the boundary to one vertex and sum over its common sign. The magnetization at the origin is the two-point function to this vertex, a ratio of the odd-source and even sums by expansion of $1+x\sigma_i\sigma_j$ on each bond. Every odd-source graph contains a simple path to the boundary. Delete one chosen path, leaving an even graph. For each fixed path the deletion is injective, so magnetization is at most the sum of $x^j$ over these paths of length $j$. The paths lift to simple walks stopped at their first boundary hit.

After the first step, any block of three steps following a step in direction $d$ has at most $5^3-4=121$ self-avoiding choices. Each word $w,-d,-w$ with $w$ perpendicular to $d$ closes a square and revisits the preceding vertex. Hence the path sum tends to zero as the box grows for $x<121^{-1/3}$. This proves $\tanh K_c\ge121^{-1/3}$. In the physical convention $x=e^{-2\beta}$, the sufficient threshold
$$
\beta_*=-\tfrac12\log\tanh K_c\le(\log121)/6 < (\log621)/8
$$
is strictly below the previous one since $121^4<621^3$. The three-step exclusion applies to **simple paths** in this argument. It would be invalid for the Euler trails of general even components.
