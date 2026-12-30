# A finite copy cutoff uniform in displacement for mixed Gaussian probes

## 1. Statement

Consider [PC-91212](https://github.com/OpenRSI-Foundation/physics-commons/issues/10882) with $\nu>1$. At the operating point the twice-ordinary covariance is $\nu I_2$, with nonzero real symmetric derivative $H$. For $m$ identical modes the derivative is $H_m=I_m\otimes H$. Concentrate the mean derivative by a real orthogonal mixer. Write $u=\sqrt m\,v$ for the resulting mean derivative on mode one, with zero derivative on the remaining modes. In comparing dimensions **keep $u$ fixed**. Thus, for seeds $M>0$ with $M+i\Omega_m\succeq0$ and normalized precision $K=\nu(\nu I+M)^{-1}$,
$$
 G_m(u)=F_m(\nu,u/\sqrt m,H)
 =\frac1{2\nu^2}\sup_M\left\{
 4\nu u^\top K_{11}u+\operatorname{tr}[(K H_m)^2]\right\}.
$$
Here $K_{jl}$ denotes a two-by-two mode block, $\Omega_m$ has the usual symplectic blocks, and homodyne limits are allowed. Set
$$
 C=G_1(0),\qquad E_m(u)=G_m(u)-G_1(u)-(m-1)C.
$$
Appending an optimal dark measurement makes $E_m$ nondecreasing in $m$, and $E_1=0$.

After a possible sign change and a common rotation, write $H=\operatorname{diag}(h_1,h_2)$ with $h_1\ge |h_2|$. Define
$$
 P=h_1^2,\quad q=h_2^2,\quad L=(h_1-h_2)^2,\quad
 C_*=2\nu^2 C,\quad \delta=C_*-P.
$$
Thus $\delta\ge0$ is the covariance gain over a homodyne along the stronger principal axis, in the scaled units above. All quantities needed for the cutoff are one-mode data. Put
$$
 B=\frac{(L-4\delta)_+^2}{16L}
 \quad(L>0),\qquad B=0\quad(L=0).
$$

**Theorem.** For every total mean derivative and every finite number of copies,
$$
 0\le E_m(u)\le \frac{B}{2\nu^2}. \tag{1}
$$
If $\delta>0$, a strict step $E_m(u)>E_{m-1}(u)$ is possible only for odd $m\ge3$ satisfying
$$
  \frac{m-3}{2}\delta < B.
 \tag{2}
$$
In particular the following consequences hold.

* If $\delta\ge L/4$, concentration is optimal in every dimension at every displacement.
* For fixed $\nu,H$ with $\delta>0$, the sequence $E_m(u)$ is constant once $m\ge 3+2B/\delta$. More precisely one need only check the largest odd index allowed by (2), taking index one if the set is empty. This choice is independent of both magnitude and direction of $u$. If $\delta=0$ the earlier reduction of [Titov, theorem, part 3](https://github.com/DTitovAI/physics-commons-research/blob/2ccdd12d51ecc397a4c5c5075c881e1adbe46299/pc-91212/proof.md) gives constancy from index three.
* At all noises and in all directions, the possible excess in the original units is at most $L/(32\nu^2)$.

The cutoff gives a finite-dimensional reduction, with no decision claimed here for all the remaining odd indices. In particular, constancy of $E_m$ by itself allows a positive excess. The distinction from a large-copy result at fixed single-copy $v$ is material since $v=u/\sqrt m$ tends to zero in the comparison.

## 2. Pure seeds and an input on strict steps

We recall the pure-seed description used in [Yu, §§2–3](https://github.com/hmyuuu/OP/blob/20bd65ab0d073816a93ca868bc7482e28bd2093f/problems/pc-091212-mixed-gaussian-displacement/proof.md) and [Titov, §2](https://github.com/DTitovAI/physics-commons-research/blob/2ccdd12d51ecc397a4c5c5075c881e1adbe46299/pc-91212/proof.md). Williamson decomposition gives a smaller pure seed. Enlarging it amounts to adding parameter-independent noise to the outcome, which contracts Fisher information by conditional expectation of the score. A pure seed has reciprocal eigenvalue pairs in an orthogonal symplectic basis. Hence the compact closure of its normalized precisions consists of
$$
 K=O\bigoplus_{i=1}^m\operatorname{diag}(a_i,b_i)\ O^\top,\qquad
 a_i=\frac{\nu^2}{\nu^2+y_i},\quad b_i=\frac{y_i}{1+y_i},
 \qquad 0\le y_i\le\nu . \tag{3}
$$
Here $O$ is the real form of a complex unitary $U$, with each entry represented by its modulus times a rotation. We have $1\ge a_i\ge b_i\ge0$, and $y_i=0$ is homodyne. The supremum is a maximum in this closure.

For any symmetric scalar atom $k$ with eigenvalues $a\ge b$ from (3), direct expansion gives
$$
 \operatorname{tr}[(kH)^2]
 =q\operatorname{tr}k^2+(P-q)(k^2)_{11}-L k_{12}^2
 \le Pa^2+qb^2.
$$
Alignment attains the upper bound. Thus
$$
 C_*=\max_{0\le y\le\nu}
 \left\{P\left(\frac{\nu^2}{\nu^2+y}\right)^2+
         q\left(\frac{y}{1+y}\right)^2\right\}. \tag{4}
$$

We use one structural input from [Titov, parts 1 and 4, §§4–5](https://github.com/DTitovAI/physics-commons-research/blob/2ccdd12d51ecc397a4c5c5075c881e1adbe46299/pc-91212/proof.md). In this same model no even step is strict. If the scalar covariance optimizer is a unique nonsingular precision, a strict step at $m\ge2$ forces at least $(m-1)/2$ homodyne parameters in a compact pure optimizer. The change of units in (3) preserves both the optimizing seeds and the count of such parameters.

## 3. Clipping the off-diagonal at fixed spectrum

For any $K$ as in (3), let $k_{ji}$ be the rotation of $\operatorname{diag}(a_i,b_i)$ by the phase of $U_{ji}$, arbitrary at a zero entry. Then
$$
 K_{jj}=\sum_i |U_{ji}|^2 k_{ji},\qquad
 (K^2)_{jj}=\sum_i |U_{ji}|^2 k_{ji}^2 .
$$
The weights sum to one in each row and each column. In the bright row abbreviate
$$
 p_i=|U_{1i}|^2,\qquad
 k_{1i}=\begin{pmatrix}x_i&z_i\\z_i&a_i+b_i-x_i\end{pmatrix},
 \qquad \bar z=\sum_i p_i z_i .
$$
Write $\delta_i=C_*-Pa_i^2-qb_i^2\ge0$. The joint covariance score is exactly
$$
 \sum_{j,i}|U_{ji}|^2
 \left\{q\operatorname{tr}k_{ji}^2+(P-q)(k_{ji}^2)_{11}\right\}
 -L\sum_{j,l}((K_{jl})_{12})^2. \tag{5}
$$
This follows by expanding in principal axes, as in [Titov, (12)](https://github.com/DTitovAI/physics-commons-research/blob/2ccdd12d51ecc397a4c5c5075c881e1adbe46299/pc-91212/proof.md). Keep just the term $\bar z^2$ in the last sum and upper bound each term in braces in the dark rows by $C_*-\delta_i$.

For the bright comparison, choose $\epsilon\in\{-1,1\}$ so that $\epsilon\bar z\ge0$. There is $s\in[0,1/2]$ satisfying
$$
 w_i=\min(s,|z_i|),\qquad \sum_i p_i w_i=|\bar z|.
$$
Indeed $|z_i|\le (a_i-b_i)/2\le1/2$ and continuity and the triangle inequality give this choice. For each $i$ use scalar precisions at the original eigenvalues, now with fixed off-diagonal $\epsilon w_i$. The two possible first diagonal entries are
$$
 \frac{a_i+b_i}2\ \pm\
 \sqrt{(a_i-b_i)^2/4-w_i^2}.
$$
They bracket $x_i$ because $w_i^2\le z_i^2$. Choose probabilities giving first diagonal mean $x_i$, using a single point for a repeated root. Both choices are rotations of the same diagonal matrix. The average precision over the choices and $i$ is exactly $K_{11}$. This preserves the mean score. For each $i$ the term in braces in (5) is also preserved on average since
$$
 (k^2)_{11}=(a_i+b_i)k_{11}-a_i b_i.
$$
The change in the penalty is determined solely by the variance of the $w_i$. We average scores of scalar seeds, each bounded by the scalar optimum. This requires no formula for the Fisher information of a statistical mixture.

Subtract $2\nu^2[G_1(u)+(m-1)C]$ from the scaled joint score of this particular seed. Our comparison bounds the result by
$$
 L\operatorname{Var}_p(w)-\sum_i(1-p_i)\delta_i. \tag{6}
$$
The interval $[0,1/2]$ gives $\operatorname{Var}_p(w)\le1/16$. Keeping both signs of the original off-diagonals would instead give a variance estimate on an interval of length one.

## 4. The forced cost of homodyne columns

Suppose there are $h\ge1$ homodyne columns. Each of these columns has $\delta_i=\delta$, and their combined weight is at most one. In particular the loss in (6) is at least $(h-1)\delta$. To gain a sharper estimate, first **pool** all the homodyne atoms. Their eigenvalues are identical. Replace their clipped $w_i$ by the common weighted mean in that group, and the $x_i$ by their corresponding mean. This is feasible since the disk
$$
 (x-1/2)^2+w^2\le1/4
$$
is convex, and the two-root construction above realizes every point of it in expectation. Zero total weight needs no comparison. This replacement preserves the required linear terms and can only decrease variance. From now on $p$ denotes the **total** homodyne weight. The discarded loss in (6) is at least $(h-p)\delta$.

For $p\ge1/2$, the variance of the pooled list is at most $p(1-p)/4$. Indeed variance is convex in its list of values with weights fixed, so it is bounded by its largest value at a vertex of the interval box. At such a vertex the endpoint containing the pooled value has mass at least $p$. For $p\le1/2$ use $1/16$. With $t=\min(1-p,1/2)$, (6) is therefore bounded by
$$
 -(h-1)\delta+\frac L4 t(1-t)-\delta t
 \le B-(h-1)\delta. \tag{7}
$$
The last inequality maximizes a scalar quadratic over $0\le t\le1/2$ and includes $L=0$.

Assume first $\delta>0$ and a unique covariance optimizer. It is nonsingular by (4). At any strict step the input from §2 and (7) imply
$$
 0< 2\nu^2 E_m(u)\le B-\frac{m-3}{2}\delta . \tag{8}
$$
For $\delta>0$ without uniqueness, perturb $P$ upwards, keeping $q$, the principal axes and the sign of $h_2$ fixed. The convex maximum in (4) is differentiable at arbitrarily close larger values of $P$. At each such point all maximizing slopes $a^2$ coincide and so $y$ is unique. Since $P>q$ after perturbation the maximizing precision is unique by the alignment bound, including the case $a=b$. Every fixed-dimensional optimum varies continuously by the compact formula (3). The original strict step persists under small perturbations, so (8) passes to the limit. It gives (2). For any dimension either there was no strict step or the last one has the same excess as the current dimension, proving (1) when $\delta>0$. For $\delta=0$, (6) already proves (1). This finishes the theorem.

## 5. A high-noise domain and a transition test

The unsqueezed scalar seed gives $C_*\ge(P+q)\nu^2/(\nu+1)^2$. Thus whenever $q>L/4$ the concentration identity holds for all
$$
 \nu\ge\frac{\sqrt{P+L/4}}{\sqrt{P+q}-\sqrt{P+L/4}} .
$$
This includes every fixed signed ratio $h_2/h_1>1/3$ at sufficiently large noise. The result permits all displacements including transitions between different optimal scalar seeds.

Here is an explicit distinction from the single-tangent certificate of [Yu, Theorem D and (8)](https://github.com/hmyuuu/OP/blob/20bd65ab0d073816a93ca868bc7482e28bd2093f/problems/pc-091212-mixed-gaussian-displacement/proof.md). Take
$$
 H=\operatorname{diag}(1,1/2),\qquad \nu=12 .
$$
Then $\delta\ge 11/169>1/16=L/4$. For every sufficiently small positive angle $\varphi$ of $u$ to the first axis, there is a strength $\lambda=4\nu\|u\|^2$ in $(0,10)$ where two scalar optima have **different** off-diagonals. Therefore no common tangent in that certificate is exact there. Indeed in our units the scalar score $f(k)$ in the tangent test is replaced by $f(k)+L(k_{12}-b)^2$ with one common real $b$. For two different optimal off-diagonals this increases the supremum by at least $L$ times one quarter of their squared separation, for every $b$.

To verify the transition, parameterize an atom by $y$ from (3) and by the angle $\theta$ of its major axis, modulo $\pi$. Write $a=a(y),b=b(y)$, $\Delta=P-q$. The scaled scalar score is
$$
 f=Pa^2+qb^2-\Delta(a^2-b^2)\sin^2\theta
 -L(a-b)^2\sin^2\theta\cos^2\theta
 +\lambda[a\cos^2(\varphi-\theta)+b\sin^2(\varphi-\theta)]. \tag{9}
$$
At $\varphi=0$ the major axis is optimally aligned. At $\lambda=0$ the homodyne is strictly suboptimal. At $\lambda=10$ it is uniquely optimal, since for $y>0$
$$
 \frac{Pa^2+qb^2-P}{1-a}
 \le \frac14\frac{y(144+y)}{(1+y)^2}
 \le \frac14(36+1)<10 .
$$
For $\varphi=0$ and $y=0$ the unique maximizing angle at each fixed $\lambda\in[0,10]$ is zero modulo $\pi$. There $\partial_y f=-(2+\lambda)/144<0$. By continuity and compactness there are $\varepsilon>0$ and an angular neighborhood of zero such that for every sufficiently small $|\varphi|$, $0\le y\le\varepsilon$ and $0\le\lambda\le10$, every maximizing angle at fixed $y$ is in that neighborhood, and $\partial_y f<0$ throughout the neighborhood on these parameter ranges. Thus no global maximizer has $0<y\le\varepsilon$. The maxima on $y=0$ and on $\varepsilon\le y\le12$ are continuous in $\lambda,\varphi$. Their ordering reverses between 0 and 10 for all sufficiently small $|\varphi|$, yielding a tie.

Suppose some such ties have coincident off-diagonals along a sequence $\varphi\downarrow0$. Pass to a subsequence where the tied parameters and strength converge. At the limiting tie $0<\lambda<10$, and the finite optimizer has $y\ge\varepsilon$. It cannot have $y=12$, since at $\varphi=0$ the derivative of the aligned score there is $(2(P-q)a+\lambda)a'<0$ using $b'=-a'$. Both optimizing angles tend to zero modulo $\pi$. For either branch the angle equation from (9) reads
$$
 \lambda\sin 2(\varphi-\theta)
 =[\Delta(a+b)+L(a-b)\cos 2\theta]\sin 2\theta.
$$
It gives, with parameters on the right evaluated at their limits,
$$
 \frac{k_{12}}{\varphi}\ \longrightarrow\
 \frac{\lambda(a-b)}{\lambda+\Delta(a+b)+L(a-b)} .
$$
For example, expand the left sine of the angle equation as a difference and solve for $\tan 2\theta$. This limit is strictly smaller for the finite atom than for $(a,b)=(1,0)$, since $\lambda(1-a+b)+2\Delta b>0$. This contradiction proves the asserted separation.

The transition argument distinguishes the new region from the common-tangent test. It does not assert that any coupled measurement improves the scalar optima. On this region (1) rules out such an improvement.
