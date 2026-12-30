# Selection of a single cooling pulse at every depth

## 1. Statement and reduction

**Theorem.** In [PC-91446](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91446), for every fixed $R>0$ there is exactly one possible strong limit $g_R$ of successful minimizing sequences. Every such sequence converges to it in $L^2(0,1)$. It has a bounded nonincreasing representative and its front reaches exactly $R$.

We use the compactness observation of [Zhang and Cui, §§3–4](https://github.com/DelicateNorman/freezing-budget/blob/e37691f94adf3dd533bc09896ea0db3c1d994e4a/proof.md). [Xie](https://github.com/zqxie77/physics-commons/blob/9e74f9cb451c251d2895cc50944304d6cf7751cb/solutions/zqxie77/PC-91446/submission/proof.md) proved selection for $0<R\le213/250$. Our argument uses a path that interpolates the *squares* of the cooling amplitudes. Its curvature at every stationary point of the final depth has a strict sign. A moving-interval comparison and a lower bound on the time lost by truncating fixed-interval diffusion give the required margin independently of the scale of the depth.

Use the notation of the question. For a nonnegative input $g$ write $G(t)=\int_0^t g$ and let $W$ be the stipulated stopping value for $X_s=x+\sqrt2 B_s$ with face hitting time $H$. Set $W(0,t)=G(t)$. Write $S(t)$ for the supremum of the positive set at time $t$, with value zero for an empty set.

Here are the reduction details. Time truncation shows that $W$ is nondecreasing in horizon. For $0\le y<x$,
$$
 W(x,t)>0\quad\Longrightarrow\quad W(y,t)>(x-y)^2/2.             \tag{1}
$$
Indeed shorten a positive-return rule at first hit of $y$. The continuation value there is at most $W(y,t)$, whereas the stopped second moment gives a mean duration for the shortened rule at least $(x-y)^2/2$ times the probability of that hit. Thus $S$ is finite and $W(y,t)\ge (S(t)-y)^2/2$ for $y<S(t)$. Uniform control of $W$ by the primitive of the input difference gives
$$
 |S_g(t)-S_{\tilde g}(t)|\le\sqrt{2\|G-\tilde G\|_\infty}.       \tag{2}
$$
For example take $y$ strictly between the two edges and let it decrease to the smaller edge.

At $(R,1)$ associate to every rule with positive mean duration the function
$$
 P(w)=\Pr_R(\tau=H,\ H\le 1-w)/\mathbb E_R\tau.
$$
These functions are nonincreasing, nonnegative, bounded by $2/R^2$ by the same second moment, and have compact $L^2$ closure by monotone subsequence selection and dominated convergence. Success means $\langle g,P\rangle>1$ for some rule. Thus $m=m(R)$ is the reciprocal of the supremum of the norms of $P$, by taking multiples of such profiles. This supremum is positive by the rule $H\wedge1$. Any successful minimizing sequence with witnessing profiles $P_j$ has $\|g_j-m^2 P_j\|_2\to0$ by expanding the square. Its cluster points have norm $m$, are bounded and nonincreasing up to representatives, and have edge $R$ by (1)–(2). In fact any input of norm $m$ has $S(1)\le R$, since otherwise $W(R,1)>0$ by (1) and a slight reduction of the input still succeeds.

## 2. Smooth comparisons and variations

We work first with smooth positive nonincreasing inputs constant on some initial interval. Take smooth extensions past the terminal time when differentiating, with positivity retained. The heat equation is used with operator $\partial_t-\partial_{xx}$. Write $S_t=S(t)$ and use a prime for the time derivative.

For these inputs the classical solution is smooth at positive times, with $S'>0$. Smooth one-parameter variations of the positive data, constant on a common initial time interval, give twice differentiable solutions up to the moving boundary at positive times. We include the justification to deal with zero initial thickness. Start with the exact solution for constant input $c>0$,
$$
 c=\sqrt\pi\,b e^{b^2}\operatorname{erf} b,\qquad
 S_t=2b\sqrt t,\qquad
 u(x,t)=c\left(1-\frac{\operatorname{erf}(x/(2\sqrt t))}
                          {\operatorname{erf} b}\right).          \tag{3}
$$
The relation for $b>0$ has strictly positive derivative. Start the continuation strictly inside the constant part. Use $y=x/S$, $U(y,\sigma)=u(x,t)$ and $dt/d\sigma=S^2$. With $c_1=-U_y(1,\sigma)$ the system is
$$
 U_\sigma=U_{yy}+c_1 y U_y,\qquad S_\sigma=c_1 S,\qquad
 t_\sigma=S^2,\qquad U(0,\sigma)=g(t),\quad U(1,\sigma)=0 .
$$
Subtract $(1-y)g(t)$ and use the Dirichlet heat integral on the fixed unit interval for the zero-boundary unknown, together with ordinary integration for $S,t$. The resulting sources are smooth functions from the spatial $C^1$ state and the two scalars to $C^0$ and the scalars. The heat operator over time $h\le1$ maps bounded functions to $C^1$ with norm at most $C h^{-1/2}$, by odd reflection and the Gaussian derivative. On continuous time paths a short interval thus gives a contraction on a bounded neighborhood, with derivative norm less than one for the integral terms. The same integral equation gives smooth parameter dependence by the implicit function theorem.

For clarity on regularity, on intervals separated from the initial slice the first spatial derivative of a heat integral with bounded source is Hölder continuous with any spatial exponent $\alpha<1$ and time exponent $\alpha/2$. This follows from the same reflected Gaussian by splitting differences at time lag equal to the squared spatial increment or the time increment, respectively. Thus the sources are Hölder. Standard Dirichlet heat regularity on a fixed interval gives two spatial derivatives and one time derivative with the corresponding Hölder bounds. Iteration, also for the parameter derivatives of the integral equation, gives the smoothness needed for the change back to physical time. At the starting slice the explicit solution continues on an open time interval. Positivity and the boundary point lemma give $c_1>0$. The supersolution $\sup g\,(1-y)$ gives $c_1\le\sup g$ and bounds $U$ (it dominates (3) by concavity of the error function on the positive axis). There is no finite-time breakdown. Indeed the gradient estimate just used, on short successive intervals absorbing a term $C\sqrt h\,\sup g\,\|U_y\|_\infty$, bounds the gradient on finite $\sigma$ intervals. Here the lift has bounded source on any prescribed bounded physical time interval since $S_\sigma\le(\sup g)S$. Positive $S$ stays bounded away from zero after the starting slice.

As in Zhang and Cui §3, the integrated classical temperature, with $u$ extended by zero, equals the stopping value. In distributions $u_t-u_{xx}=-S'\delta_{S_t}$, so its time integral has heat operator $-1$ inside the front and zero outside. There is spatial smooth fit. Applying the backward heat formula, the value dominates returns of every rule and gives equality up to the first exit from $0<X_s<S(t-s)$. This follows also by positive mollification away from the face and time zero, then passage to the boundary by continuity. Inside,
$$
 W_t=u,\qquad W_{xx}=1+u,\qquad W=W_x=0\quad\text{at }S_t.       \tag{4}
$$
This verifies the use of the classical front in the stated convention.

For a fixed such domain let $V_f$ denote the caloric response to face data $f$ with zero on the moving edge. Equivalently it is the expected face value at remaining time on first exit through the face. A path staying until the degenerate initial section would have to be at zero there, a null event. For $0<t\le T$ define
$$
 \Phi_t(w)=-\partial_x V_{\mathbf1_{[w,\infty)}}(S_t,t),
 \qquad k_t=\Phi_t(0),\qquad
 \Psi_t=-\partial_x V_G(S_t,t)=\int_0^t\Phi_t(w)g(w)\,dw .         \tag{5}
$$
The spatial derivatives are taken from the left. Put $\Phi_t(w)=0$ for $w\ge t$. These derivatives exist by local boundary regularity at positive times, since the data at the moving edge are zero. Equivalently take the respective values at $S_t-\epsilon$, divided by $\epsilon$, and pass to the limit. For step data the quotients are bounded by $1/S_t$ since the probability of a face exit is at most $\epsilon/S_t$ by the stopped first moment. This justifies the integral in (5) and gives the same formula for any bounded input in place of $g$ with its own primitive. For $w<t$ the derivative with the indicated sign is strictly positive by interior positivity and the boundary point lemma.

If $\tau$ denotes the first exit, then $V_G-W=\mathbb E\tau$. Consequently $\Psi_t$ is also the limit of $\mathbb E_{S_t-\epsilon}\tau/\epsilon$. In particular
$$
                          0<\Psi_t\le S_t/2                     \tag{6}
$$
by comparison with mean exit time from the fixed interval $(0,S_t)$.

Use dots for a parameter derivative, $d=\dot g$, $D(t)=\int_0^t d$. Differentiation inside the domain and at the boundary in (4) gives
$$
 \dot W=V_D,\qquad
 \dot S_t=-\partial_x V_D(S_t,t)=\int_0^t\Phi_t d.
                                                                    \tag{7}
$$
Indeed the top trace of $\dot W$ vanishes by smooth fit, and $W_{xx}=1$ there. The second variation $\ddot W$ is caloric with face value $\ddot G$ and top value $\dot S_t^2$, since differentiating the zero trace twice gives $\ddot W+2\dot W_x\dot S_t+W_{xx}\dot S_t^2=0$. Both variations are bounded and tend to zero uniformly as $t\downarrow0$ by (3), which gives $W=t$ times a smooth profile in $x/\sqrt t$ and the initial constant. Thus the stated caloric representations have no extra initial term. At a stationary parameter for the final depth, $\dot S_T=0$, twice differentiating the zero spatial derivative gives
$$
                   \ddot S_T=-\partial_x\ddot W(S_T,T).           \tag{8}
$$

## 3. Ordering the responses by a delayed rescaling

For the same fixed nonincreasing input and $0<t\le T$, we claim
$$
                  S_t\Phi_t(w)\le S_T\Phi_T(w)
                         \qquad(0\le w<T).                       \tag{9}
$$
First $S_t/\sqrt t$ is nonincreasing by parabolic scaling and comparison of the inputs $g(tv)$, $0\le v\le1$. Thus $h=(S_t/S_T)^2$ lies in $[t/T,1]$. Delay a rescaled copy of the process until time $u_0=T-t/h$. Its front at $u\in[u_0,T]$ is
$$
                   A(u)=h^{-1/2}S(t+h(u-T)).
$$
Before $u_0$ it is zero. Its face temperature after $u_0$ is $g(t+h(u-T))\ge g(u)$. The two fronts agree at $T$.

We show $A(u)\le S_u$ throughout. Write $Z$ for the delayed integrated value minus the original one. At the face it is initially nonpositive and then nondecreasing after $u_0$. At no fixed time can $Z$ be strictly negative at one positive position and strictly positive farther to the right. Indeed from a positive point there is a continuous path going backward in time to the face in the positive set. To see this, in that set the delayed value is positive and the heat operator of $Z$ is either $-1$ or zero almost everywhere. Hence the backward heat inequality gives the starting value at most the expected boundary value on leaving the set, with the face and time zero included. The assertion follows since the only positive boundary values can be on the face. One may apply this argument first on compact subdomains by mollifying the distributional inequality, then exhaust and use boundedness and continuity. The same argument with $-Z$ provides a path from a negative point to a negative face value. Both paths can be taken as graphs over time, using the stopped Brownian paths. In the forbidden configuration the positive path must reach the face at a later calendar time than the negative path, so the paths must intersect.

If $A(u)>S_u$ at some time, then $Z$ is positive just outside $S_u$, and consequently nonnegative throughout that slice. It is positive on the face at that time by the path property and the ordering of the face data. The face stays positive for the rest of the comparison. The negative-set argument now gives $Z\ge0$ at all subsequent times. In particular the delayed front stays at least as far out. Inside the original positive region $Z$ now solves the heat equation and is strictly positive for later times. At a common terminal edge its spatial derivative would be strictly negative by the parabolic boundary point lemma, contradicting smooth fit for both values. This proves the ordering.

Compare the two face-step responses in the ordered domains. They have the same terminal edge, so the delayed response has no larger inward derivative there than the original one with the same face step. For $0\le w<t$ the step at original time $w$ in the rescaled copy occurs at $u_0+w/h\ge w$. Rescaling its derivative gives $\sqrt h\,\Phi_t(w)$, at most $\Phi_T(u_0+w/h)\le\Phi_T(w)$. This proves (9), including the trivial case $w\ge t$.

## 4. A bound for the cost of the moving edge

Write $R=S_T$ in this section and the next, for any current smooth input and horizon. Define
$$
        x_0=R k_T,\qquad z=R S'_T,\qquad r=\Psi_T/R .
$$
At a stationary parameter $\dot S_T=0$, put
$$
                          q=\int_0^T\Phi_T(w)\frac{d(w)^2}{g(w)}\,dw .
$$
Subtract the zero integral in (7) at $T$ from that at $t$, and apply Cauchy–Schwarz. Since $\Phi_t$ is extended by zero, (9) gives
$$
\begin{aligned}
 \dot S_t^2
 &\le q\int_0^T g(w)\frac{(\Phi_t(w)-\Phi_T(w))^2}{\Phi_T(w)}\,dw\\
 &\le q\{\Psi_T-2\Psi_t+(R/S_t)\Psi_t\}\\
 &\le q\{\Psi_T-\Psi_t+(R-S_t)/2\}.                              \tag{10}
\end{aligned}
$$
The last step uses (6).

Start the backward Brownian path at $R-\epsilon$ and horizon $T$. At first exit write $t=T-\tau$ for remaining time. Indicate by $E$ the event of an edge exit and by $F$ the event of a face exit. All expectations below refer to this path. By the stopped first moment,
$$
 \lim_{\epsilon\downarrow0}
    \frac{\mathbb E[\mathbf1_E(R-S_t)]}{\epsilon}
                 =1-R k_T.                                    \tag{11}
$$
For the other difference in (10) use the two caloric functions
$$
                   b=-\partial_x V_G,\qquad J=-W_x .
$$
They are bounded, with size $O(\sqrt t)$ at startup by similarity. For $V_G$ this also follows from (7) applied to multiplying the constant initial input by a scalar. On the face $b\le J$ since $V_G-W\ge0$ and vanishes there. At the edge $J=0$, $J_x=-1$, $b=\Psi_t$, $b_x=-S'_t\Psi_t$, the last identity following from the heat equation and the moving zero trace of $V_G$. Consequently
$$
\begin{aligned}
 \mathbb E[\mathbf1_E(\Psi_T-\Psi_t)]
 &=\Psi_T(1-\Pr(F))-b(R-\epsilon,T)+\mathbb E[\mathbf1_F b(0,t)]\\
 &\le \Psi_T(1-\Pr(F))-b(R-\epsilon,T)+J(R-\epsilon,T).
\end{aligned}
$$
Divide by $\epsilon$ and take the upper limit. The result is at most
$1-(S'_T+k_T)\Psi_T$. This argument uses ordinary stopped heat identities and avoids integrating a singular edge kernel separately at the two terms of a difference.

In (8) the top trace of $\ddot W$ at $T$ is zero. Taking the exit representation of $\ddot W$ divided by $\epsilon$, and using (10) and (11), yields
$$
 \ddot S_T\le\int_0^T\Phi_T\ddot g+
       q\left(1-(z+x_0)r+\frac{1-x_0}{2}\right).
                                                                    \tag{12}
$$
The face term follows from the same bounded quotients as in (5). We prove next that the multiplier of $q$ in (12) is strictly below one, with a uniform margin for $R/\sqrt T$ in a compact subinterval of $(0,\infty)$.

## 5. A scale-free strict inequality

Put
$$
 a=\frac{R^2}{2T},\qquad \beta=1-2r,\qquad
 x_*=\left(\int_0^1 e^{a(1-v^2)/2}\,dv\right)^{-1}.
$$
We first derive
$$
 x_0\ge x_*,\qquad z\ge a\beta,\qquad
 \frac8{\pi^2}e^{-\theta}
 \le\beta\le\frac a{a+2},\qquad \theta=\frac{\pi^2}{2a}.          \tag{13}
$$
The similarity front $R\sqrt{t/T}$ lies inside the actual moving interval by §3. Thus both the face probability and the mean time to exit are smaller or equal for this comparison front, starting at $R-\epsilon$ with horizon $T$. In (3) with $b=\sqrt{a/2}$ the face response to one is $u/c$. Its terminal inward derivative times $R$ is $x_*$. The corresponding $\Psi_T/R$ is the logarithmic derivative of $2b\sqrt T$ with respect to $c$, by (7). Differentiating (3) gives $1/(1+a+x_*)$. Thus $x_0\ge x_*$ and $r\ge1/(1+a+x_*)\ge1/(2+a)$.

For $\lambda\ge1$ near one the input $\lambda g(\lambda t)$ has primitive $G(\lambda t)\ge G(t)$. Its terminal front is $\lambda^{-1/2} S_{\lambda g}(\lambda T)$ by scaling. Differentiate this comparison at one from the right, using (7) for amplitude scaling. It gives $T S'_T+\Psi_T\ge R/2$, or $z\ge a\beta$.

For the lower bound on $\beta$, compare the mean exit time with that of the fixed interval $(0,R)$, still capped at $T$. The fixed-interval survival probability at elapsed time $s>0$, evaluated at $R-\epsilon$, is
$$
 \frac4\pi\sum_{n\ge1,\ n\ {\rm odd}}
        \frac{\sin(n\pi\epsilon/R)}{n}e^{-n^2\pi^2s/R^2}.
$$
This is the Dirichlet sine series with initial datum one. Integrate from $T$ to infinity. Dividing by $\epsilon$ and taking the limit gives at least $4R e^{-\pi^2 T/R^2}/\pi^2$ by retaining the first term, since after taking the limit all terms are positive and the series converges absolutely and locally uniformly in the difference quotient. The uncapped mean divided by $\epsilon$ tends to $R/2$. Subtracting the tail proves (13).

It remains to check an elementary inequality with positive slack,
$$
 2(z+x_0)r+x_0-1
 \ \ge\ f(\beta):=a\beta(1-\beta)+x_*(2-\beta)-1>0 .             \tag{14}
$$
The polynomial $f$ is concave, so we check endpoints. We will use
$$
 x_*\ge X:=\frac{15(7-a)}{105+20a+2a^2},\qquad
 x_*\ge\frac ND:=\frac{945-105a}{945+210a+28a^2+2a^3}.
$$
Indeed integration of the exponential series gives $x_*^{-1}=\sum_{n\ge0} a^n/(2n+1)!!$. Bound the tail starting at $a^2/15$ by a geometric series with ratio $a/7$ for the first estimate, and the tail starting at $a^3/105$ with ratio $a/9$ for the second. Whenever a ratio reaches one, the associated lower bound is already nonpositive.

At $\beta=a/(a+2)$ replace $x_*$ by $X$. Multiplication by $(a+2)^2(105+20a+2a^2)$ gives
$$
                  2a^4-3a^3+32a^2+10a+420>0.
$$

For the lower end of (13), the following rational bounds keep the check short. Finite decimals denote exact rationals. The lower end is at least $0.81 e^{-4.94/a}$ since $\pi<3.142$. We lower it further to the following $l$ on the indicated ranges.
$$
\begin{array}{c|c}
 0<a\le1.24&0\\
 1.24\le a\le3.2&0.088(a-1.24)\\
 3.2\le a\le4.5&0.075a-0.07\\
 a\ge4.5&0.26
\end{array}
$$
At common endpoints either choice works. To check these bounds, on the first affine piece $l e^{4.94/a}$ increases since $a^2-4.94(a-1.24)>0$. On the second affine piece it has no interior maximum since the sign of its derivative is that of $a^2-4.94(a-14/15)$, negative at $3.2$. Use $e^{4.94/3.2}<4.69$ and $e^{4.94/4.5}<e^{1.1}<3.01$ at the right endpoints. Both exponential bounds follow by summing through degree eight and bounding the tail starting at degree nine by the first omitted term divided by $1-1.55/10$.

For $l=0$ we have $X>1/2$. For $l=0.26$ we have $a l(1-l)>1$ if $a\ge5.2$. On $[4.5,5.2]$ use $X>0.10$ and $4.5(0.26)(0.74)+0.10(1.74)>1$.

For the two affine pieces, write $a=c+h$ and $l=l_0+l_1h$. We lower bound $D f(l)$ by the polynomial
$$
    D\{a l(1-l)-1\}+N(2-l)=\sum_{j=0}^6 C_j h^j .
$$
Here are the factors in ascending degree for direct verification.
$$
\begin{array}{c|c|c}
 c&2.75&3.2\\ \hline
 D&(1775.84375,409.375,44.5,2)&(1969.256,450.64,47.2,2)\\
 N&(656.25,-105)&(609,-105)\\
 (l_0,l_1)&(0.13288,0.088)&(0.17,0.075)
\end{array}
$$
In particular the four coefficients of the expression in braces are
$$
 \big(c l_0(1-l_0)-1,\quad l_0(1-l_0)+c l_1(1-2l_0),\quad
 l_1(1-2l_0)-c l_1^2,\quad -l_1^2\big).
$$
Multiplication in the first column gives $C_0>9$, $|C_1|<19$, $C_2>170$. In the second it gives $C_0>30$, $C_1>90$, $C_2>150$. In both columns
$$
                |C_3|<20,\quad |C_4|<2,\quad
                |C_5|<0.4,\quad |C_6|<0.016 .
$$
Since $|h|\le1.51$ throughout, the terms of degree at least three have total absolute value less than $38 h^2$ when $h\ne0$. In the first column $9-19|h|+132h^2>0$. In the second $h\ge0$. This proves positivity in both ranges.

This proves (14). The true endpoint values in (13) are continuous functions of $a>0$, so the positive slack is uniform on any compact subinterval. In particular (12) implies at every stationary parameter
$$
 \ddot S_T\le
 \int_0^T\Phi_T\left(\ddot g+\frac{\dot g^2}{g}\right)
           -\eta\int_0^T\Phi_T\frac{\dot g^2}{g} ,               \tag{15}
$$
where $\eta>0$ can be fixed on such a compact range.

## 6. Square interpolation and passage to rough limits

Take $T=1$. For two distinct smooth positive nonincreasing inputs of the class in §2 form
$$
                 g_\lambda=\sqrt{(1-\lambda)g_1^2+\lambda g_2^2},
                       \qquad 0\le\lambda\le1 .
$$
Here $\ddot g_\lambda+\dot g_\lambda^2/g_\lambda=0$ for differentiation in $\lambda$. By (15) and positivity of $\Phi_1$ on $[0,1)$, the final depth cannot have an interior minimum. Thus it is everywhere at least the smaller endpoint depth. The weak inequality also holds for identical inputs and passes by (2) to all bounded nonnegative nonincreasing inputs. One may approximate each by smooth positive nonincreasing functions constant near zero, uniformly bounded and converging in $L^2$, by extension at the endpoints, convolution and a small right shift in time followed by adding a positive constant. The interpolation is the Euclidean length of the two scaled inputs, hence converges in $L^2$ uniformly in $\lambda$ under this approximation.

Suppose now there were two distinct cluster inputs $g_1,g_2$ from §1. The entire interpolation has norm $m$. By the weak inequality and §1 its final depth is identically $R$. We show why strictness cannot be lost here.

Work on the parameter interval $[1/4,3/4]$ and fix a smooth function $p$ vanishing at its endpoints and negative at $1/2$. Let $h_\lambda$ be the smooth square interpolations approximating $g_\lambda$ above, with the approximation index suppressed. For small fixed $\epsilon>0$ use instead
$$
                        b_\lambda=e^{\epsilon p(\lambda)}h_\lambda .
$$
For sufficiently good approximations their final depths stay in $[R/2,2R]$, uniformly for all sufficiently small $\epsilon$, by (2). The limiting middle input has norm less than $m$, hence has edge *strictly* below $R$. Indeed any bounded nonzero input with edge $R$ has norm at least $m$. To see this, take $x<R$ approaching $R$. It has $W(x,1)>0$ by (1), so the norm is at least $m(x)$. The reciprocal $1/m(x)$ tends to $1/m(R)$ as $x\uparrow R$ by the following elementary comparison. With general horizon $T$ let $N(R,T)$ denote the infimum of the unaveraged $L^2$ norms for success. For $T\ge1$, truncating the rules at one gives
$$
 N(R,T)^{-2}\le m(R)^{-2}+\frac{4}{R^4}(T-1).
$$
In the squared profile integral use the elapsed hit time variable. Up to one the shorter rule has the same numerator almost everywhere and a no larger denominator. The remaining integrand is at most $4/R^4$. The reverse monotonicity follows by extension, and Brownian scaling gives $m(x)=(x/R)N(R,R^2/x^2)$. This proves the comparison. Thus for each fixed small positive $\epsilon$ the approximating perturbed paths, once sufficiently accurate, have a minimum in the open parameter interval.

But on this interval $|\dot h_\lambda|\le2h_\lambda$, by differentiating the square. Consequently
$$
 \left|\ddot b_\lambda+\dot b_\lambda^2/b_\lambda\right|
 =b_\lambda\left|\epsilon p''+2\epsilon^2(p')^2
                    +4\epsilon p'\dot h_\lambda/h_\lambda\right|
 \le C\epsilon b_\lambda .
$$
In (15) for $b_\lambda$, the first integral is thus bounded by $C\epsilon\Psi_1\le C\epsilon R$. The last integral has a positive lower bound independent of the approximation and all sufficiently small $\epsilon$. To check this, choose $w_0<1$ with $\|g_2^2-g_1^2\|_{L^2(0,w_0)}>0$. Uniform boundedness gives convergence of the approximating squares in $L^2$. Since $\dot h_\lambda$ is their difference divided by $2h_\lambda$, its $L^2(0,w_0)$ norm is bounded below. The same is true of $\dot b_\lambda$ for small $\epsilon$, and $b_\lambda$ is bounded above. Finally $\Phi_1(w)$ for $w\le w_0$ is bounded below by the step response at $w_0$ in the comparison similarity domain ending at the actual final depth, as in (13). This bound is strictly positive uniformly for depths in $[R/2,2R]$. For example compare the step response in the similarity interval after $w_0$ in the coordinates $y=x/S_t$, $\sigma=\log t$. The equation there has constant diffusion coefficient $1/S_1^2$ and drift $y/2$, with fixed face step and zero top. At positive elapsed logarithmic time its terminal derivative is continuous in $S_1>0$ by the fixed-interval heat equation and strictly negative by the boundary point lemma.

Choose $\epsilon$ small enough for the second term of (15) to dominate, then take an accurate approximation for this fixed $\epsilon$. At its interior minimum (15) forces a strictly negative second derivative. This contradiction excludes distinct cluster inputs. The precompactness in §1 completes the proof for all the successful sequences in the question.
