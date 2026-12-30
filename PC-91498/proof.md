# One pulse pair is optimal at strong telegraph coupling

## 1. Statement

Use the setting of [PC-91498](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91498). Let $X,Z$ be the first and third Pauli matrices. Put $c=\sqrt{1-\eta^2}$, $H=cX+\eta Z$ and $E(t)=\exp(t(H+ivZ))$. For any $N$ positive dwell pairs define
$$
 U=E(b_N)^*E(a_N)\cdots E(b_1)^*E(a_1),\qquad
 G_N=\frac{\log\rho(U)-\sum_j(pa_j+qb_j)}{N}.
$$
The star denotes the adjoint and $\rho$ is the spectral radius. Define normalized prices
$$
 P=\frac{p-\eta}{1-\eta},\qquad Q=\frac{q-\eta}{1-\eta}.
$$

**Theorem.** Fix $0<d_0<1/2$. There are $v_0<\infty$ and $K>0$ such that whenever
$$
 0<\eta<1,\quad v\ge v_0,\quad
 d_0\le P,Q<1,\qquad (P+Q)/2\le1-d_0,                 \tag{1}
$$
there is a unique best positive pair $(a_*,b_*)$. Writing $G_*=G_1(a_*,b_*)$, every period satisfies
$$
 N(G_*-G_N)\ \ge\ \frac{Kc^2}{v}
 \sum_{j=1}^N\left[\mathcal L(v(a_j-a_*))+\mathcal L(v(b_j-b_*))\right],
 \qquad \mathcal L(s)=\min(s^2,|s|).                  \tag{2}
$$
In particular equality in the problem's comparison requires repetition of that pair. There is no restriction on $N$ or on the dwell lengths beyond positivity. Condition (1) implies the question's price restrictions for large $v$. Indeed $\alpha=\Re\sqrt{1-v^2+2i\eta v}$ satisfies
$(\alpha^2-\eta^2)(\alpha^2+v^2)=c^2\alpha^2$, so $0\le\alpha-\eta\le c^2/v^2$.

Put
$$
 \gamma=\frac{P+Q}{2(1+\eta)},\quad
 \delta=\frac{P-Q}{2(1+\eta)},\quad
 F(t)=\sqrt{\eta^2t^2+c^2\sin^2t},\quad
 D(t)=\frac{F(t)-\eta t}{c^2}-\gamma t .
$$
Let $T\in(0,\pi/2)$ be the unique maximizer of $D$ on $t>0$. Uniformly under (1),
$$
 \begin{aligned}
 \frac{vG_*}{c^2}&=2D(T)+O(v^{-2}),&
 \frac{v(a_*+b_*)}{2}&=T+O(v^{-2}),\\
 v^3(a_*-b_*)&=-\frac{p-q}{c^2}\frac{F(T)^3}{\sin^2T}
                     +O(v^{-2}).                       \tag{3}
 \end{aligned}
$$
In this statement $p-q=c^2(2\delta)$ may tend to zero. The asymptotic errors are absolute in the displayed normalized variables.

