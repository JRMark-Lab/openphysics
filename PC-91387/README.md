# Pairwise pretty good measurements for mixed signals with flat individual spectra

For [PC-91387](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91387) take $N\ge3$ and list size $k=2$. We prove the proposed sharp bound for
$A_i=c\Pi_i$, where the $\Pi_i$ are arbitrary nonzero orthogonal projections on a common finite-dimensional space. Each projection is self-adjoint and idempotent. The projections need not be mutually orthogonal or commute. The common scale is $c=1/\sum_i\operatorname{rank}\Pi_i$. Thus the priors can differ, in proportion to the ranks. There is **no** restriction on the spectrum of the average state.

Both the global and the pair tests are pretty good measurements (PGMs). With the original priors in each error, the claim is

$$
e([N])\le C_N\sum_{i<j}e(\{i,j\}),\qquad
C_N=(1+\sqrt{1-2/N})^2.
$$

This leaves general weighted signals and larger lists open. Section 6 classifies all positive-error equality cases, including some with unequal priors.

## 1. A block formulation

We suppress $c$ by homogeneity. Choose an isometry $V_i$ onto the range of $\Pi_i$ and concatenate them into $V$. Put $G=V^*V=I+X$ and let $\Delta$ be pinching onto label blocks, so $\Delta X=0$. For any list $S$ its Gram matrix $G_S$ is the corresponding principal block. The PGM success contribution from label $i$ in $S$ is the squared Hilbert-Schmidt norm of the $i$th diagonal block of $\sqrt{G_S}$, by $V_S^*(V_S V_S^*)^{-1/2}V_S=\sqrt{G_S}$ using the support inverse. The total input mass is $\operatorname{Tr}G_S$. Hence the error is the squared norm of the off-block part of $\sqrt{G_S}$. All unmarked matrix norms below are Hilbert-Schmidt norms.

Write $r=N-1$, $\alpha=C_N/4$, and
$h(t)=(\sqrt{1+t}-1)^2$ for $t\ge-1$. Put $X=Q-P$ for its positive and negative parts, so $P,Q\ge0$, $PQ=0$, $P\le I$, and $\Delta P=\Delta Q$. Since $h(X)=2I+X-2\sqrt{I+X}$,

$$
e:=e([N])=\operatorname{Tr}h(X)-\tfrac14\|\Delta h(X)\|^2. \tag{1}
$$

For a pair, take a singular-value decomposition of $X_{ij}$. Each singular value $s\in[0,1]$ gives a two-by-two block with diagonal one and off-diagonal $s$. The summed pair error is therefore

$$
B_2=\tfrac12\sum_{i\ne j}\operatorname{Tr}\psi(|X_{ij}|),\qquad
\psi(s)=1-\sqrt{1-s^2}. \tag{2}
$$

We compare the global and pair errors to one scalar simplex calculation for each eigenvalue $a$ of $P$. Define
$l(a)=h(-a)+r h(a/r)$ and
$E(a)=l(a)-l(a)^2/(4N)$.
The two estimates we will prove are

$$
e-\alpha\operatorname{Tr}X^2\le\sum_a\big[E(a)-\alpha N a^2/r\big], \tag{3}
$$

$$
C_N B_2-\alpha\operatorname{Tr}X^2
\ge\sum_a\big[C_N Nr\,\psi(a/r)/2-\alpha N a^2/r\big]. \tag{4}
$$

The same quadratic term is subtracted on both sides. This is essential because the positive spectral part can be much larger than its value in the comparison simplex.

## 2. The nonlinear pair terms

For every even integer $p\ge2$ we have

$$
\sum_{i\ne j}\operatorname{Tr}|X_{ij}|^p\ \ge\ \frac{N}{r^{p-1}}\operatorname{Tr}P^p. \tag{5}
$$

Here is a block norm proof. For a positive matrix $B$ and $q=p/(p-1)\in[1,2]$,

$$
\sum_{i\ne j}\operatorname{Tr}|B_{ij}|^q\le r N^{1-q}\operatorname{Tr} B^q.
$$

Indeed set $s=q/2$. For each block column $j$, concavity of the trace power gives
$\sum_i\operatorname{Tr}(B_{ij}^*B_{ij})^s\le N^{1-s}\operatorname{Tr}((B^2)_{jj})^s$.
The nonzero eigenvalues of $(B^2)_{jj}$ are those of $B D_j B$ with $D_j$ the $j$th label projection. Sum and apply the same concavity to these $N$ matrices summing to $B^2$. This bounds the full sum by $N^{2-q}\operatorname{Tr}B^q$. The diagonal contributes at least $N^{1-q}\operatorname{Tr}B^q$ by convexity on the matrices $\sqrt B D_j\sqrt B$ with sum $B$. Subtracting gives the claim. These trace Jensen inequalities follow by working in an eigenbasis of the mean and using scalar Jensen on spectral weights.

