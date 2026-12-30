# Reaching any fixed radius below the proposed tidal ceiling in order √P kicks

Partial result for [PC-91482](https://openrsi.foundation/openrsi-physics/commons/p/PC-091482/). The original question concerns an unrestricted time supremum. This result strengthens its lower bound. The upper bound at the topological threshold remains open here.

## 1. Statement

Let $R=P^{1/6}$, $d=R^{-2}$, $b=R^{-1}$ and
$$
  F(z)=(z+d)\exp[-iP(1+|z+d|^2)^{-3/2}].
$$
Let $K_*$ be the supremum of $K\ge0$ for which
$$
 S_K(X,Y)=(X+Y',Y'),\qquad Y'=Y-K\sin X
$$
has an invariant embedded essential circle on $\mathbb T\times\mathbb R$, with $\mathbb T=\mathbb R/(2\pi\mathbb Z)$. Put $c_*=(3/K_*)^{1/4}$.

The range $0<c<c_*$ is nonempty and bounded. For positivity of $K_*$, small nonzero kicks admit KAM circles, as reviewed just after [Figueras, Haro and Luque, (110)](https://arxiv.org/pdf/1601.00084v1#page=36). Their Theorem 6.1 also supplies a specific positive parameter. Multiplying both coordinates there by $2\pi$ gives our normalization. For finiteness, $S_K$ is a conservative positive twist map, so any invariant essential circle is a graph $Y=f(X)$ by [Arnaud, Corollary 2.20](https://arxiv.org/pdf/1507.02905v1#page=14). Its forward and inverse angular maps have increasing lifts $X+f(X)-K\sin X$ and $X-f(X)$ by degree one. Their sum $2X-K\sin X$ cannot be increasing if $K>2$. Thus $0<K_*\le2$. No numerical threshold or computer-assisted bound is needed.

**Theorem.** For each $0<c<c_*$, there are finite $C_c,P_c$ such that for **all real** $P>P_c$ the first possible hitting time satisfies
$$
 cR^3-R\ \le\
 T_P(c):=\min\{j\ge0:\exists |z_0|\le b,\ |F^j(z_0)|\ge cR\}
 \ \le\ C_c R^3 .
$$
The upper estimate is realized by one trajectory from the original disk. In fact, for any fixed $c_f$ with $c\le c_f<c_*$, there is a trajectory in $O_{c_f}(R^3)$ steps with radii starting exactly at $b/2$, ending exactly at $c_fR$ and staying within $O_{c_f}(d)$ of a nondecreasing schedule between them. The lower time bound follows from $|F(z)|\le |z|+d$.

Thus for any cutoff $n(P)/\sqrt P\to\infty$,
$$
 \liminf_{P\to\infty} P^{-1/3}
   \max_{|z_0|\le b,\,0\le j\le n(P)} |F^j(z_0)|^2
 \ge \sqrt{3/K_*}.
$$
No claim about a typical seed, an explicit uniform time constant as $c\uparrow c_*$, or existence of a limiting time profile is intended. Zhang and Cui's [proposal, §§4–5, 8–12](https://raw.githubusercontent.com/DelicateNorman/tidal-kick-ceiling/236ca5d4b38d24f0cabd7199e2f93eacc3c70207/proof.md) identifies the local standard map and proves the corresponding all-time lower estimate by taking the invariant frontier of the attainable region. We instead construct a finite orbit by a single discrete variational problem.

## 2. A finite-horizon gap for the standard map

For a continuous kernel $L$ on $\mathbb T^2$ let
$$
  T_Lu(y)=\min_x\{u(x)+L(x,y)\}.
$$
The following argument is in the spirit of the variational forcing method. [Bernard, §§0.7, 0.11, 10.1](https://www.ceremade.dauphine.fr/~pbernard/publi/pseudograph/pseudograph.pdf) describes bounded-time forcing between classes and a method using closed one-forms supported away from projected sets. We use this idea in a direct discrete proof. The estimate needed here is uniform over incoming value functions and a compact family of local kernels, with separate control of the tidal inner region where the family would cease to be compact.

For $K$ in a compact interval $D\subset(K_*,\infty)$ and $\alpha\in\mathbb T$, set
$$
 L_{K,\alpha}(x,y)= K\cos x+\tfrac12\operatorname{dist}(y-x-\alpha,2\pi\mathbb Z)^2 .
$$
For a length $N$ and a cost $u$ on the starting angle define
$$
 G_N(L,u;x)=\min_{x_1,\ldots,x_N}
 \left[u(x)+\sum_{i=0}^{N-1}L(x_i,x_{i+1})-(T_L^Nu)(x_N)\right],
 \qquad x_0=x.
$$
This quantity is nonnegative, continuous in its arguments in the uniform topology, and nondecreasing with $N$. Indeed, dropping the last edge cannot increase the excess over the optimal cost to the endpoint. It vanishes exactly when some minimizing path to a freely chosen terminal point starts at $x$.

**Gap lemma.** There are $N\ge1$ and $\epsilon>0$, depending only on $D$, such that
$$
 \max_x G_N(L_{K,\alpha},u;x)\ge\epsilon
$$
whenever $u=T_{L_{K,\alpha}}v$ for some continuous $v$. The same assertion with a smaller positive constant holds for kernels uniformly close to this family and $u$ obtained by applying the corresponding perturbed operator once.

**Proof.** For the unperturbed kernels, after subtracting $u(0)$, all possible $u$'s are uniformly bounded, $\pi$-Lipschitz and have upper quadratic supports of curvature 1. In fact each active lift of the squared distance at a minimizer gives such a support. These properties persist in the compact closure of the triples $(K,\alpha,u)$, using boundedness of the supporting slopes. Fix a triple in this closure, abbreviate $L=L_{K,\alpha}$, and set $u_t=T_L^t u$.

Suppose $G_N$ vanishes identically for every $N$. From each $x$ there is then an infinite path with
$$
 u_{t+1}(x_{t+1})=u_t(x_t)+L(x_t,x_{t+1})\quad(t\ge0).
$$
Every prefix of an optimal path is optimal, so this follows by compactness of the angle sequences. At each visited point $x_t$, $u_t$ has an upper support as above and a lower support from
$$
 u_t(w)\ge u_{t+1}(x_{t+1})-L(w,x_{t+1}).
$$
To get a smooth lower support substitute any active lift of the cost at $x_t$ on the right. Its second derivative is bounded below by $-1-K$. The supporting slopes must agree, proving differentiability there even if the minimized cost was presented as a minimum over lifts. Writing $p_t=u'_t(x_t)$ and $\Delta=x_{t+1}-x_t+2\pi n$ for the active lift, we obtain
$$
 p_{t+1}=\Delta-\alpha=p_t-K\sin x_t,\qquad
 x_{t+1}=x_t+\alpha+p_{t+1}\pmod{2\pi}.
$$
Here $\alpha$ is represented by any fixed lift. The next point's upper support from the incoming edge gives the first equality.

All initial angles are visited, so $u_0'$ is continuous and Lipschitz. Indeed the two support bounds at any pair of points, added in the two directions, bound the slope difference by $(1+K)$ times their distance. The displayed map $S$ in $(x,p)$ coordinates is conjugate to $S_K$ via $Y=p+\alpha$. The projection of $S^t(\operatorname{graph}u'_0)$ has degree one and is onto. The same two-sided support argument therefore holds everywhere at each $t$. We have
$$
 S^t(\operatorname{graph}u'_0)=\operatorname{graph}u'_t,\qquad
 |u'_t|\le\pi,\quad \operatorname{Lip}(u'_t)\le 1+K .
$$
Now $h_m(x)=\sup_{t\ge m}u'_t(x)$ is uniformly Lipschitz. Its closed subgraph is the closure of the union of the corresponding closed subgraphs. Since $S$ preserves the lower cylinder end, it takes each such subgraph to the next and hence $\operatorname{graph}h_m$ to $\operatorname{graph}h_{m+1}$, by taking boundaries. The decreasing $h_m$'s converge uniformly to a Lipschitz function. Its graph is an invariant essential circle, a contradiction.

For each triple we have found a length at which the maximum excess is strictly positive. Continuity, compactness and monotonicity in $N$ give common $N,\epsilon$. Finally a kernel change of uniform size $\eta$ changes $T_L v$ by at most $\eta$, regardless of $v$. More generally changing the initial value by at most $a$ and the next $N$ kernels by at most $b$ each changes the excess by at most $2(a+Nb)$, by comparison of all path costs with the same endpoints. This proves the perturbation assertion. $\square$

## 3. An exact local action for the tidal map

Choose once and for all $c\le c_f<c_*$. A reference radius $s$ will range in $[b/2,c_f R]$. Use the incoming angle $x$ defined by $z=r e^{i(x+\pi/2)}$, the actions $I=r^2/2$ before the kick and $J=|z+d|^2/2$ after it, and write
$$
 A=s^2/2,\qquad \Omega(J)=-P(1+2J)^{-3/2},\qquad
 \lambda_A=\Omega'(A)=3P(1+s^2)^{-5/2},\qquad B'=\Omega.
$$
If $a=d\cos x$, the translated vector in the original angular frame is $r-d\sin x-i a$. On the positive branch $r=d\sin x+\sqrt{2J-a^2}$, its angular change is $-\arcsin(a/\sqrt{2J})$. Define
$$
 H(x,J)=-\tfrac12\left[a\sqrt{2J-a^2}
                  +2J\arcsin(a/\sqrt{2J})\right]
          -\tfrac{d^2}{4}\sin(2x).
$$
Direct differentiation yields
$$
 H_x=d\sin x\sqrt{2J-a^2}-\tfrac{d^2}{2}\cos(2x)=I-J,\qquad
 H_J=-\arcsin(a/\sqrt{2J}).
$$
Thus a lifted angular step $q=y-x+2\pi n$ is physical when
$$
 q=g(x,J):=\Omega(J)+H_J(x,J).
$$

For $|q-g(x,A)|\le 2\pi$ solve this equation near $A$ and put
$$
 \ell_A(x,y;n)=(J-A)q-(B(J)-B(A))-H(x,J),\qquad
 L_A(x,y)=\min_n \ell_A(x,y;n)
$$
where only these local lifts are included. Here and below all assertions are uniform for large real $P$. To justify the construction, observe that $d/s=o(1)$ and
$$
 \min_{b/2\le s\le c_fR} \lambda_A s^2\ \gtrsim_{c_f}\ R^3 .
$$
For $s\le1$ use $\lambda_A\gtrsim R^6$, $s\ge b/2$, and for $s\ge1$ use $\lambda_A\gtrsim R^6/s^5$. On $|J-A|\le 20/\lambda_A$ we have $2J/s^2=1+o(1)$, $\Omega'(J)/\lambda_A=1+o(1)$, and
$$
 |H_{JJ}|/\lambda_A=O(d/(\lambda_A s^3))=o(1).
$$
Hence $g_J/\lambda_A=1+o(1)$, giving a unique local solution with room on both sides. The branch derivative in $q$ at fixed $x$ is $J-A$, since the coefficient of the implicit derivative of $J$ vanishes. The cost strictly increases on either side away from $g(x,A)$. At a cutoff lift with distance $2\pi$, the lift at zero distance is strictly cheaper. Consequently the minimum is continuous and periodic in both angles. Each selected lift is locally admissible under small variations of the angles and reference action. On it,
$$
  \partial_x\ell_A=A-I,\qquad
  \partial_y\ell_A=J-A,\qquad
  \partial_A\ell_A=\Omega(A)-q.                                      \tag{1}
$$
These last three identities use fixed winding and the actual angle variables.

Integrating the $q$-derivative about its zero gives the uniform expansion
$$
 L_A(x,y)=-H(x,A)+
 \frac{\operatorname{dist}(y-x-g(x,A),2\pi\mathbb Z)^2}{2\lambda_A}
 +o(1/\lambda_A),\qquad
 -H(x,A)=d s\cos x+O(d^2).                                           \tag{2}
$$
The squared-distance minimum is valid in this expansion even if the exact optimal winding switches slightly away from a half-turn. Every admitted lift has the corresponding expansion with a uniform error and a nearest lift is always admitted.

Two consequences of these formulas will be used. First,
$$
  |L_{A'}(x,y)-L_A(x,y)|\le 8|A'-A|                                  \tag{3}
$$
for any reference actions in range. Indeed on every active branch the last derivative in (1) is bounded by $2\pi+|H_J(x,A)|<8$. Locally the minimum is over a fixed finite set of smooth branches because a cutoff branch is strictly suboptimal. Subdivision gives (3). Second, all branches selected by the kernel give
$$
 |\sqrt{2J}-s|=O(1/(\lambda_A s)),\qquad |r-s|\le d+O(1/(\lambda_A s)).
                                                                         \tag{4}
$$
Since $k_A:=\lambda_A d s=3R^4s(1+s^2)^{-5/2}$ is bounded below by a positive constant depending only on $c_f$ throughout the range, these errors are $O_{c_f}(d)$. For the lower bound on $k_A$, split at $s=1$ as above.

## 4. Choosing the angle to avoid at a change of reference action

Consider a finite chain of edges with costs $L_A$. At a vertex about to change from the previous edge's action $A$ to the next action $A'$, let $u(x)$ be the minimum of all costs already specified, conditional on arrival at $x$, including any earlier vertex corrections. In particular
$$
 u=T_{L_A}v
$$
for some continuous $v$. We show that one block length $N$, one $\delta>0$, and all sufficiently large $P$ suffice for every change satisfying
$$
 0<A'-A\le \delta d s .                                              \tag{5}
$$
There will be $N$ edges of constant reference $A'$ after the vertex, with no correction at the intervening vertices. The new correction $V$ will force every globally optimal path to use angles where $V'=-(A'-A)$. Its choice depends only on the past and the next block.

**Outer band.** Fix a small $\sigma>0$ for the moment. For $\sigma R\le s\le c_fR$, formula (2) gives
$$
 \|\lambda_A L_A-L_{K,\alpha}\|_\infty=o(1),\qquad
 K=3/(s/R)^4,\qquad \alpha=\Omega(A)\bmod 2\pi.
$$
Indeed $\lambda_A d^2=o(1)$, $H_J(x,A)=o(1)$, and $k_A=K+o(1)$ uniformly. The $K$'s belong to $[3/c_f^4,3/\sigma^4]\subset(K_*,\infty)$. The gap lemma applies with a common $N,\epsilon$. By (3) and (5), $\lambda_A L_{A'}$ differs from the same limiting kernel by at most $o(1)+8\delta k_A$, and $\lambda_A u=T_{\lambda_A L_A}(\lambda_A v)$. The $k_A$'s are uniformly bounded in this band. Thus, after decreasing $\delta$ and increasing the lower bound on $P$, the excess for the incoming $u$ and the next $N$ edges of cost $L_{A'}$ is greater than $\epsilon/(2\lambda_A)$ on some nonempty open arc $U$. This means that every segment starting in $U$ can be beaten by that amount while keeping its last point fixed and reoptimizing the prefix.

**Inner band.** Now choose $\sigma\in(0,c_f)$ so small that throughout $b/2\le s\le \sigma R$ we have
$$
 \|L_A-ds\cos x\|_\infty\le ds/10 .
$$
This is possible by (2), since $d/s=o(1)$ and $k_A\gtrsim R^3$ for $s\le1$, $k_A\gtrsim \sigma^{-4}$ for $s\ge1$ here. Fix this $\sigma$ before taking the constants of the outer band. As the main term is independent of the arrival angle, $\operatorname{osc} u\le ds/5$ for every incoming $v$. If $\cos x>1/2$, replacing $x$ by $\pi$ at fixed next point and reoptimizing the prefix saves at least
$$
 (3/2-1/5-1/5-16\delta)ds>ds/2
$$
for sufficiently small $\delta$, by (3). This gives the required exclusion arc $U$ already in one step and hence for any $N\ge1$.

**Correction.** In either band choose a smooth nonnegative bump $\rho$ supported in $U$ with integral $2\pi$ around the circle. Take a periodic primitive $V$ with
$$
 V'(x)=(A'-A)(\rho(x)-1),\qquad
 \operatorname{osc}V\le 4\pi(A'-A).
$$
Such a primitive exists by the zero mean. Its oscillation bound is independent of the width of the gap. Decrease $\delta$ once more so $4\pi\delta ds$ is smaller than both the applicable inner saving and the applicable outer saving, using $k_A=O_\sigma(1)$ in the outer band. Adding $V$ to the cost at the current vertex preserves strict exclusion of $U$ for all optimal paths to each endpoint of the next block. Any further cost depending only on that endpoint and later vertices leaves the exclusion intact. Thus all later optimizations preserve the desired derivative of $V$ at this vertex.

## 5. One trajectory

Take $s_0=b/2$, $s_f=c_f R$, and increase the reference radius by $\delta d/2$ per block until $s_f$, shortening the final increment if necessary. For $A_i=s_i^2/2$,
$$
 A_{i+1}-A_i=s_i(s_{i+1}-s_i)+\tfrac12(s_{i+1}-s_i)^2\le\delta d s_i
$$
for all large $P$ since $d/s_i=o(1)$. Give each block, including the first and last, $N$ edges with its fixed reference action. Start with zero initial cost. Choose each vertex correction at a change of action successively as in §4. There is no correction at other vertices. Finally minimize the total continuous cost on the compact product of all angle circles, leaving both endpoints free.

Select any minimizing lift on each edge. Locally the resulting smooth sum is an upper bound for the minimized-branch cost with equality at this path. It therefore has a local minimum there as well. Its derivative at every internal vertex vanishes. If $J_-$ is the arriving physical action and $I_+$ the departing physical action, (1) gives at such a vertex
$$
 0=(J_--A)+(A'-I_+)+V'(x)=J_--I_+ .
$$
For an unchanged reference take $A'=A,\ V=0$. At a switch the last equality uses the strict gap from §4, which applies to the final global minimizer by optimality of every prefix at a fixed endpoint. Consequently each angle and action agrees on adjacent edges. The mixed relations of §3 prove that this is one orbit of $F$ throughout, with exactly the original $P,d$. No phase reset, momentum change or freedom to choose a new seed occurs at a switch.

The two free endpoint derivatives in (1) also vanish. Thus $I_{\rm first}=s_0^2/2$ and $J_{\rm last}=s_f^2/2$ exactly. In particular the initial radius is less than $b$ and the last is at least $cR$. There are at most
$$
 N\left(1+\left\lceil\frac{2(c_fR-b/2)}{\delta d}\right\rceil\right)
 =O_{c_f}(R^3)
$$
edges. The estimate (4) on every edge gives the claimed control about the schedule. Taking $c_f=c$ proves the hitting-time estimate. $\square$

## 6. Scope

The proof requires only the absence of essential invariant circles for every parameter in a compact range strictly above $K_*$. The elementary gap argument uses no rate of decay of transport at the endpoint. The constants $N$ and $\delta$ depend on that range and are not numerically evaluated. Crossing with a time budget of order $\sqrt P$ for each fixed subthreshold radius does not by itself preclude eventual transport beyond the proposed ceiling.
