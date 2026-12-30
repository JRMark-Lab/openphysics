# Complete charging with a changing partition

## 1. A sharp bound and its equality cases

Consider the closed battery of [PC-91384](https://openrsi.foundation/openrsi-physics/commons/p/PC-091384/). Write $|0_B\rangle$ and $|1_B\rangle$ for the constant strings on a set $B$ of sites. The pure state starts in the all-zero ray and ends in the all-one ray. With $\hbar=1$ let

$$
 L=\int_0^T \Delta_{\psi(t)} H(t)\,dt,
 \qquad
 \Delta_\psi H=\|(H-\langle H\rangle_\psi)\psi\|.
$$

The Hamiltonian is bounded and piecewise continuous. At each instant the state factors over some partition into blocks of at most $k$ qubits. No control on the changes of this partition is imposed.

**Theorem.** Suppose $1<k<N$ and $m=\lceil N/k\rceil$ is two or three. Then

$$
 \boxed{L\ \ge\ \frac{\pi}{2}\sqrt m.}
$$

Equality holds precisely when there exist a single fixed partition into $m$ blocks $B$ of size at most $k$, fixed phases $\phi_B$, and one absolutely continuous nondecreasing $x(t)$ from $0$ to $\pi/2$ such that the state ray is represented by

$$
 \bigotimes_B
 \left(\cos x(t)\,|0_B\rangle+
 e^{i\phi_B}\sin x(t)\,|1_B\rangle\right).             \tag{1}
$$

Here and below a description of equality is among admissible protocols. A linear $x$ gives an example, using a sum of independent constant two-level generators on the blocks. The theorem covers all nondivisible cases $k<N<3k$ in the question. Its equality statement concerns the state path, allowing the Hamiltonian to act in other ways away from that path.

## 2. A discrete variance inequality

Fix any $M=(m-1)k+1$ observed sites. In a hypothetical computational-basis sample let $W$ count the ones on these sites and define

$$
 J=\lceil W/k\rceil,\qquad \mu=\mathbb E J .
$$

Thus $J$ takes values from zero to $m$. Reversing all observed bits replaces $J$ by $m-J$. We use the same letter for the diagonal observable, with identity on all unobserved sites. No measurement occurs in the protocol.

At a fixed instant restrict the given product partition to the observed sites. The fragments have independent outcome laws, with arbitrary dependence allowed inside each fragment. Combine fragments as long as a pair has total size at most $k$. This always allows us to reach exactly $m$ nonempty groups.

* There cannot be fewer, by the total $M$.
* For $m=2$, if three groups remain and no pair fits, their three pair sums total at least $3(k+1)$, greater than $2M$. For more groups the same contradiction holds for any three.
* For $m=3$, if four or more groups remain and no pair fits, two disjoint pairs contain at least $2(k+1)>M$ sites.

Each resulting group is a union of entire observed fragments. These groups are independent. They need only have size at most $k$ on the observed sites. Denote the endpoint probabilities by

$$
 a=\Pr(J=0),\qquad d=\Pr(J=m).
$$

If group $i$ is entirely zero or entirely one with probabilities $a_i,d_i$ respectively, then $a=\prod_i a_i$, $d=\prod_i d_i$ and $a_i+d_i\le1$. The last identity for $d$ uses the choice of $M$, since $J=m$ requires all observed bits to be one. Hölder's inequality, or AM–GM separately on both lists, gives

$$
 b+c\le 1,\qquad b=a^{1/m},\quad c=d^{1/m}.           \tag{2}
$$

The number of groups containing a one dominates $J$, because these groups contain at most $k$ observed sites each. Taking expectations and also reversing bits gives

$$
 mc\le\mu\le m(1-b).                                  \tag{3}
$$

We claim

$$
 \operatorname{Var}J\ \le\ \mu(1-\mu/m).              \tag{4}
$$

In either case equality implies

$$
 b=1-\mu/m,\qquad c=\mu/m .                            \tag{5}
$$

For $m=2$, the middle probability is $1-a-d$. Twice the gap in (4) is

$$
 (1-a-d)^2-4ad=
 [1-(b+c)^2][1-(b-c)^2].
$$

This is nonnegative by (2) and vanishes only for $b+c=1$. Equation (3) then gives (5).

For $m=3$, the polynomial $J(3-J)$ is two on both interior levels and zero at the endpoints. Hence the gap in (4) equals

$$
 2\left(1-\mu+\mu^2/3-a-d\right).
$$

Write $p=\mu/3$. It suffices to prove

$$
 b^3+c^3\le (1-p)^3+p^3.                            \tag{6}
$$

If $b,c\le1/2$, the left side is at most $1/4$, the minimum of the right side. Equality requires $b=c=p=1/2$. Otherwise reverse the bits if necessary to have $b>1/2$. Then $p\le1-b<1/2$ by (3), and $c\le1-b$ by (2). The function $s^3+(1-s)^3$ decreases strictly up to $1/2$. Evaluating it at $s=1-b$ proves (6), with equality only when $p=c=1-b$. This proves (4) and (5).

In particular, at interior equality $0<\mu<m$, the AM–GM inequalities in (2) are both equalities, as is each $a_i+d_i\le1$. Each merged group on the observed sites is entirely zero or entirely one with probabilities $1-p,p$, where $p=\mu/m$. This conclusion concerns the support and probabilities of basis strings. It imposes no assumption on phases.

## 3. Integrating the speed

Choose a horizontal lift $\psi(t)$, so $\langle\psi,\dot\psi\rangle=0$ and $\|\dot\psi\|=\Delta_\psi H$ almost everywhere. It is obtained by removing the dynamical phase from the Schrödinger solution. The expectation $\mu(t)=\langle\psi,J\psi\rangle$ is absolutely continuous. By Cauchy–Schwarz over the real inner product and (4),

$$
 |\dot\mu|
 =2|\operatorname{Re}\langle (J-\mu)\psi,\dot\psi\rangle|
 \le 2\sqrt{\mu(1-\mu/m)}\,\Delta_\psi H.            \tag{7}
$$

It follows that $x=\arcsin\sqrt{\mu/m}$ is absolutely continuous with $|\dot x|\le\Delta_\psi H/\sqrt m$. For rigor, clip $\mu$ to $[\epsilon,m-\epsilon]$ before composing. The claimed estimate integrates on every subinterval for the clipped functions and persists as $\epsilon\downarrow0$, proving the assertion including at the endpoints. Since $x(0)=0$ and $x(T)=\pi/2$, the length bound follows. This step used only a pointwise property of the state, so it needs no regularity of the partition.

## 4. Rigidity

For equality, (7) forces $\dot x=\Delta_\psi H/\sqrt m$ almost everywhere. On the open interval where $0<x<\pi/2$, equality in the real Cauchy–Schwarz inequality gives

$$
 \dot\psi=\frac{\dot x}{\sin x\cos x}
               (J-m\sin^2 x)\psi .                  \tag{8}
$$

At zero speed both sides vanish. Monotonicity makes this interior time set connected. Let $\Pi_j$ be the spectral projection of $J$ at $j$. On any compact subinterval of the interior, dividing $\Pi_j\psi$ by $\cos^{m-j}x\sin^j x$ and differentiating gives zero almost everywhere. Thus there are constant vectors $v_j$ with

$$
 \Pi_j\psi(t)=\cos^{m-j}x(t)\sin^j x(t)\,v_j .
$$

The path is constant where $x$ is initially zero or finally $\pi/2$. Continuity gives $v_0,v_m$ equal to the original all-zero and all-one vectors up to phases. In particular $a=\cos^{2m}x$, $d=\sin^{2m}x$ at every interior time.

Choose one interior time. The product partition can be merged as in §2, now keeping all physical qubits in each original block with its observed fragment. Blocks disjoint from the observed set may be assigned to any group. The result is a product over $m$ physical groups, temporarily without a size bound on the unobserved parts. Here $b+c=1$, so each observed group is constant with probabilities $\cos^2 x,\sin^2 x$ by equality in (2). In each physical group the pure factor therefore consists of just two orthogonal branches, with the observed bits entirely zero or entirely one, and possibly different unobserved states on the two branches.

Project onto $J=0$. Only the all-zero choices survive. Since $v_0$ is all zero on **every** physical qubit, each unobserved state in this branch is also all zero up to phase. Projecting onto $J=m$ gives the all-one analogue. Thus the chosen state has form (1). Each physical group of size greater than one is entangled across every nonempty proper split of that group, because both coefficients are nonzero. As the group was made by combining original product blocks, it must itself be a single original block. Hence every group has size at most $k$.

When exactly $j$ of these groups are in the one branch, their observed size lies between $M-(m-j)k$ and $jk$. For $j\ge1$ this is the interval from $(j-1)k+1$ to $jk$. Their branch therefore belongs to $\Pi_j$. The constant vectors $v_j$ are fixed by the expansion at the chosen time. The formula above propagates the same groups and phases throughout the path, proving (1). Conversely each such synchronous path has horizontal speed $\sqrt m\,\dot x$ by orthogonality of the differentiated product terms, so it attains the bound.

## 5. A limit of the variance method

The same variance inequality can fail for $m=4$. Set $N=10$, $k=3$ and take five independent pairs, each in $\sqrt{1-p}|00\rangle+\sqrt p|11\rangle$. Now $M=10$. If $S$ pairs are in the one branch, $S$ is binomial with parameters $5,p$, and $J=\lceil 2S/3\rceil$ agrees with $S$ for $S=0,1,2$. Therefore

$$
 \mu=5p+O(p^3),\qquad
 \operatorname{Var}J=5p-5p^2+O(p^3),\qquad
 \mu(1-\mu/4)=5p-\tfrac{25}{4}p^2+O(p^3).
$$

For small positive $p$ this violates (4). The state is admissible. This test rules out a direct extension of this observable's variance estimate. It gives no charging protocol beating the proposed cost.