Take $B=P^{p-1}$. Apply Schatten Hölder to the direct sums of off-diagonal blocks in $-\operatorname{Tr}XB=\operatorname{Tr}P^p$, then use the last bound. This proves (5), including the trivial zero case. Expand $\psi(s)=s^2/2+\sum_{m\ge2}c_m s^{2m}$ with $c_m>0$. Keep the first term exactly and apply (5) to each higher term. Monotone convergence includes $s=1$ and proves (4).

## 3. The global diagonal cost

Let $U$ be the block phase with distinct consecutive $N$th roots of unity on the labels. For any matrix $A$ write $A_j=U^j A U^{-j}$, with $0\le j<N$. Thus $\sum_j A_j=N\Delta A$. Set

$$
\Omega=\sum_{j=1}^{r}\operatorname{Tr}P P_j\ge0,\qquad
b=1+1/(4r).
$$

We first bound the last term of (1):

$$
\|\Delta h(X)\|^2\ \ge\ \frac1N\operatorname{Tr}l(P)^2-\frac{b^2}{N}\Omega . \tag{6}
$$

Operator convexity of $h$ (operator concavity of the square root) applied to the $r$ nonidentity conjugates gives
$N\Delta h(X)\ge h(X)+r h(-X/r)$, since $\sum_{j=1}^r X_j=-X$.
The right side equals $l(P)$ on the negative spectral subspace of $X$ and is nonnegative elsewhere. Hence
$\operatorname{Tr}\Delta l(P)\Delta h(X)\ge \operatorname{Tr}l(P)^2/N$.
Also $0\le l(P)\le bP$, since $h(-a)\le a$ and $h(a/r)\le a^2/(4r^2)$. Thus
$N\|\Delta l(P)\|^2\le\operatorname{Tr} l(P)^2+b^2\Omega$
by averaging conjugates and positivity of the trace of a product of two positive matrices. Expand $\|\Delta h(X)-\Delta l(P)\|^2\ge0$ to obtain (6).

## 4. Paying for the overlap of negative subspaces

For $t\ge0$ define $\phi(t)=\alpha t^2-h(t)$ and $\mu=2\alpha-1/2$. We claim

$$
\operatorname{Tr}\phi(Q)\ \ge\ r\operatorname{Tr}\phi(P/r)+\frac{\mu}{2r}\Omega. \tag{7}
$$

Here $\mu\ge 1/6+1/\sqrt3>2/3$ and $\phi''(t)=2\alpha-\tfrac12(1+t)^{-3/2}\ge\mu$. Let $f$ be the scalar convex conjugate of $\phi$ on nonnegative arguments, defined using $t\ge0$. Then $f(0)=f'(0)=0$ and $f''\le 1/\mu$ by inverting $\phi'$. For positive matrices $T_j$,

$$
\operatorname{Tr} f\Big(\sum_j T_j\Big)
\le\sum_j\operatorname{Tr} f(T_j)
+\mu^{-1}\sum_{i<j}\operatorname{Tr}T_i T_j . \tag{8}
$$

Indeed $g(t)=t^2/(2\mu)-f(t)$ is convex and vanishes at zero. For $S=\sum_j T_j$, the trace of $g(S)$ dominates the sum of the traces of $g(T_j)$. To see this, take $V_j=S^{-1/2}\sqrt{T_j}$ on the support of $S$. Each is a contraction with $V_j^* S V_j=T_j$ and $\sum_j V_j V_j^*$ is the support projection. Apply scalar Jensen in an eigenbasis of $T_j$ to the spectral weights of $S$ in each image vector under $V_j$, adding the missing mass at zero. This gives $\operatorname{Tr}g(T_j)\le\operatorname{Tr}V_j^*g(S)V_j$. Summation proves (8).

Take $T=\phi'(P/r)$ and $S=\sum_{j=1}^r T_j$ with conjugates as in §3. Scalar Fenchel duality in the two eigenbases gives $\operatorname{Tr}\phi(Q)\ge\operatorname{Tr} QS-\operatorname{Tr} f(S)$ (use squared basis overlaps). Since $QT=0$ and $\Delta Q=\Delta P$,

$$
\operatorname{Tr} QS=\operatorname{Tr} PT + D,\qquad
D=\sum_{j=1}^r \operatorname{Tr}T P_j.
$$

Each nonzero residue modulo $N$ occurs $r-1$ times as an ordered difference of distinct indices in $\{1,\ldots,r\}$. Thus the pair sum in (8) is $(r-1)\sum_{j=1}^r \operatorname{Tr}T T_j/2$. Moreover

$$
\mu P/r\le T\le (\mu/r+3/(8r^2))P .
$$

