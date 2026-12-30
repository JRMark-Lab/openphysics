# Exact pulse transfer and the price of small tolerances

Let $T_n(\delta)$ be the infimum in [PC-91460](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91460) for $n\ge2$ masses with $0<\delta\le1/2$. Define the least uniform time coefficient
$$
 C(\delta)=\sup_{n\ge2}\frac{T_n(\delta)}n .
$$

**Theorem.** Every fixed tolerance permits transfer in linear time. In fact
$$
 \frac{64\pi}{75\sqrt{15}}
 \ \le\ \liminf_{\delta\downarrow0}\delta C(\delta)
 \ \le\ \limsup_{\delta\downarrow0}\delta C(\delta)
 \ \le\ \frac{\pi}{4}\,10^{160}.                              \tag{1}
$$
The large upper constant is inherited from an existing construction. The lower coefficient comes from an obstruction involving four low modes of a nearly uniform chain. In particular a bound uniform in $n$ cannot have a tolerance cost $o(1/\delta)$.

The positive answer to the fixed-tolerance question already follows by changing units in the [AFTD result of 16 December 2026](https://rainwangphy.github.io/aftd-platform/blog/2026-12-16-op-3551/). We give this reduction explicitly. The same project used the first two modes for a [contrast obstruction](https://rainwangphy.github.io/aftd-platform/blog/2026-12-14-op-3551-2/) under a cap on consecutive integer gaps. Below we work directly with physical transfer times. We keep track of how the same mass and spring perturbations shift several modes together, and exploit two integer combinations that eliminate the leading curvature of the unperturbed spectrum.

## 1. Transfer and the odd gaps

Let $D$ be the first-difference matrix $(Dv)_i=v_{i+1}-v_i$. Use $M=\operatorname{diag}(m_i)$ and $L=D^\top\operatorname{diag}(k_i)D$. In mass coordinates $M^{1/2}u$ the stiffness matrix $B=M^{-1/2}LM^{-1/2}$ is irreducible tridiagonal with negative neighboring entries and commutes with reversal. Write its eigenvalues as $0=\Omega_0^2<\Omega_1^2<\cdots<\Omega_{n-1}^2$. Simplicity and nonzero first components follow by forward substitution.

For clarity, the mirror criterion used in [Vaia](https://arxiv.org/abs/2008.01685) can be seen directly. For the $j$th real unit eigenvector the product of its two endpoint components is the residue of the $(1,n)$ entry of $(zI-B)^{-1}$. Its numerator is the product of all $n-1$ neighboring off-diagonal entries of $B$, and the derivative of the monic characteristic polynomial has sign $(-1)^{n-1-j}$ at $\Omega_j^2$. Hence reversal acts on that mode by $(-1)^j$.

From zero initial displacement, a velocity pulse on the first mass has nonzero projection onto every mode. Reflection gives $m_1=m_n$, so the final velocity equals the reversed pulse exactly if and only if
$$
 \ell_j=T\Omega_j/\pi\in\mathbb Z,\qquad \ell_j\equiv j\pmod 2 .
 \tag{2}
$$
Indeed the modal velocity multipliers are the cosines. In that case each positive mode has zero displacement at $T$ and the zero mode is a common translation, as allowed. Equivalently $\ell_0=0$ and all successive gaps are positive odd integers.

## 2. Changing units in the public construction

Use [the length-independent gap budget, line 363](https://github.com/rainwangphy/aftd-platform/blob/564e73c8791b2eeea370df911f515f52d3ea8846/lean/AFTD/Kb/Physics/PerfectCradleLengthIndependentGapBudget.lean#L363). In its notation the length parameter counts springs, so use $n-1$. For positive integer $Q$ and odd integer $G\ge10^{160}Q^2$ it supplies a free reflected chain with successive frequency gaps positive odd integers at most $G$, starting at frequency zero. Each of the two maximum-to-minimum component ratios is at most $1+1/Q^2$. See the definitions of [gaps](https://github.com/rainwangphy/aftd-platform/blob/564e73c8791b2eeea370df911f515f52d3ea8846/lean/AFTD/Kb/Physics/IsOddGapSymmetricSpringChain.lean), [contrast](https://github.com/rainwangphy/aftd-platform/blob/564e73c8791b2eeea370df911f515f52d3ea8846/lean/AFTD/Kb/Physics/SpringChainContrast.lean) and [stiffness](https://github.com/rainwangphy/aftd-platform/blob/564e73c8791b2eeea370df911f515f52d3ea8846/lean/AFTD/Kb/Physics/SpringChainStiffness.lean). The listed squared frequencies exhaust the generalized eigenvalues because there are $n$ distinct roots of a degree $n$ polynomial. We invoke this result as a published input.

Choose
$$
 Q=\left\lceil\sqrt{\frac{1-\delta}{2\delta}}\right\rceil,\qquad
 G=10^{160}Q^2+1 .
$$
Rescale each list of components separately so that its minimum is $1-\delta$. Then both maxima are at most $1+\delta$. If the old minima were $a,b$ for masses and springs, respectively, the new frequencies are the old ones multiplied by $h=\sqrt{a/b}$. Thus $T=\pi/h$ works by (2).

For the unit chain the frequencies are
$$
 w_j=2\sin\frac{j\pi}{2n},\qquad 0\le j<n,
$$
by the cosine modes in §3. For any allowed chain, comparison of the Rayleigh quotients and the min-max principle give
$$
 t_\delta^{-1} w_j\le\Omega_j\le t_\delta w_j,\qquad
 t_\delta=\sqrt{(1+\delta)/(1-\delta)} .
$$
In particular $h G(n-1)\ge \Omega_{n-1}\ge 2\cos(\pi/(2n))/t_\delta$. By concavity, $\cos(\pi/(2n))\ge1-1/n$. Hence
$$
 C(\delta)\le\tfrac\pi2 t_\delta G.
$$
This proves finiteness and the upper estimate in (1) since $\delta Q^2\to1/2$.

## 3. The joint first variation of the low frequencies

Write $m_i=1+\delta\mu_i$ and $k_i=1+\delta\eta_i$, so $|\mu_i|,|\eta_i|\le1$. Set $\eta_n=0$. On $((i-1)/n,i/n)$ define $b(x)=(\mu_i+\eta_i)/2$, and put
$$
 C_j(x)=\cos(2\pi j x),\qquad c_j=\int_0^1 b(x) C_j(x)\,dx,\qquad
 a_0=\frac1{2n}\sum_{i=1}^n(\eta_i-\mu_i).
$$
Uniformly over the allowed components, for each $j=1,2,3,4$ as $n\to\infty$ and $\delta\to0$,
$$
 \frac{\Omega_j}{w_j}=1+\delta(a_0-c_j)+O(\delta/n+\delta^2). \tag{3}
$$

Here uniformity matters because the unscaled eigenvalue gaps tend to zero. Let $L_0=D^\top D$, $K=D^\top\operatorname{diag}(\eta_i)_{i<n}D$, $U=\operatorname{diag}(\mu_i)$ and $S=L_0+n^{-2}I$. For $\lambda=\Omega_j^2$, the norm of $S^{-1/2}(K-\lambda U)S^{-1/2}$ is bounded by $1+\lambda n^2=O(1)$. The unperturbed normalized eigenvectors for $j>0$ are
$$
 u_j(i)=\sqrt{2/n}\cos\left(\frac{\pi j(i-1/2)}n\right).
$$
They are verified by substitution, together with the constant zero mode. On the orthogonal complement of $u_j$ the operator $S^{-1/2}(L_0-\lambda I)S^{-1/2}$ has a uniformly bounded inverse. Indeed $|w_l^2-\lambda|/(w_l^2+n^{-2})$ stays bounded below for $l\ne j$. It suffices to check the two adjacent indices by monotonicity on either side, and $n^2 w_l^2\to\pi^2l^2$ for fixed $l$ with $\lambda/w_j^2\to1$.

Write a Euclidean unit eigenvector of the generalized problem as $v=\alpha u_j+z$ with $z\perp u_j$. Its $S^{1/2}$ norm is $O(n^{-1})$ by the Rayleigh comparison. In
$$
 (L_0-\lambda I)v=-\delta(K-\lambda U)v
$$
project the preconditioned equation to the complementary subspace. The two preceding bounds give $\|S^{1/2}z\|=O(\delta/n)$, hence $\|z\|=O(\delta)$ and $|\alpha|$ stays away from zero. Taking the component along $u_j$ now gives
$$
 \lambda=w_j^2+\delta\langle u_j,(K-w_j^2 U)u_j\rangle
               +O(\delta^2/n^2).
$$
Here the mixed matrix element costs $O(\delta/n^2)$ before multiplication by $\delta$, and we used $|\lambda-w_j^2|=O(\delta/n^2)$ in the perturbation.

Taking the square root, the coefficient of $\delta$ in the frequency ratio is
$$
 \frac1n\sum_{i=1}^n
 \left[\eta_i\sin^2\frac{\pi ji}{n}
       -\mu_i\cos^2\frac{\pi j(i-1/2)}n\right]
   =a_0-c_j+O(n^{-1}).
$$
The error uses only the Lipschitz constants of the four cosines within a cell. No spatial regularity of the component lists is assumed. This proves (3).

## 4. Integer obstructions at one length scale

Set
$$
 a=\|C_2-C_1\|_{L^1(0,1)}=\frac{3\sqrt3}{2\pi},
 \qquad
 n=\left\lfloor\frac{\pi}{\sqrt{8\delta(a+\delta^{1/4})}}\right\rfloor,\quad
 d=\frac{\pi^2}{8n^2\delta}.
$$
We use sufficiently small $\delta$ so $n\ge5$. Then $d=a+\delta^{1/4}+O(\sqrt\delta)$ and $d\ge a+\delta^{1/4}$. For any chain and exact time $T$ at this length put
$$
 Y=\delta T/n,\qquad J_j=(j\ell_1-\ell_j)/2\in\mathbb Z
 \quad (j=2,3,4).
$$
Using (3) and the sine expansion for $w_j$, we have
$$
 \frac{J_j}{Y}=\frac{j}{2}
 \left(\frac{j^2-1}{3}d+c_j-c_1\right)+O(\sqrt\delta).        \tag{4}
$$
The error is independent of $T$ because it is the ratio $J_j/Y$ that is expanded. Since $|c_2-c_1|\le a$, we get $J_2/Y>0$ for small $\delta$, so $J_2\ge1$.

Three cases use the same bounded function $b$. Write $\|\cdot\|_1$ for the integral of the absolute value on $[0,1]$.

* If $J_3\le2$, then $4J_2-J_3\ge2$ and the terms in $d$ cancel. Therefore
  $$
    \frac2Y\le\|4C_2-\tfrac52 C_1-\tfrac32 C_3\|_1+O(\sqrt\delta)
           =\frac{100\sqrt5}{27\pi}+O(\sqrt\delta).
  $$
* If $J_4\ge7$, then
  $$
    \frac7Y\le10d+2\|C_4-C_1\|_1+O(\sqrt\delta),\qquad
    \|C_4-C_1\|_1=
    \frac5{2\pi}\left(\sin\frac{2\pi}5+\sin\frac{4\pi}5\right)
       -\frac{3\sqrt3}{4\pi}.
  $$
* In the remaining case $J_3\ge3$ and $J_4\le6$. Hence $2J_3+2J_2-J_4\ge2$, and again the curvature terms cancel. We obtain
  $$
    \frac2Y\le\|3C_3+2C_2-2C_4-3C_1\|_1+O(\sqrt\delta)
            =\frac{75\sqrt{15}}{32\pi}+O(\sqrt\delta).
  $$

For the integrals use $v=2\pi x$, $u=\cos v$ and average on $0\le v\le\pi$. The difference defining $a$ changes sign at $u=-1/2$. The first and third case polynomials factor as
$$
 -2(u-1)^2(3u+2),\qquad 4(1-u^2)(u-1)(4u+1)
$$
respectively. Both have mean zero, so integrate the negative part twice up to the unique interior sign change. For the second case split at $2\pi/5,2\pi/3,4\pi/5$ and use the primitive $\sin(4v)/4-\sin v$.

The first case gives a limiting lower bound $27\pi/(50\sqrt5)$ on $Y$. In the second case the lower bound is at least $7\pi/(27\sqrt3/2+8)$, using $\sin(2\pi/5)+\sin(4\pi/5)<8/5$ (the second term is $\sqrt{10-2\sqrt5}/4<3/5$). Both exceed $64\pi/(75\sqrt{15})$, the third case bound. All estimates are uniform, so taking the infimum over the exact transfer times and then the lower limit proves (1).

The proof gives an obstruction at lengths of order $\delta^{-1/2}$. It does not claim the same lower coefficient at every length or identify an optimal leading constant.
