# A strict lower bound for the Halbach peak error without a width floor

Set
$$
 u=e^{-1},\qquad a=\operatorname{artanh}u,\qquad C=-\log(1-u).
$$
For the infimum in PC-91499 we prove
$$
 \boxed{\displaystyle
 \frac{2a}{\log 2}<\liminf_{n\to\infty} nD_n
 \ \le\ \limsup_{n\to\infty} nD_n\ \le\ \frac{2C}{\log 2}.}
 \tag{1}
$$
The new assertion in (1) is **strictness on the left**, for arbitrary positive sector widths. The proof gives no explicit size of the improvement. It does not determine the exact coefficient. Section 7 gives a separate compactness theorem for the physical remanences.

Zhang and Cui derived the non-strict bounds and the averaging identity used below in their [proposal proof](https://github.com/DelicateNorman/segmented-dipole-field/blob/03f56040ac1e33d91427921ef5cf4d97f5bffc15/proof.md), §§2–3. Xie's [width theorem](https://github.com/zqxie77/physics-commons/blob/0872291187b2cbcd11d75574accb3410dde6b58e/solutions/zqxie77/PC-91499/submission/proof.md) proves sharpness under additional geometric or strength hypotheses. In §§1–6 even the jump weights can be arbitrary complex numbers of sum one.

## 1. Boundary functions and the equality test

Use $dx=d\theta/(2\pi)$, $z=e^{i\theta}$, $\widehat v(k)=\int v z^{-k}dx$ and $D=(1/i)\partial_\theta$. Rotate the magnetization by a common phase to make $b=\widehat M(2)>0$. Put $r=e^{-1/n}$. At the $n$ cuts $\xi_j=e^{i\theta_j}$ use the counterclockwise jumps to define
$$
 c_j=\frac{\xi_j^{-2}\Delta M_j}{4\pi i b},\qquad
 m_k=\sum_j c_j \bar\xi_j^k=\frac{k+2}{2b}\widehat M(k+2).
$$
The second equality holds for every integer $k$ by integration by parts. In particular $m_0=1$. Expanding the kernel $(z-w)^{-2}$ in the bore field gives the angular factor $(k+1)\widehat M(k+2)$ and the radial integral $\log 2$ for $k=0$, $(1-2^{-k})/k$ otherwise. Thus $F(0)=b\log 2$ and the peak relative vector error of a design, multiplied by $n$, is $2\|g\|_\infty/\log 2$, where
$$
 g(z)=n\sum_{k>0}w_k r^k m_k z^k,\qquad
 w_k=\frac{(k+1)(1-2^{-k})}{k(k+2)} .
$$
Here the maximum modulus principle puts the peak on the observation circle. For regular cuts and midpoint phases, $c_j=1/n$. Only multiples of $n$ survive, and their terms align at a cut. Dominated convergence using $k w_k\le1$ gives the upper bound in (1).

From now until §7 take any distinct unit points and weights with $m_0=1$. Suppose along a sequence $n\to\infty$ that $A_n=\|g\|_\infty\to A\le a$. Write
$$
 R(z)=\sum_j\frac{c_j}{1-r\bar\xi_j z},\qquad
 B(z)=\prod_j\frac{r-\bar\xi_j z}{1-r\bar\xi_j z}.
$$
Then $B(0)=u$. On the circle write $B=e^{i\beta}$ with increasing lifted phase and put
$$
 q=\beta'/n=\frac1n\sum_j P_r(z\bar\xi_j),\qquad
 P_v(z)=\frac{1-v^2}{|1-vz|^2}\quad(0<v<1).
$$
The phase goes around $n$ times, so $q\,dx$ pushes forward by $B$ to uniform measure. Also $dx$ pushes forward to $P_u\,dx$ by the mean value property for $B^p$. The coefficient bound $|1/w_k-k|=O(1)$ gives
$$
 R=1+Dg/n+e,\qquad \|e\|_2=O(1/n).                     \tag{2}
$$
For each $p\ge1$, $\int R\bar B^p dx=0$ by evaluating $B^p$ at $r\xi_j$. Integration by parts gives
$$
 \int gq\bar B^p dx\longrightarrow-u^p/p,\qquad
 \int gq B^p dx=0 .
$$
Indeed $\int Dg B^p dx=0$. Pass to a subsequence on which $\int gq\,dx\to d$. For every continuous function $\varphi$ it follows by trigonometric approximation that
$$
 \int g q\,\varphi(B)dx\longrightarrow
 \int G(z)\varphi(z)dx,\qquad
 G(z)=d+\log(1-uz).
$$
Here the log is the series at the origin. Consequently $\|G\|_\infty\le A$. The two values $G(-1),G(1)$ differ by $2a$, so $A=a$, $G(1)=-a$, $G(-1)=a$. In particular $d=-\tfrac12\log(1-u^2)$.

For $\sigma=\pm1$ put $h_\sigma=A_n+\sigma\Re g\ge0$. For continuous tests on the phase circle, the measures $h_\sigma q\,dx$ push forward in the limit to a density $a+\sigma\Re G(z)$ bounded above by $K|z-\sigma|^2$, since it is smooth with a minimum of zero at $\sigma$. We will use this quadratic vanishing repeatedly. In particular, writing $\dot P_v$ for angular differentiation, we have
$$
 \lim_{v\uparrow1}\limsup_n
 \int h_\sigma q\left(P_v(\sigma B)+|\dot P_v(\sigma B)|\right)dx=0. \tag{3}
$$
For the derivative term the limiting integral is $O((1-v)\log(2/(1-v)))$ by integrating the bound $K(1-v)|t|^3/((1-v)^2+t^2)^2$ about the contact. All limits in $n$ below follow the chosen subsequence.

## 2. Two tests with the same poles

Let $\mathcal K$ be the space of polynomials of degree less than $n$ divided by $\prod_j(1-r\bar\xi_j z)$. It is spanned by the $n$ fractions in $R$ by partial fractions. Its elements are orthogonal to $B$ times any analytic polynomial, by evaluation at the zeros of $B$. This also holds for analytic functions smooth on the closed disk by approximation. The operation
$$
 \widetilde h=B\bar z\,\bar h
$$
on the boundary maps $\mathcal K$ onto itself isometrically and is an antilinear involution, by reversing the numerator polynomial. Thus for $h,l\in\mathcal K$, $\int hl\,\bar B^{2p}dx=0$ for all $p\ge1$, as $hl\bar B^2=\bar z^2\,\overline{\widetilde h\widetilde l}$.

Define
$$
 T_v(B)=\tfrac12(P_v(B)+P_v(-B)),\quad
 R_*=\frac{1-uB}{1-u^2},\quad E=R-R_*,\quad
 \kappa=\frac{u}{1-u^2}.
$$
Here $1-uB\in\mathcal K$ by cancellation of the leading coefficient. Using the even powers in $T_v$, for $h\in\mathcal K$ one has
$$
 \int R\bar h T_v(B)\,dx=\int R\bar h\,dx,\qquad
 \int \bar R\bar h T_v(B)\,dx=\frac{\overline{h(0)}}{1-v^2u^2}.
$$
In the second identity only the mean and powers of $\bar B$ contribute. Since $1-uB$ reproduces evaluation at zero, subtraction gives
$$
 \int E\bar h\,dx=
 \left(\frac1{1-v^2u^2}-\frac1{1-u^2}\right)\overline{h(0)}
 +2i\int(\Im R)\bar h T_v(B)\,dx .                    \tag{4}
$$
For $|w|<1$ use both
$$
 k_w(z)=\frac{1-\overline{B(w)} B(z)}{1-\bar w z},
 \qquad \widetilde k_w(z)=\frac{B(z)-B(w)}{z-w}.
$$
The numerator after using the common denominator cancels the apparent extra pole in each case. Both belong to $\mathcal K$, and the first reproduces evaluation at $w$ by orthogonality. Thus the left side of (4) gives $E(w)$ and $\overline{\widetilde E(w)}$, respectively. For $w$ near the unit circle both values $h(0)$ are bounded. These formulas extend in the parameter to boundary points by continuity in the finite-dimensional space. In particular
$$
 \int |k_z(\zeta)|^2 dx(\zeta)=k_z(z)=\beta'(\theta)
 \quad(|z|=1),                                      \tag{5}
$$
by the boundary derivative of $B$. The conjugate kernel has the same norm.

## 3. The field and its reflection inside the disk

For every fixed $t>0$ and $s=e^{-t/n}$ we claim
$$
 \int\left(|E(sz)|^{1/2}+|\widetilde E(sz)|^{1/2}\right)dx\to0 . \tag{6}
$$
For $0<t\le1$ the integral is bounded by $K(1+t^{-1/4})$ uniformly in $n$.

Here are details of the estimates, including the dependence on $t$. For a finite complex measure $\lambda$, the integral over $w=s e^{i\phi}$ of the square root of the modulus of
$$
 \int \frac{d\lambda(z)}{1-w\bar z}
$$
is at most $K\|\lambda\|_{\rm TV}^{1/2}$, using normalized angular measure throughout. For positive measures the function has positive real part unless it is identically zero. Take the analytic square root, whose real part dominates its modulus divided by $\sqrt2$, and apply the mean value property. Split a complex measure into four positive parts. The conjugate denominator has the same estimate. Factors bounded by one in $w$ or in $z$ separately are harmless.

Apply (4) with either kernel to $w=s e^{i\phi}$, with $n$ large enough that $s\ge1/2$. In (2), $\Im R=-(\Re g)'/n+\Im e$, where the prime is an angular derivative. For fixed $v$ the error term costs $O_v(n^{-1/2})$ in the integral of the square root by the preceding Cauchy estimate. For each of the two Poisson kernels replace $\Re g$ in its derivative by $\Re g+\sigma A_n=\sigma h_\sigma$, and integrate by parts.

* A derivative on $P_v(\sigma B)$ produces $q\dot P_v(\sigma B)$ after division by $n$. A derivative on $B(z)$ or its conjugate in the numerator of the test costs at most $q$. In both cases the Cauchy estimate just proved bounds the integral of the square root by a constant times the square root of the integral in (3). This tends to zero in the indicated order of limits.
* A derivative on the denominator costs, before integrating in $z$,
$$
 \frac{h_\sigma P_v(\sigma B)}{n}
 \frac{|h(z)|}{|z-w|},
$$
where $h$ is the chosen kernel. For fixed boundary $z$, the squared modulus of $h(z)$ integrated in $\phi$ is at most $\beta'(\theta)$ by (5). Indeed the respective moduli as functions of $w$ are those of $k_z(w)$ and $\widetilde k_z(w)$, whose radial square means are bounded by their boundary means. Since the mean of $|z-w|^{-2}$ is $1/(1-s^2)$, Cauchy–Schwarz gives an $L^1(d\phi/(2\pi))$ bound for this term of
$$
 \frac{1}{\sqrt{n(1-s^2)}}
 \left(\int h_\sigma q P_v(\sigma B)dx\right)^{1/2}
 \left(\int h_\sigma P_v(\sigma B)dx\right)^{1/2}.
$$
The last integral is bounded uniformly because $dx$ pushes forward to $P_u dx$ and $h_\sigma$ is bounded. The first integral under a square root tends to zero by (3), and the prefactor tends to $1/\sqrt{2t}$.

These estimates and the vanishing scalar in (4) prove (6) by taking $n\to\infty$ first, then $v\uparrow1$. Holding $v=1/2$ fixed gives the stated domination down to $t=0$ from $n(1-s^2)\gtrsim t$ there.

## 4. Excluding concentration of the angular speed

We will show
$$
 \lim_{M\to\infty}\limsup_n\int_{\{q>M\}}q\,dx=0.          \tag{7}
$$
This step prevents a macroscopic fraction of the contacts from occurring on sets of arbitrarily small ordinary length. A square-root estimate alone would not justify convergence of integrals against arbitrary bounded tests.

For $j=1,2,3$ the Poisson formula gives $|q^{(j)}|\le K_j n^j q$, by differentiating the denominator factors $1-rz\bar\xi$ and their conjugates, which have modulus at least $1-r$. Fix $M\ge1$. Use a smooth cutoff $\chi=\chi_0(q/M)$ with values in $[0,1]$, zero up to argument one and one from argument two onwards. Write $\lambda=1-\chi$. Its derivatives through order three are bounded by $K_j n^j$ independently of $M$, since on the transition $q\le2M$.

For every fixed trigonometric polynomial $H$ we have
$$
 \int\chi E H(B)\,dx\longrightarrow0 .                   \tag{8}
$$
To see this, first use the **low** cutoff $\lambda$. At $s=e^{-t/n}$ with fixed $0<t\le1$, both $E(sz)$ and $\widetilde E(sz)$ are bounded by $K_{t,M}$ on $\{q\le2M\}$. For $E$ use (2), Cauchy's derivative estimate on $g$ and the radial pointwise bound $\|e\|_2/\sqrt{1-s^2}$. For $\widetilde E$ take the Poisson integral of its boundary expression $B\bar z\bar E$ and integrate the derivative in (2) by parts. A derivative on the Poisson kernel costs $O((1-s)^{-1})$ in $L^1$ before division by $n$, by its monotonicity on each semicircle. A derivative on $B$ costs $(P_s*q)(z)$ after division by $n$. This is bounded by $K_t q(z)$ since $P_s*P_r=P_{sr}\le K_tP_r$ for these radii. The error term is bounded as before. This proves the asserted bounds.

For $p\ge0$ the Poisson smoothing of $EB^p$ is its interior evaluation. For $p\ge1$, $E\bar B^p$ is the conjugate of $z\widetilde E B^{p-1}$, so the same conclusion with conjugation applies. By (6) and the preceding boundedness, the smoothed integrals against $\lambda$ tend to zero at fixed $t$. Moving the Poisson convolution onto $\lambda$ changes the original integrals by $O_p(t)$ uniformly in $n$. In detail,
$$
 \|P_s*\lambda-\lambda\|_\infty+
 n^{-1}\|(P_s*\lambda-\lambda)'\|_\infty\le K t .
$$
For either $\lambda$ or $\lambda'/n$, the symmetric second difference at offset $x$ is bounded by $K\min(1,n^2x^2)$. Integrate against $P_s$ on $|x|\le1/n$ and its complement. The claimed cost follows from (2) by integration by parts, using $\int q\,dx=1$ when the derivative hits a power of $B$. Now let $t\downarrow0$. Finally, $\int E H(B)\,dx=0$ exactly by $E(0)=0$, analyticity and orthogonality. Subtraction proves (8).

Take a nonnegative trigonometric kernel $J$ of mean one concentrating at $1$, for example a Fejér kernel. Use in (8) a real trigonometric polynomial $H$ with angular derivative $J(z)-J(-z)$. Choose its constant so that $\|H\|_\infty\le4\pi$, possible by the total integral of the absolute derivative. Since $R_*$ is bounded, $\int\chi\,dx\le1/M$, and $\int|\chi'|dx/n\le K/M$, (8) and (2) give
$$
 \limsup_n\left|\int\chi q\,\Re g\,[J(B)-J(-B)]dx\right|
 \le K/M.
$$
Indeed take imaginary parts of (8) and integrate the derivative of $\Re g$ by parts. The bound is independent of the choice of kernel after taking the limit superior. In the last integral replacing $\Re g$ by $-A_n$ in the first term and $A_n$ in the second costs at most $\sum_{\sigma}\int h_\sigma q J(\sigma B)dx$. Its limiting value tends to zero as the kernels concentrate, by §1. Also
$$
 \left|\int\chi q (J(\sigma B)-1)dx\right|\le K/M
$$
by taking a bounded periodic primitive of $J(\sigma z)-1$ and integrating by parts. We conclude $2a\limsup_n\int\chi q\,dx\le K/M$, proving (7).

## 5. From phase averages to separated contacts

Call the $n$ solutions of $B(e^{i\theta})=1$ the contacts. We show that for each $\epsilon>0$ there are fixed constants $m>0$, $M<\infty$, $c>0$ such that, for all large $n$, a set of at least $(1-\epsilon)n$ contacts $\theta_j^*$ satisfies
$$
 \begin{gathered}
 m\le q(\theta_j^*)\le M,\qquad
 |\theta_j^*-\theta_k^*|_{\rm circ}\ge c/n\quad(j\ne k),\\
 \max_j |g(e^{i\theta_j^*})+a|\to0,\qquad
 \max_j\sup_{|x|\le c}
 |E(e^{i(\theta_j^*+x/n)})|\to0 .                         \tag{9}
 \end{gathered}
$$

First, the change of variables by the strictly increasing phase gives
$$
 \frac1n\sum_{B(e^{i\theta})=1}\frac1{q(\theta)}=P_u(1).
$$
Both densities in this change of variables are continuous, so equality holds also at the specified point. This removes at most $mP_u(1)n$ contacts with $q<m$. Partition the circle into equal cells of lengths between $1/n$ and $2/n$. On each cell and its two neighbors $q$ is comparable to its value at any one point there, by $|q'|\le K n q$. A cell with a contact of speed $q>M$ has $q\ge c_0 M$ throughout. The number of contacts in a cell $I$ is at most $1+n\int_I q\,dx$. On the indicated high cells the first term is absorbed by a constant times the second for $M\ge1$. By (7) the fraction of such contacts can be made arbitrarily small. A cell containing a contact with $m\le q\le M$ has at most $K_M$ contacts, and on it and its two neighbors $q$ is bounded above and below by positive constants depending on $m,M$. This implies the required spacing by integration of $\beta'=nq$, with $c$ chosen sufficiently small.

Next we pass (6) across the circle on these moderate cells. Fix $0<d_0<1/4$ and integrate $|E|^{1/2}$ in coordinates $(\theta,t)$ with radius $e^{-t/n}$ and $|t|\le d_0$. On the inside the integral tends to zero by (6) and dominated convergence. On the outside we have the rational identity
$$
 \widetilde E(w)=B(w)w^{-1}\overline{E(1/\bar w)},
$$
obtained from the boundary formula by continuation. For $w=e^{-t/n}z$, $0<t\le d_0$, the product has
$$
 -\log|B(w)|\le K q(\theta).
$$
Indeed for each factor the squared modulus is
$$
 1-\frac{(1-r^2)(1-e^{-2t/n})}{|1-r e^{-t/n}z\bar\xi_j|^2}.
$$
It is bounded below by a fixed positive constant, using the minimum at alignment and $t\le d_0$. The subtracted quantity is at most $(K/n)P_r(z\bar\xi_j)$. This proves the log bound. Hence on the moderate cells and neighbors the exterior integral tends to zero by the reflected part of (6).

The function $E$ is analytic across this band, since its poles have radius $e^{1/n}$. The submean inequality for $|E|^{1/2}$ on disks of radius $c_1/n$ centered on a moderate cell, with fixed $c_1$ small enough, bounds the supremum on that cell by $K n$ times the integral of $|E|^{1/2}$ in $(\theta,t)$ over the cell and neighbors in the band. Here the supremum is of $|E|^{1/2}$ and the area Jacobian is comparable to $1/n$. The enlarged cells have bounded overlap. Thus, discarding $o(n)$ cells, we have $E=o(1)$ uniformly on the remaining moderate cells and within $c/n$ of each of their contacts, decreasing $c$ if necessary. For the neighborhood assertion apply the same disk estimate with centers up to $c/n$ from the cell. Only $o(n)$ moderate contacts are lost.

By (2), on each such neighborhood,
$$
 g(e^{i(\theta_j^*+x/n)})-g(e^{i\theta_j^*})
 =-i\kappa(1-u)x+O_M(x^2)+o(1),\qquad |x|\le c .              \tag{10}
$$
In fact $R_*-1=-\kappa(B-u)$ and $|B(e^{i(\theta_j^*+x/n)})-1|\le K_M |x|$. The integral of $n|e|$ on any arc of length $2c/n$ is $O(n^{-1/2})$ by (2). All little-oh terms are uniform over the selected contacts.

It remains to check the values of $g$ at these contacts. For fixed sufficiently small $\delta>0$, follow the phase from each contact through $|\beta-\beta(\theta_j^*)|\le\delta$. These disjoint intervals remain in the neighborhoods just used, because $q$ is bounded below there. On each of them (10) gives oscillation at most $K_{m,M}\delta+o(1)$. The integral of $h_+ q$ over the union is bounded by that over $|\arg B|\le\delta$, whose limiting value is $O(\delta^3)$ by the quadratic vanishing in §1. This use of an indicator is valid by approximation since the limiting density is continuous. Each interval has $q\,dx$ mass $\delta/(\pi n)$. The limsup of $n^{-1}\sum_j h_+(\theta_j^*)$ is therefore bounded by $K_{m,M}\delta+O(\delta^2)$. Letting $\delta\downarrow0$ and using $|g+A_n|^2\le2A_n h_+$, we can discard a further $o(n)$ contacts to obtain (9). In both discard steps one may use the square root of the vanishing average as a threshold. Choose the initial losses from $m,M$ below $\epsilon/2$.

## 6. A positive harmonic function has too little mass

Put $l=\kappa(1-u)=u/(1+u)$. Crucially, $l<a$ since $a>u$. For fixed $\tau>0$ the function
$$
 H_n=\Re\frac{A_n+\tau-g}{A_n+\tau+g}
    =\frac{(A_n+\tau)^2-|g|^2}{|A_n+\tau+g|^2}
$$
is positive harmonic with mean one, since $g(0)=0$. For fixed $L>0$ and $2L\tau<c$, take the disjoint arcs $\theta=\theta_j^*+\tau y/n$, $|y|\le L$, from (9). The numerator is at least $2A_n\tau+\tau^2$. By (9)–(10), the denominator is at most
$$
 \tau^2\left(\sqrt{1+l^2 y^2}+K_M\tau L^2+o_n(1)/\tau\right)^2
$$
uniformly on these arcs. Integrating over the arcs, then taking $n\to\infty$ and $\tau\downarrow0$ in that order, yields
$$
 1\ \ge\ (1-\epsilon)\frac{1}{2\pi}
           \int_{-L}^{L}\frac{2a}{1+l^2 y^2}\,dy .
$$
Letting $L\to\infty$ and then $\epsilon\downarrow0$ gives $1\ge a/l>1$. This contradiction proves (1), using designs within $o(1/n)$ of the infimum if necessary.

## 7. What bounded peak error forces on physical designs

For the actual unit magnetizations, suppose only that $A_n=\|g\|_\infty$ is bounded, with the prescribed half-strength constraint. We prove the following additional conclusions without any spacing hypothesis.

* After phase normalization the magnetizations are relatively compact in $L^2(dx)$. Every strong limit has the form $M=z^2\overline V$ where $V$ is inner, meaning bounded analytic in the disk with boundary modulus one almost everywhere, and $V(0)=b\in[1/2,1]$.
* Suppose along this subsequence that $A_n\to A$ and the counting probabilities $\lambda_n=n^{-1}\sum_j\delta_{\xi_j}$ tend weakly to $\lambda=\rho\,dx+\lambda_{\rm sing}$. Then the radial values of $Q=(V-zV'/2)/b$ exist almost everywhere and satisfy
$$
 |Q|\operatorname{artanh}(e^{-\rho})\le A\rho\quad(\rho>0),
 \qquad Q=0\quad(\rho=0) .                              \tag{11}
$$
If in addition $\lambda_{\rm sing}=0$ and $\rho$ is bounded, $V$ is a finite Blaschke product. Inequality (11) itself allows an arbitrary singular part.

### Compactness by reflection

Write $v_n=z^2\overline{M_n}$, $V_n(z)=\sum_{k\ge0}\widehat v_n(k)z^k$, and $b_n=V_n(0)$. The field coefficients give $\sum_{k=1}^{\lfloor Tn\rfloor}|\widehat v_n(-k)|^2=O_T(n^{-2})$ for each fixed $T$, since $(k+2)w_k r^k$ is bounded below on this range. On the other hand, shifting $M_n$ by $h$ changes its value on a set of length at most $n|h|$. Hence
$$
 \int |v_n(e^{i(\theta+h)})-v_n(e^{i\theta})|^2dx
 \le K\min(1,n|h|).
$$
Averaging for $0<h<1/(Tn)$ and using Parseval gives $\sum_{|k|>Tn}|\widehat v_n(k)|^2\le K/T$, since the average of $|e^{ikh}-1|^2$ there is bounded below. Thus the whole negative part tends to zero in $L^2$. The same tail bound implies
$$
 \lim_{\eta\downarrow0}\limsup_n
 \|v_n-V_n(e^{-\eta/n}\,\cdot)\|_2=0,                   \tag{12}
$$
by first choosing $T$ large and then using $1-e^{-\eta T}\le\eta T$ on the retained nonnegative modes.

Use $R_s,B_s$ for the two rational functions of §1 with $r$ replaced by $s=e^{-2/n}$. Now $R_s(z)=R(rz)$ is uniformly bounded on the closed disk by (2) and Cauchy's estimate, so $\widetilde R_s=B_s\bar z\bar R_s$ is also uniformly bounded in the disk by the maximum principle. For $|z|<1$ the reflected series gives
$$
 zV_n'(z)-2(V_n(z)-b_n)
 =2b_n\overline{R_s(1/(s\bar z))}.                    \tag{13}
$$
Indeed the right side has coefficients $-2b_n\overline{m_{-k}}=(k-2)\widehat v_n(k)$ for $k>0$ and zero constant.

Let $T_n(\theta)$ be the supremum of $\lambda_n(I)/|I|_{dx}$ over arcs centered at $\theta$, where $|I|_{dx}$ is normalized length. Then $|\{T_n>L\}|_{dx}\le K/L$. For example cover a compact subset of the exceptional set by finitely many open arcs of ratio above $L$, enlarging slightly if needed. Select disjoint arcs in decreasing order of length, discarding those that intersect a selected arc. The triples of the selected arcs cover the set and their total normalized length is at most $3/L$.

For fixed $\eta>0$, $1/2\le |z|\le e^{-\eta/n}$ and $w=sz$ we have
$$
 -\log|B_s(w)|\le K_\eta T_n(\arg z).
$$
Each factor is bounded away from zero by $(s-|w|)/(1-s|w|)\gtrsim_\eta1$. With $d=1-|w|$, its squared modulus differs from one by at most $K d/[n(d^2+|\arg(z\bar\xi_j)|^2)]$ using principal angles. Summing by arcs of radii $d,2d,4d,\ldots$ gives the claim. The reflected identity $\overline{R_s(1/\bar w)}=w\widetilde R_s(w)/B_s(w)$ now bounds the right side of (13) by a constant depending only on $\eta,L$ on rays with $T_n\le L$. Integrating the derivative of $z^{-2}(V_n-b_n)$ from radius $1/2$, where $V_n$ is bounded by its $H^2$ norm and the geometric series, bounds $V_n$ and then $V_n'$ uniformly on these ray segments.

Pass to a subsequence converging locally uniformly to $V$ by the coefficient square bound. For fixed $r_0\in(1/2,1)$ the difference between $V_n(e^{-\eta/n}z)$ and $V_n(r_0 z)$ on the good rays is at most $K_{\eta,L}(1-r_0)$ for large $n$. Together with (12) this gives convergence in measure of $v_n$ to the $L^2$ boundary values of $V$. In detail, choose $\eta$ for (12), then $L$ for the exceptional rays, then $r_0$ close to one, using also the $L^2$ radial convergence of $V$ by Parseval. Finally let $n$ increase. Unit modulus gives $|V|=1$ almost everywhere and strong $L^2$ convergence. The Poisson representation then bounds $V$ by one in the disk. The center condition gives $V(0)=\lim b_n\ge1/2$.

### Local restriction with possible singular cut counts

We adapt Xie's local Blaschke test. With $B$ at the original radius $r$, its limit on compact subsets is
$$
 W(z)=\exp\left(-\int\frac{1+z\bar\xi}{1-z\bar\xi}\,d\lambda(\xi)\right).
$$
This follows by expanding each log factor to first order in $1/n$ with uniform $O(n^{-2})$ remainder on compact subsets. Thus $|W|$ has radial limit $e^{-\rho}$ almost everywhere by Poisson differentiation of measures, and $W$ itself has radial values almost everywhere by the same theorem applied to its bounded boundary function. Also $q\,dx$ converges weakly to $\lambda$.

Pass to weak measure limits $\nu_p$ of $gq\bar B^p dx$ simultaneously for all integers $p$. For $p>0$ their Poisson extensions are
$$
 \mathcal P\nu_p(z)=-\overline{Q(z)W(z)^p}/p,\qquad
 \nu_{-p}=0 .                                           \tag{14}
$$
Here $\mathcal P$ denotes harmonic extension from the boundary. To see this, test first against $z^l$ with fixed integer $l$. Integration by parts as in §1 reduces the first expression to $p^{-1}\int (R-1)z^l\bar B^p dx+o(1)$. If $d_j=[z^j]B^p$, evaluation at $r\xi_j$ gives
$$
 \int (R-1)z^l\bar B^p dx
 =-\sum_{-l\le k\le0} r^k m_k \bar d_{k+l}.
$$
Indeed adding the missing terms to the positive modes gives the conjugate series at each zero times the appropriate power of $r\xi_j$. Only fixed nonpositive moments occur on the right. They converge to $\overline{[z^{-k}]Q}$ by compactness and the jump formula. This proves the first identity in (14) on Fourier coefficients. With $B^p$ instead only finitely many fixed positive modes of $R-1$ can contribute, all tending to zero by (2). This proves the second identity. No bound on the total variation of the jump weights entered this argument.

By (14) with $p=1$ and Poisson differentiation, $QW$ has finite radial values almost everywhere. Since $|W|=e^{-\rho}>0$ almost everywhere the same holds for $Q$. For each $v<1$ and phase $\alpha$, the weak limit of
$$
 gq\big[P_v(e^{-i\alpha}B)-P_v(-e^{-i\alpha}B)\big]dx
$$
is dominated in total variation by $2A\lambda$. Indeed $q B^{\pm p}dx$ tends weakly to zero for fixed $p>0$ by integration by parts, so each positive kernel against $q\,dx$ tends to $\lambda$. The kernel series converge absolutely, and the limits $\nu_p$ have uniformly bounded total variation. Taking absolutely continuous parts and using (14) yields
$$
 |Q|\left|\sum_{p\ge1,\ p\ {\rm odd}}
          \frac{(ve^{i\alpha}\overline W)^p}{p}\right|\le A\rho .
$$
Take a countable dense set of parameters first to obtain a common full-measure set. Align phases pointwise and let $v\uparrow1$ to obtain (11).

If $\lambda=\rho\,dx$ with $\rho\in L^\infty$, then $|\nu_1|\le A\lambda$ makes $QW$ bounded in the disk by (14). There $|W|\ge e^{-\|\rho\|_\infty}$, so $Q$ is bounded and $V'$ is bounded by its defining equation away from zero and by analyticity near zero. Thus $V$ extends continuously to the circle with modulus one everywhere. Its zeros stay in a compact subdisk. Dividing out the finitely many Blaschke factors leaves a constant phase by the maximum principle applied also to the reciprocal.