This follows by integrating $0\le\phi'''(t)\le3/4$ twice and using $P\le I$. Hence the cost of the pair sum in (8) is at most
$\frac{r-1}{2r}(1+\frac{3}{8r\mu})D\le D/2$.
Finally $\operatorname{Tr} PT-r\operatorname{Tr} f(T)=r\operatorname{Tr}\phi(P/r)$ by scalar equality and $D\ge\mu\Omega/r$. This proves (7).

Subtract $\alpha\operatorname{Tr}X^2$ in (1) and use (6) and (7). The coefficient of $\Omega$ is at most
$b^2/(4N)-\mu/(2r)<0$ because $b\le9/8$ and $\mu>2/3$. Discarding this nonpositive term yields (3).

## 5. Scalar finish

For $0<a\le1$ direct expansion gives

$$
E(a)=\frac rN(\sqrt{1+a/r}-\sqrt{1-a})^2,\qquad
\frac{E(a)}{Nr\,\psi(a/r)/2}=
\left(\frac{\sqrt{1+a/r}+\sqrt{1-a/r}}{\sqrt{1+a/r}+\sqrt{1-a}}\right)^2 .
$$

The unsquared ratio is one plus
$(1-1/r)a/[(\sqrt{1-a/r}+\sqrt{1-a})(\sqrt{1+a/r}+\sqrt{1-a})]$.
Both positive factors in the denominator decrease. Thus the ratio of errors is bounded by its value $C_N$ at $a=1$. At $a=0$ both errors vanish. Combine (3) and (4) to finish.

As a check, the Gram matrix with diagonal one and all off-diagonals $-1/r$ has a single negative eigenvalue $-1$ of $X$, all other eigenvalues of $X$ equal $1/r$, and the negative eigenspace is flat. Formulae (1) and (2) give exactly $E(1)$ and $Nr\,\psi(1/r)/2$. Tensoring by an identity simply multiplies both errors by its dimension before normalization.

## 6. All positive-error equality cases

If equality holds and $e>0$, the strict scalar comparison for $0<a<1$ forces $P$ to be a nonzero projection. (If $P=0$, $\Delta X=0$ forces $X=0$.) The strictly negative coefficient of $\Omega$ in the upper estimate forces $\Omega=0$. Hence the $N$ conjugates $P_j$ are pairwise orthogonal, because $\operatorname{Tr}P P_j=\|P P_j\|^2$ and differences of indices generate the same tests.

Equality must also hold in the trace Fenchel step. The strictly convex $\phi$ gives $Q=f'(S)$: in the two eigenbases every pair with nonzero squared overlap must attain scalar equality. Here $T=\phi'(1/r)P$ so

$$
Q=\frac1r\sum_{j=1}^r P_j .
$$

Write $P=WW^*$ for an isometry on an $m$-dimensional domain. Orthogonality gives $W^*U^jW=0$ for $1\le j\le r$. Fourier inversion gives $W^*D_i W=I_m/N$ for every label. Thus the maps $\sqrt N D_i W$ are isometries onto $m$-dimensional subspaces in the respective blocks. In these bases $P$ is the all-ones matrix divided by $N$, tensored by $I_m$, and zero on the unused dimensions. Its conjugates sum to the projection onto the used dimensions. Therefore $G=I+Q-P$ is the regular-simplex Gram matrix tensored by $I_m$ on the used part, plus an identity on all unused dimensions with no cross terms.

A Gram matrix determines the signal columns up to an isometry of their span. Thus, up to a change of basis, positive-error equality consists of orthogonal copies of the simplex and possibly some extra orthogonal directions exclusive to single labels. Conversely the latter directions add no error, proving equality for every such family.

## Relation to earlier bounds

[Lee and Lami, Appendix D, Proposition 7](https://arxiv.org/pdf/2609.28440v1) give the simplex lower bound for every list size. [Rødgaard, Theorem 1.1](https://raw.githubusercontent.com/FSD-roedgaard/fsd-research/eae163b3d3db884fabc7e0426cba7885360cd984/papers/candidate-list-discrimination/main.tex) proves the strict hierarchy of universal constants in [C25](https://openquantumproblems.com/p/C25). At $k=2$ his upper bound is $(1+\sqrt{1-1/N})^2$.

[Xie, Theorem 3.1](https://zenodo.org/records/23441704/files/paper.pdf) proves the sharp pair inequality and classifies equality for equally likely pure states. This is the rank-one case here. Xie also treats all list sizes when $\sum_i A_i$ is proportional to a projection (Theorem 5.1), and gives an error-dependent bound (Theorem 4.2). In particular, for normalized ensembles the sharp leave-one inequality holds if $e([N])\ge 1/N$ (Corollary 4.3).

[Physics Commons #14616](https://github.com/OpenRSI-Foundation/physics-commons/issues/14616) gives a sharp result for every list size when the whole Gram matrix has at most two eigenvalues, counting zero if present ([Theorem 1](https://github.com/gitchw/physics-commons-contributions/tree/556d2db9de71d59dc951640127f6deb8333d5e3b/pc91387)). Its Theorem 2 improves the universal upper bounds, with a gap above the simplex value. The assumption here concerns the individual weighted signals. Their nonzero eigenvalues all equal the same $c$. The full Gram matrix may have many distinct eigenvalues.

[Kolli, Theorem 1](https://hexagonmath.org/pdf/2612.08558v1) proves the sharp comparison between the optimal global error and the sum $p$ of optimal binary errors. Corollary 8 gives the same comparison for the global PGM if its normalized error is at least $1/N$. Proposition 9 shows that using the global PGM and optimal pairs can exceed $C_N$ for general weights. For the present family, $p=B_2$. Indeed, in each principal plane of two projections with overlap $s$, their difference has eigenvalues $\pm\sqrt{1-s^2}$. The binary optimum thus costs $c\psi(s)$, exactly as in (2). A common direction costs $c$ and an unpaired orthogonal direction costs zero. Global optimality is a separate question.

### A mixed example with a strictly suboptimal global PGM

Take $N=3$ on $\mathbb C^3$ and let the three projections have ranges

$$
\operatorname{span}\{e_1,e_2\},\qquad
\mathbb C u,\quad u=(e_1+\sqrt3 e_3)/2,\qquad
\mathbb C v,\quad v=(2e_1+e_2-2\sqrt3 e_3)/\sqrt{17}.
$$

Here $c=1/4$ and the priors are $(1/2,1/4,1/4)$. The lines of $u,v$ are nonorthogonal, and $\Pi_1u,\Pi_1v$ span the first range. Any common reducing projection must act by the same scalar on $u,v$ and hence on their projections onto that range. These vectors span the entire space, so the example is irreducible.

Keep $G$ unscaled as in Section 1, but restore $c$ in the probabilities. The three squared overlaps are $1/4,5/17,4/17$. The first diagonal block of $X^2$ has off-diagonal entry $2/17$ in the displayed basis. If $G$ had at most two eigenvalues, $X^2$ would be affine in $X$ and this entry would vanish. This also rules out a sum of the signals proportional to a projection.

By (2),

$$
p=B_2=\frac{3-\sqrt{3/4}-\sqrt{12/17}-\sqrt{13/17}}4 < \frac18,
$$

since each radical exceeds $5/6$. For $Y=\sqrt G$, Cauchy–Schwarz gives $e([3])=1-\|\Delta Y\|^2/4\le 1-(\operatorname{Tr}Y)^2/16$. Hölder gives $(\operatorname{Tr}G)^3\le(\operatorname{Tr}Y)^2\operatorname{Tr}G^2$. Thus

$$
e([3])\le 1-\frac4{\operatorname{Tr}G^2}
=1-\frac4{4+53/34}=\frac{53}{189}<\frac13.
$$

Kolli's Theorem 5 bounds this error by $w/(1+w)$ with $w=4p(1-p/2)$. Here $w/[p(1+w)]>(15/4)/(3/2)=5/2>C_3$, so this estimate alone leaves a gap.

Finally, write $V=WY$ in polar form. Since $V$ is onto, $WW^*=I$. For label projections $D_i$ and any unitary $R$ on the label space, the effects $WRD_iR^*W^*$ give success probability $\|\Delta(R^*Y)\|^2/4$. The PGM corresponds to $R=I$. Optimality would force the derivative to vanish along every $R=\exp(tK)$ with $K^*=-K$. Equivalently, $\operatorname{Re}\operatorname{Tr} K Y\Delta Y=0$ for all such $K$, so $[Y,\Delta Y]=0$ and hence $[G,\Delta Y]=0$.

Since $G_{23}\ne0$, the last two scalar blocks of $\Delta Y$ would agree. The columns $G_{12}$ and $G_{13}$ span the first block, forcing $\Delta Y=\delta I$. Set $O=Y-\delta I$. Then $\Delta O=0$ and $\Delta(O^2)=(1-\delta^2)I$. The trace on the first block equals the sum of the traces on the other two because the ranks are $2,1,1$. Expanding gives $2|O_{23}|^2=0$. The square matrix $H=[O_{12}\ O_{13}]$ satisfies $HH^*=(1-\delta^2)I$, so its columns are orthogonal. This gives $G_{23}=O_{12}^*O_{13}=0$, a contradiction.


## Reproduction

There is no checking program for this question. The argument uses finite-dimensional trace and spectral inequalities. Check (5) on the simplex blocks, verify the coefficient of the overlap term using $r=N-1$, and substitute $a=1$ in Section 5. The three-label example uses exact inner products only. No numerical data or software are required. See the [work log](log.md) for the research sequence.
