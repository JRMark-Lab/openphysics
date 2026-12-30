# Counting possible cancellations at late deadlines

Use the notation of the [interval proof](proof.md). The arguments here apply to arbitrarily late deadlines. Throughout, $A,B$ are fixed and $A/B$ is irrational. Put
$$
x=(m+1)A/T,\qquad T=(m+1)A+(n+1)B.
$$

**Theorem.** Fix any compact interval $I$ and any $h>0$. Among combinations with $R<T<R+h$ and $x\in I$, at most $O_{A,B,I,h}(1)$ can fail to be corners, uniformly as $R\to\infty$. More precisely, possible failures lie within bounded distance in the $(m,n)$ plane of finitely many rays determined by $I$. Outside those strips the sign is also determined. The bound counts candidates for cancellation. It gives no example of cancellation.

## 1. The profile and a uniform error estimate

We use the current estimates and limiting profile of [Zhang and Cui](https://github.com/DelicateNorman/common-force-rods/blob/8bec70b80c0f3aaca8d736f57cf94e2498de1f4c/proof.md), §§10–12. Write $\chi=\mathbf 1_{(0,1)}$, $b(x)=(1-|x|)_+$, and
$$
(Kv)(x)=\int_0^1 v(t-x)\,dt,\qquad K^2v=b*v.
$$
Their profile is $H=2\chi+W$, with $W$ continuous, symmetric about $1/2$, tending to zero at both ends and strictly positive on $[0,1]$. It satisfies
$$
H-b*H=2\chi-b(x)-b(1-x),\qquad
W-b*W=W_0=2b*\chi-b(x)-b(1-x).                 \tag{1}
$$
We strengthen their local uniform convergence, for $m,n\ne-1$, to
$$
\left|\frac{T^2}{AB}r_d-H(x)\right|\le C/T .              \tag{2}
$$
Constants can depend on the periods. No Diophantine estimate on their ratio will be needed.

Use the normalized divergence-free current $f$ of §10 of the source with $f_{00}=1$. Other than at $(0,0)$ it is a potential difference. On the nonzero rows and columns put $x_i=iA/T$, $y_j=jB/T$ and write
$$
P_i+Q_j=T^2 f_{ij}/(AB),\qquad 0\le x_i+y_j\le1,\quad ij\ne0 .
$$
We specify the inputs from the original estimates. The nonzero axial entries satisfy $f_{i0}=-A/T+O(T^{-2})$ and $f_{0j}=-B/T+O(T^{-2})$ when present. Off the axes
$$
 |P_i+Q_j|\le C\exp(-c|x_i|).                              \tag{3}
$$
Here one needs the edge estimate throughout the strip. On compact ranges it follows from the common-neighbor estimates in §10. Outside, the proof of (18) in §12 bounds a single edge by $C\sqrt{E_{\rm loc}}/T$ before scaling, and the tail energy decreases geometrically per interval of row length $T$. This argument uses no requirement that the particular edge be extreme. Swapping rows and columns treats the other end.

Extend $P_i,Q_j$ to functions by using the nearest **nonzero** grid point on their respective grids, retaining ties at the left, with the indicator restored at its exact jump:
$$
P(u)=P_i-\chi(x_i)+\chi(u),\qquad Q(v)=Q_j-\chi(y_j)+\chi(v).
$$
We use these formulas even at $0$ and $1$. For large $T$ the functions are bounded. Indeed, nearby row points at distance at most $1/2$ have a common nonzero column, so (3) bounds the difference of their potentials by an exponential at that position. Chaining steps of lengths between $1/4$ and $1/2$ away from the origin, with a possible shorter last step, gives a summable bound in either direction. The column argument is identical. An additive normalization fixes the two constants. Also (3) extends with a larger constant to grid pairs where $x_i+y_j$ misses $[0,1]$ by at most $2(A+B)/T$. Shift the column inward to a neighboring admissible nonzero grid point and compare the two columns through a common row.

We claim
$$
 |E_P(u)|+|E_Q(u)|\le (C/T)e^{-c'|u|},\qquad
 E_P=P+KQ-\chi,\quad E_Q=Q+KP-\chi .                       \tag{4}
$$
To see this, fix the nearest row $i$ to $u$. For $m,n\ne-1$, no nonzero point of either grid equals $1$ by irrationality. The unweighted mean of $P_i+Q_j$ over its nonzero column neighbors is $\chi(x_i)+O(T^{-1})\chi(x_i)$, by zero row sum, the axial estimate and degree $T/B+O(1)$. Compare this mean to the integral of $P_i+Q(v)$ over $[-u,1-u]$. Interior nearest-grid cells have width $B/T$ with only a bounded number of exceptions due to endpoints, the missing zero and the discontinuities of $\chi$. Moving $x_i$ to $u$ changes the two integration limits by $O(T^{-1})$. The total discrepancy of the cell weights from uniform weights on the neighbors is $O(T^{-1})$, counting all unmatched cells. The values being averaged are $O(e^{-c'|u|})$ by the extended (3). Indicator corrections cost $O(T^{-1})$ on a bounded range and vanish outside it. Subtracting $\chi(x_i)$ gives precisely $E_P(u)$. The other estimate follows with the grids interchanged.

Set $H_T(u)=P(u)+Q(1-u)$. By the extended (3) this function decays exponentially, and it evaluates to $T^2r_d/(AB)$ at the specified $x$. Eliminating the two functions as in (1) gives
$$
(I-b*)H_T=2\chi-b(u)-b(1-u)+E,\quad
 E(u)=(E_P-KE_Q)(u)+(E_Q-KE_P)(1-u).
$$
Thus $\|E\|_\infty+\int(1+u^2)|E(u)|\,du=O(1/T)$. Both its integral and its first moment vanish. This follows from the equation for $H_T$, since $b$ has mass one and mean zero and the explicit forcing also has zero mass and first moment.

Use the Fourier transform with kernel $e^{-iku}$. Then $|\widehat E(k)|\le (C/T)\min(k^2,1)$ and $\widehat b(k)=(\sin(k/2)/(k/2))^2$. The inverse transform $L$ of
$$
 \frac{\widehat b(k)}{1-\widehat b(k)}\widehat E(k)
$$
exists as an absolutely convergent integral of norm $O(T^{-1})$, using the second-order zero in the denominator at zero and quadratic decay at infinity. It tends to zero at infinity, and $L=b*(E+L)$ by Fourier inversion. Hence $H_T-H-E-L$ is a bounded decaying solution of $v=b*v$. The equation makes it continuous and the maximum principle forces it to vanish. This proves (2), including arbitrarily close approaches to either jump from either side.

## 2. Simple zeros beyond the first two exterior cells

Put $s(z)=\sin(z)/z$, $\tau=2u-1$ for the real profile coordinate $u$. By (14) in the source,
$$
 W(u)=\frac2\pi \int_{\mathbb R} e^{i\tau z}
     \frac{s(z)^2(s(z)-\cos z)}{1-s(z)^2}\,dz .
$$
For $u>1$ close the contour upwards with rectangle sides $\pm N\pi$ and height $N\pi$. The horizontal side tends to zero because $|s|$ tends uniformly to infinity there and $\tau>1$. On a vertical side, for $0\le y=\Im z\le N\pi$, $\Re(s(z)^2)\le0$, since $\sin z$ is imaginary there. Thus the integrand is bounded by $C e^{-(\tau-1)y}$, and tends pointwise to zero as $N$ increases. The singularity at zero is removable.

The poles in the first quadrant are $z_j=a_j+i b_j$, $j=1,2,\ldots$, with $s(z_j)=(-1)^j$. Indeed, setting $\gamma(y)=\arccos(y/\sinh y)$ gives
$$
 a_j=j\pi+\gamma(b_j),\qquad
 \cosh b_j\sin\gamma(b_j)-\gamma(b_j)=j\pi .
$$
These follow by equating real and imaginary parts in $\sin z=\pm z$. The function on the left of the second equation increases from zero to infinity, since $\gamma'>0$ and $\cosh y\cos\gamma(y)=y\coth y>1$. There are no other poles in the upper half-plane except $-\overline z_j$. Each pole is simple, as $\cos z=\pm1$ and $\sin z=\pm z$ together would require $z=0$. Using $s-\cos z=-zs'$ gives residue $z_j s(z_j)/2$ for the quotient. Pairing the residues gives
$$
 W(u)=-4\sum_{j\ge1}(-1)^j\Im(z_j e^{i\tau z_j}).          \tag{5}
$$
This also gives exponential decay at either end, by symmetry. In fact $\sinh b_j\le|z_j|\le\cosh b_j$ and $\cosh b_j\ge a_j>j\pi$. The series and its differentiated series converge absolutely for $\tau\ge5$.

For $\tau\ge5$ use the two components
$$
 \left(W,\ \frac{\partial_\tau W+b_1W}{a_1}\right),
$$
where $W$ is evaluated at $(1+\tau)/2$. The first pole pair contributes a vector of length $4|z_1|e^{-\tau b_1}$. Each later pair contributes at most this length times
$$
 \frac{|z_j|e^{-\tau b_j}}{|z_1|e^{-\tau b_1}}\,
 \sqrt{1+(a_j/a_1)^2+((b_j-b_1)/a_1)^2}.
$$

Here are elementary bounds to check strict dominance. We have
$2.24<b_1<2.26$, $4.1<a_1<4.3$, and $\gamma(b_j)>1$.
For instance, at $y=2.24,2.26$ one has $1.06<\gamma(y)<1.08$ by comparison of cosines, and $\cosh y\sqrt{1-(y/\sinh y)^2}-\gamma(y)$ is respectively below and above $\pi$. These bounds follow by the Taylor series of cosine and exponential through order 16 with the tails bounded by the next absolute term times two.
For $j\ge2$,
$$
 .49< |z_j|e^{-b_j}<.51,\qquad
 \sqrt{1+|z_j|^2/a_1^2}<1.17|z_j|/a_1,\qquad
 e^{b_1-b_j}\le\frac{1.53}{j+.29}.
$$
The first bound holds for $j=1$ as well. The last uses $e^{b_1}<9.6$ and $e^{b_j}\ge2(j\pi+1)-1/7$. The sum of the relative lengths is therefore at most
$$
 1.47\,(1.53)^3\left((2.29)^{-3}+\frac1{2(2.29)^2}\right)<1.
$$
Indeed bound each length ratio by $1.47\exp(-(\tau-2)(b_j-b_1))$ and use the integral test starting with $j=2$. This proves that $W$ and its first derivative never vanish together on $[3,\infty)$. It also shows by (5) that the first two derivatives decay exponentially in the distant cells.


## 3. A short rational test on $1\le u\le3$

The two remaining cells allow a rapidly convergent expansion. For $0<t<1$ put
$$
 h_j(t)=W(j+t)+2\mathbf1_{j=0},\quad
 F(\theta,t)=\sum_{j\in\mathbb Z} h_j(t)e^{-ij\theta},\qquad -\pi\le\theta\le\pi .
$$
Use one-sided limits at the ends of each cell. The differentiations below follow from the tail decay in (5) and from (1) on each cell. Differentiating twice in the interior gives
$$
 h_j''=h_{j-1}-2h_j+h_{j+1},
$$
since $b''=\delta_{-1}-2\delta_0+\delta_1$ and the second derivative of $\chi$ vanishes in the open cell. At the integers, $h$ has jumps $2,-2$ at $0,1$ respectively. The jumps of its regular first derivative are those of $W_0'$ at $-1,0,1,2$, namely $-1,1,1,-1$, since $b*W$ is continuously differentiable.

Write $s=\sin(\theta/2)$, $c=\cos(\theta/2)$, $y=s^2$, $z=2t-1$ in this section. Thus
$$
 F_{tt}=-4yF,\quad F(0)-e^{-i\theta}F(1)=2(1-e^{-i\theta}),\quad
 F_t(0)-e^{-i\theta}F_t(1)=4y(1+e^{-i\theta}),
$$
suppressing $\theta$ in the boundary values. Solving these two linear equations in the cosine and sine coefficients gives
$$
 F(\theta,t)=\frac{U(y)}{D(y)}\cos(sz)+i c\frac{V(y)}{D(y)}\sin(sz),
 \quad
 D=\frac{3(s^2-\sin^2s)}{s^4},\quad
 V=\frac{6(\sin s-s\cos s)}{s^3},\quad U=6\frac{\sin s}{s}-V .           \tag{6}
$$
At zero take the continuous extension. In particular the power series in $y$ have coefficients
$$
 D_n=\frac{(-1)^n3\cdot 2^{2n+3}}{(2n+4)!},\quad
 V_n=\frac{(-1)^n6(2n+2)}{(2n+3)!},\quad U_n=\frac{(-1)^n6}{(2n+1)!}-V_n.
$$
The alternating series gives $D\ge 1-2/15>4/5$.

Here is the complete finite inequality checked by [verify.py](verify.py), using rational numbers. Let $N=12$, $L=17$. For each $C=U,V$, divide formally by $D$ through degree $N$ to get a polynomial $p_C$. Let $\|\cdot\|_1$ denote the sum of absolute coefficients, and use brackets for truncation at degree $N$. Set
$$
 e_C=\tfrac54\left(\|[C]-[D]p_C\|_1+\frac{24}{(2N+3)!}
       +2|D_{N+1}|\,\|p_C\|_1\right)+\frac{\|p_C\|_1}{L!}.
$$
The first term bounds the quotient error on $[0,1]$, by multiplication and the series tails. The last term bounds the additional error on replacing the trigonometric factors by Taylor polynomials through $z$-degree $L$. These same bounds hold for the $z$ derivative since $|s|\le1$. The check gives $e_U+e_V<10^{-9}$.

For $j=1,2$ form the polynomial $P_j(z)$ by taking the Fourier coefficient of this approximation at $e^{-ij\theta}$. For an even term $z^{2r}$ use $(-1)^r/(2r)!$ times the coefficient from $y^r p_U(y)$, with $y^n$ contributing
$$
 M(n,j)=(-1)^j4^{-n}{2n\choose n+j}.
$$
An odd term $z^{2r+1}$ uses $(-1)^r/(2r+1)!$ and $y^r p_V(y)$, replacing $M(n,j)$ by $(M(n,j+1)-M(n,j-1))/4$ since $isc=(e^{i\theta}-e^{-i\theta})/4$. Out-of-range binomials are zero. Fourier coefficient extraction has norm one, so $P_j$ and $P_j'$ approximate $W(j+(z+1)/2)$ and its $z$ derivative to within $10^{-9}$, with one-sided derivatives at cell boundaries.

On $[-1,1]$ express each of $P_j,P_j'$ in the Bernstein basis, using its own degree. For a polynomial $\sum a_k v^k$ of degree $d$ in $v=(1+z)/2$, the control values are $\sum_{k\le i}a_k {i\choose k}/{d\choose k}$. On any interval stop when all control values of one of
$$
 P_j,\quad -P_j,\quad P_j',\quad -P_j'
$$
are strictly greater than $10^{-9}$, in that order. Otherwise bisect both coefficient lists by repeated midpoint averaging. Bernstein weights are nonnegative with sum one, so any stop excludes a simultaneous zero. The derivative is always with respect to the original $z$.

| $j$ | Terminal counts in this order | Total nodes | Maximum depth |
|---|---|---|---|
| 1 | 1, 1, 1, 1 | 7 | 3 |
| 2 | 2, 1, 1, 1 | 9 | 3 |

The recursion covers the full closed intervals as recorded in [out.json](out.json). These are finite rational inequalities, with no need to evaluate a pole numerically or to sample the physical deadlines. At $u=3$ the derivative is continuous. At $u=2$ the derivative has a jump, so we check the value directly. Write $a_j=(j+\tfrac12)\pi-\delta_j$ with $0<\delta_j<\pi/2-1.06<\pi/6$. At $\tau=3$ the series (5) converges absolutely and gives
$$
 W(2)=4\sum_{j\ge1}|z_j|e^{-3b_j}\cos(\arg z_j-3\delta_j)>0
$$
since both angles in the difference are in $(0,\pi/2)$. Also $W(1)>0$.

## 4. Counting

On either side of the central interval the profile equals $W$. Every exterior zero is simple by §§2–3 and reflection. There are finitely many on any compact interval, since a limit of distinct zeros in its closure would be a stationary zero. There are none near $0$ and $1$ because $W$ is strictly positive there, and the central profile has the additional positive term $2$.

On a fixed compact range, enlarge it slightly and surround each exterior zero $\xi$ by a neighborhood in which $|W(u)|\ge c|u-\xi|$ for a common $c>0$. Elsewhere $|H|$ is bounded below on the range, including both sides of its jumps. By (2), for all sufficiently large $T$ the only possible cancellations off the axes satisfy
$$
 |(m+1)A-\xi T|\le C_I
$$
for one of these finitely many zeros. Outside those strips the profile gives the sign. The axes themselves are corners by §8 of the original note. Within $R<T<R+h$, each strip permits only $O_{A,I,h}(1)$ choices for $m$, and then $O_{B,h}(1)$ choices for $n$. This proves the theorem.

For a nondegenerate fixed range $I$ the total count in the window is asymptotic to $h|I|R/(AB)$. Indeed the restriction on $m$ is an interval of length $|I|R/A$ up to bounded end corrections. For each such $m$ count multiples of $B$ in an interval of length $h$ translated by $R-(m+1)A$. Irrational rotation gives mean count $h/B+o(1)$ uniformly in the starting phase, by bounding the periodic counting function above and below by continuous functions of arbitrarily close integrals and then approximating them by trigonometric polynomials. Thus the exceptional fraction is $O(1/R)$. This is a statement about bounded scaled positions. It does not settle exact cancellation in the remaining strips or at positions escaping to infinity.