The theorem is a partial answer. No assertion about arbitrary intermediate $v$ or adherence of the prices to the lower threshold is required in its proof. The [proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/14434) treats equal prices and their neighborhoods, symmetric switching and certified examples. [Titov's weak-coupling result](https://github.com/OpenRSI-Foundation/physics-commons/issues/15463) concerns the other end of the coupling range.

## 2. Projective dynamics

Take $\epsilon=1/v$, and measure time in units of $\epsilon$. On a dwell of sign $y=\pm1$ the column vector satisfies
$$
 \psi'=(iy Z+\epsilon H)\psi .
$$
For a nonzero column use its complex line as state $x$, with coordinate $z=\psi_2/(c\psi_1)=r e^{-i\phi}$ and with $\infty$ included. Direct differentiation gives
$$
 z'=-2iyz+\epsilon(1-2\eta z-c^2z^2),\qquad
 r'=\epsilon\big[(1-c^2r^2)\cos\phi-2\eta r\big].       \tag{4}
$$
Also $(\log\|\psi\|)'=\epsilon\langle H\rangle$ and
$$
 h(x)=\frac{\langle H\rangle-\eta}{c^2}-\gamma
     =\frac{2(\Re z-\eta |z|^2)}{1+c^2|z|^2}-\gamma .
$$
The priced gain divided by $\epsilon c^2$ on this dwell is the integral of $h-y\delta$. For any word, an eigenvector with eigenvalue of largest modulus gives a periodic projective trajectory with precisely the gain $N G_N/(\epsilon c^2)$. Conversely a periodic projective trajectory yields an eigenvalue and so a lower bound on the spectral gain.

Use the whole projective sphere for $0\le\eta\le9/10$. For $9/10\le\eta<1$ use the closed disk $|z|\le2$, invariant for $\epsilon>0$ by (4), since $|1-4c^2|-4\eta<0$. A periodic trajectory outside it must stay outside, and there $h-y\delta\le-(\gamma-|\delta|)$ for either sign, including at infinity. We will handle this case separately in (2). On each of the two compact domains the vector fields, rewards and their derivatives are uniformly smooth, including at $\eta=0$ on the sphere and by continuation to $\eta=1$ on the disk. These endpoints are used only for uniformity. Allow $P,Q\le1$ when taking compact parameter sets with the other inequalities of (1).

For $\epsilon=0$, $\phi'=2y$ and $r$ is constant. Write $\Phi_y^t$ for the projective flow at scaled time $t$ with its dependence on $\epsilon$ understood. Define
$$
 I_y(x,t)=\int_0^t [h(\Phi_y^s x)-y\delta]\,ds .
$$
The mean of $h$ around every rotation orbit is at most $-\gamma$, and $\gamma-|\delta|\ge d_0/2$. This leaves room to compensate the unequal prices without changing any positive part of the common reward.

## 3. A periodic potential equalizes the profitable arcs

Choose a smooth nonnegative function $b(u)$ that vanishes for $u\ge0$ and satisfies $0\le(-u)_+-b(u)\le d_0/8$, for example by smoothing the positive part from below. Denote by $\overline b(x)$ the rotational average of $b(h(x))$. Thus $\overline b\ge\gamma-d_0/8>|\delta|$. Take a real smooth potential $W$ solving
$$
 2\partial_\phi W=\delta\left(1-\frac{b(h)}{\overline b}\right).
$$
The right side has zero orbit average. Smoothness even at poles follows by taking half the average of the right side at angular translate $s$ multiplied by $s$, over $0\le s\le2\pi$. Integration by parts verifies the formula. This uses smooth rotations, so no angular coordinate is needed at a pole.

At $\epsilon=0$ the corrected dwell score
$$
 S_y(x,t)=I_y(x,t)+W(\Phi_y^t x)-W(x)
$$
integrates $h-y\delta b(h)/\overline b$. It agrees with $h$ when $h\ge0$ and is strictly negative when $h<0$. At each fixed $r$ the positive region, if present, is one arc with $|\phi|<t_r<\pi/2$. A whole revolution has strictly negative gain. A maximizing positive dwell takes exactly the positive arc in its travel direction. Indeed one can first discard any full revolutions and then compare with the entire positive part on the circle.

For a symmetric arc from $-t$ to $t$ the integrated uncorrected common reward is
$$
 B(r,t)=\frac{2r\sin t-2\eta r^2t}{1+c^2r^2}-\gamma t .
$$
For $0<t<\pi/2$ its unique maximum in $r$ is at
$$
 r(t)=\frac{\sin t}{F(t)+\eta t},\qquad B(r(t),t)=D(t).
$$
Indeed the radial derivative has the sign of $(1-c^2r^2)\sin t-2\eta rt$ and its zero is simple. The maximizing radius is interior to either domain. These formulas continue to $\eta=1$ by using
$(F-\eta t)/c^2=\sin^2 t/(F+\eta t)$ for positive $t$ in this interval.

For arbitrary $t>0$ with $\sin t\ne0$, replacing $t$ by the smallest positive argument with the same $|\sin t|$ can only increase $D$, strictly if the argument decreases. This follows from $\partial_t F\le\eta$ when the sine value is held fixed, and by continuity for the limiting formula at $\eta=1$. At zeros of $\sin t$ the value is negative. At $0+$ the slope is $1/(1+\eta)-\gamma>0$, and at $\pi/2$ the slope is negative. On $(0,\pi/2)$ one has
$$
 F^3 D''=\eta^2(\sin t-t\cos t)^2-\sin^2 t\,F^2<0 ,
$$
since $\sin t-t\cos t=\int_0^t x\sin x\,dx\le t^2\sin t/2<t\sin t$. This proves uniqueness of $T$ and a strictly negative second derivative there, including the limiting parameters.

Set $r_*=r(T)$ and $x_-=(r_*,-T)$, $x_+=(r_*,T)$ in polar coordinates. Since $\partial_t B(r_*,T)=h(r_*,T)=0$, these are the endpoints of the positive arc. Thus the two $S_y$ have unique maxima of value $D(T)>0$ at $(x_-,T)$ for $y=+1$, $(x_+,T)$ for $y=-1$.

Both maxima have negative definite Hessians in the three real variables. In coordinates $(r,t,\theta)$ where $\theta$ is the center angle of the traversed arc, the common reward replaces $\sin t$ in $B$ by $\sin t\cos\theta$. The term involving $b$ contributes zero through second order, since $b$ and its derivatives vanish on the whole optimal arc. The $\theta$ curvature is strictly negative with no mixed terms. In $(r,t)$ use the strict radial curvature and the negative second derivative of the radially optimized value $D$. All these maxima are uniformly interior and nondegenerate by compactness, with $D(T)$ uniformly positive.

## 4. A nearby closed pair and its multipliers

We now use the two scores $S_y$ at the actual $\epsilon$, keeping $W$ as in §3. Seek a closed pair near the two maximizers just found. In the six real variables $(x_A,t_+,x_B,t_-)$, take the closure constraints
$$
 C_B=\Phi_+^{t_+}(x_A)-x_B,\qquad
 C_A=\Phi_-^{t_-}(x_B)-x_A                             \tag{5}
$$
in the polar charts at the respective endpoints. The differences mean coordinate differences, with continuous angular branches near the target arc. At $\epsilon=0$ the radial components sum to zero identically. Use instead the four scalar constraints
$$
 C_B^\phi,\quad C_A^\phi,\quad C_B^r,\quad
 (C_B^r+C_A^r)/\epsilon .                             \tag{6}
$$
The last function extends smoothly to zero by (4). At the limiting pair its value is twice
$(1-c^2r_*^2)\sin T-2\eta r_* T$, hence zero. The first three differentials at zero are independent by their time and radial entries. They annihilate a common change of both starting radii. On this variation the last differential equals
$$
 2(-2c^2 r_* \sin T -2\eta T)<0 .
$$
Hence the constraints have full rank uniformly on the limiting parameters.

Let $S=S_+(x_A,t_+)+S_-(x_B,t_-)$. At zero its gradient vanishes, and its full Hessian is negative definite. The equations for a stationary point of $S$ subject to (6) have a smooth nearby solution with variables within $O(\epsilon)$ of the limiting pair and multipliers $O(\epsilon)$. Indeed at zero the multipliers vanish. If $D_0$ is the constraint differential and $H_0$ the Hessian, a null vector of the linearized system satisfies $D_0u=0$ and $H_0u+D_0^\top l=0$. Pairing with $u$ and then using full rank gives $u=l=0$. This proves the assertion by the implicit function theorem, uniformly by compactness. We use a plus sign for the multiplier terms.

For $\epsilon>0$ the pair is exactly closed. In terms of (5) the multipliers $\lambda_A,\lambda_B$ satisfy
$$
 \lambda_A^\phi,\lambda_B^\phi=O(\epsilon),\qquad
 \lambda_A^r=\lambda_0,\qquad
 \lambda_B^r=\lambda_0+O(\epsilon),\qquad
 |\lambda_0|=O(1).                                   \tag{7}
$$
This follows by expanding the last term of (6). The common radial component need not be small. Write the closed pair as $(x_A^*,t_+^*,x_B^*,t_-^*)$.

## 5. Exact separate dwell bounds

Choose real smooth corrections $L_A,L_B$ with differentials $\lambda_A,\lambda_B$ at $x_A^*,x_B^*$ respectively. Both can be taken in the form
$$
 L_i=\lambda_0 W_0(r)+O(\epsilon)\quad\text{in }C^2 .
$$
Here $W_0$ is radial, agrees with $r$ near $r_*$ and is cut off smoothly away from the coordinate chart. To realize the residual differentials use linear functions in local coordinates times smooth cutoffs equal to one near the two endpoints. All supports can be chosen with uniform bounds by the strict interior estimates of §3. Put $W_A=W+L_A$ and $W_B=W+L_B$. Use the corrected scores
$$
 \begin{aligned}
 S_+^*(x,t)&=I_+(x,t)+W_B(\Phi_+^t x)-W_A(x),\\
 S_-^*(x,t)&=I_-(x,t)+W_A(\Phi_-^t x)-W_B(x).
 \end{aligned}                                       \tag{8}
$$
At the closed pair their individual differentials vanish. Indeed the differential of their sum there is exactly that of $S+\lambda_B\cdot C_B+\lambda_A\cdot C_A$, and the two scores involve disjoint variables.

On any fixed bounded time range the scores (8) are within $O(\epsilon)$ in $C^2$ of the respective limiting scores of §3. The common radial term cancels identically along every limiting rotation, so its bounded coefficient in (7) suffices. Smooth dependence of the flows on bounded times gives the estimate. In particular the two prescribed stationary points are strict local maxima with uniformly negative Hessians on fixed neighborhoods.

For clarity, very long dwells cannot supply other maxima. At zero perturbation every time interval of length $\pi$ has uncorrected score at most $-\pi d_0/2$, since it makes a full revolution and the orbit average of $h$ is at most $-\gamma$. Uniform continuous dependence on that fixed time interval gives at most $-\pi d_0/4$ for sufficiently small $\epsilon$. Repeating this bound and allowing a remainder of length at most $\pi$ gives $S_y^*(x,t)\le K_1-K_2t$ for uniform $K_2>0$, since the potentials enter only at the two endpoints. This uses forward invariance on the disk.

Consequently both prescribed maxima are global and unique. In fact, for either sign,
$$
 S_y^*(x_y^*,t_y^*)-S_y^*(x,t)
 \ \ge\ K_3\mathcal L(t-t_y^*)                        \tag{9}
$$
with $x_+^*=x_A^*$ and $x_-^*=x_B^*$ denoting the starting points for the two signs. On fixed small coordinate balls this follows from the uniform Hessian bound by Taylor's formula. On the remaining bounded time range the limiting maxima have a positive gap by compactness and uniqueness, which persists at small $\epsilon$. The linear tail gives the rest.

The closed pair has score equal to the sum of the two maxima, because the potentials cancel. Its positive score gives an eigenvalue of the period matrix. On a spectral-radius trajectory of any period, (8) telescopes cyclically, so summing (9) bounds the gain by repetition of this same pair with the asserted deficit. This applies in particular to the spectral radius of the prescribed pair, so its constructed eigenvalue has maximal modulus. For the disk case a periodic trajectory entirely outside has gain at most $-(d_0/2)\sum_j v(a_j+b_j)$ in the scaled units, whereas the prescribed gain per pair is uniformly positive. Since the prescribed scaled times are bounded and $\mathcal L(s)\le |s|$, the same deficit follows there on decreasing $K_3$. This proves (2) with $a_*=\epsilon t_+^*$, $b_*=\epsilon t_-^*$ and proves uniqueness. Repetition indeed attains $G_*$ by the spectral radius of powers.

## 6. The first price-dependent difference of the optimal times

The angular equation from (4) is
$$
 \phi'=2y-\epsilon(1+c^2 r^2)\sin\phi/r .
$$
On the closed pair, integration shows $t_+^*-t_-^*=O(\epsilon^2)$. The integral multiplying $\epsilon$ vanishes at zero by oddness on each symmetric arc and changes by $O(\epsilon)$ by §4. Thus in the scaled parametrization
$$
 t_+=t+\epsilon d,\qquad t_-=t-\epsilon d
$$
the optimum lies at $(t,d)=(T,0)+O(\epsilon)$.

For real $t,d$ near $(T,0)$ let
$$
 U_\epsilon=e^{(\epsilon H-iZ)(t-\epsilon d)}
             e^{(\epsilon H+iZ)(t+\epsilon d)},\qquad
 M_\epsilon=(2\epsilon)^{-1}\log U_\epsilon ,
$$
using the matrix log near the identity. This is analytic through zero since $U_0=I$, and even in $\epsilon$ since $U_{-\epsilon}=U_\epsilon^{-1}$. The matrix has trace zero. Differentiation at zero gives
$$
 M_0=(\eta t+i d)Z+c\int_0^t e^{-isZ} X e^{isZ}ds .
$$
Both legs give the same interaction integral in the product derivative. The off-diagonal integral has entries of modulus $|\sin t|$. The eigenvalue of $M_0$ with positive real part is $\sqrt{(\eta t+i d)^2+c^2\sin^2t}$. It is simple and separated uniformly at $(T,0)$ by §3. Let $L_\epsilon(t,d)$ be the real part of its smooth continuation. It is even in $d$ as well, by $U_\epsilon(t,-d)=U_\epsilon(t,d)^*$.

The normalized score of this pair is exactly
$$
 2\left[\frac{L_\epsilon-\eta t}{c^2}-\gamma t-\epsilon\delta d\right].
$$
The quotient is uniformly smooth through $\eta=1$. Indeed around that endpoint take $c$ as parameter and $\eta=\sqrt{1-c^2}$. Conjugation by $Z$ gives evenness in $c$ and at $c=0$ one has $M_\epsilon=(t+i d)Z$. The numerator is thus divisible by $c^2$ in the real analytic expansion. In particular the divided expression and its fixed-order derivatives differ from their values at $\epsilon=0$ by $O(\epsilon^2)$.

For $J_\epsilon=(L_\epsilon-\eta t)/c^2-\gamma t$ we obtain
$$
 J_0(t,0)=D(t),\qquad
 \partial_d^2 J_0(t,0)=-\sin^2 t/F(t)^3 .
$$
At the interior maximum $\partial_tJ_\epsilon=0$, $\partial_d J_\epsilon=\epsilon\delta$. Using evenness in $d$, $d=O(\epsilon)$ and $D''(T)<0$ uniformly, the first equation gives $t=T+O(\epsilon^2)$. Then the second gives
$$
 d=-\epsilon\delta\, F(T)^3/\sin^2 T+O(\epsilon^3).
$$
Since $a_*-b_*=2\epsilon^2 d$, this proves all three formulas in (3).
