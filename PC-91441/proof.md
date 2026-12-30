# A central limit theorem for exact orthogonality in a random Ising ring

## 1. Statement and normalization

Use the independent uniform phases, pulse angle $\pi/4$, ring of $N$ spins and half-open scan $[0,\pi)$ of [PC-91441](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91441). Write $K_N$ for the number of distinct real return zeros. Then

$$
 \frac{\operatorname{Var}K_N}{\sqrt N}\longrightarrow v,\qquad
 N^{-1/4}(K_N-\mathbb E K_N)\ \Longrightarrow\ \mathcal N(0,v),
 \qquad
 \frac{4(\sqrt2-1)^2}{\sqrt3\,\pi^{3/2}}\le v<\infty.
$$

The main difficulty is that the entire scan uses the same disorder. Two observations at nearby fields retain a relative rotation which can mix much more slowly than either observation on its own. We first prove a moment bound for polynomial observables. We then control the two-point error of replacing a crossing by a polynomial. These arguments use different features of the common rotation.

### The state and its velocity

Set $G=SU(2)$, with normalized Haar measure. Write $U=u_0 I+i u\cdot\sigma$ using the Pauli matrices and let $R(U)$ be the real rotation defined by conjugation on $u\cdot\sigma$. Put $e=(0,0,1)$, $D(s)=\exp(isZ)$, $H=\exp(-i\pi X/4)$ and

$$
 U_j(\theta)=D(\phi_j+\theta)H U_{j-1}(\theta),\quad U_0=I,\qquad
 a_j=R(U_j)^{-1}e,\quad B_N=N^{-1/2}\sum_{j=1}^N a_j.
$$

In local length units put $x=\sqrt N\,\theta$, $L=\pi\sqrt N$. In the rest of the proof $U=U_N(x/\sqrt N)$, $f_N(x)=u_0$, and $w_N(x)=f_N'(x)=-u\cdot B_N$. Indeed $U^\dagger\partial_x U=i B_N\cdot\sigma$. The bond matrix is $\sqrt2\,e^{i\pi/4}H$, so the amplitude is $2^{1-N/2}e^{iN\pi/4} f_N$. Shifting $x$ by $L$ multiplies $U$ by $(-1)^N$ and preserves $B_N$. We use observables even under this sign and the distance on the circle of length $L$.

The first axis $a_1=R(H)^{-1}e$ is fixed. Conditional on the preceding axes, $a_{j+1}$ is uniform on the great circle perpendicular to $a_j$. This follows by leaving the phase $\phi_j$ unused until this transition. At the end, conditional on the axes, $U_N$ is uniform in its left diagonal-circle fiber. In particular $B_N$ has uniformly bounded exponential moments of every fixed order in norm, by the bounded martingale difference estimate.

### Local input and its extension to several centers

We use the analytic local limit of [Zhang and Cui, §§1–4](https://github.com/DelicateNorman/random-ising-orthogonality/blob/a190783d3cabf661ea7394e78ca884f6de3a26c8/proof.md). In local units the limit is

$$
 f(x)=\tfrac12\operatorname{tr}(V Q_1(x)),\qquad
 dQ_t(x)=\frac{ix}{\sqrt3}\sum_{b=1}^3 \sigma_b Q_t(x)\,dW_b(t)
                     -\frac{x^2}2 Q_t(x)\,dt,\qquad Q_0=I ,
 \tag{1}
$$

where $V$ is Haar and independent of standard three-dimensional Brownian motion $W$. The same path drives every offset $x$. The limit is stationary. We need joint convergence on bounded intervals around any fixed finite set of distinct macroscopic centers modulo $\pi$, with independent copies in the limit. Here are details of the extension.

At centers $\theta_i$, the common single-step matrices generate a closed group containing the simultaneous diagonal circle and its conjugate by the inverse of one step, hence the simultaneous $G$. It therefore contains $D_*=(D(\theta_i))_i$. Successive conjugations of the common raising operator in the complexified Lie algebra by $D_*^m$ give the Vandermonde matrix on $e^{2i\theta_i}$. Thus the Lie algebra is the full product, by lowering and taking brackets as well. On every nontrivial irreducible representation, a mean step eigenvalue of modulus one would give a common invariant line by equality of norms, impossible for this product of connected semisimple groups. Finite Fourier approximation gives mixing against continuous functions uniformly in the starting point. Pairing times at fixed and at diverging lags gives the Haar law of large numbers on every block of diverging length.

The concatenated $a_j$ after the first are martingale differences for the filtration through $\phi_{j-1}$. Their predictable quadratic variation, divided by $N$, converges on each fixed time block to its length times $I/3$ in every center and zero across centers. Indeed the conditional second moment is a continuous function of the products at $j-2$ averaged over one fresh common phase, and under product Haar the directions are independent uniform even at fixed fresh phase. Bounded increments give the multivariate martingale central limit theorem on such blocks. The relative products at offset $x/\sqrt N$ multiply from the left by $\exp(i x a_j\cdot\sigma/\sqrt N)$. The block Euler approximation and terminal mixing argument of Zhang and Cui, §3, now apply componentwise. In brief, the mean square displacement within a block of fraction $1/m$ is $O_x(1/m+1/N)$ by martingale orthogonality and bounded drift. Freezing at block starts gives the same order for the accumulated mean square error by the martingale maximal inequality and discrete Gronwall. The resulting finite block recursion tends to the Euler scheme of (1). Omitting a final diverging but $o(N)$ number of increments leaves the relative products unchanged in probability and supplies the independent Haar endpoints. Finally $\mathbb E\|U_N(\theta+z/\sqrt N)\|_F^2=2\cosh(2\operatorname{Im}z/\sqrt N)^N$ by averaging the phases. This gives analytic tightness by the submean inequality. In particular fixed-offset joint moments of $f_N,w_N$ converge, by the exponential bound above.

## 2. Integrated polynomial observables

For any real polynomial $F(f_N,w_N)$ even in each argument, put

$$
 S_N(F)=L^{-1/2}\int_0^L (F(f_N,w_N)-\mathbb E F(f_N,w_N))\,dx.
$$

We show convergence in moments to a centered normal variable, possibly zero, with limiting variance the integral over $\mathbb R$ of the covariance of the corresponding observable of (1).

### A gap for an isolated spin

Work at $k$ centers and on the tensor product of their function spaces on $G$. Translation by left multiplication acts on functions as $g(U)\mapsto g(s^{-1}U)$. Let $P$ average simultaneous left diagonal rotations, $D_*$ denote translation by the tuple above, and $\mathcal H$ simultaneous translation by $H$. Write

$$
 J=P\mathcal H P=A B,\qquad
 A=\operatorname{sgn}(J)|J|^{1/2},\qquad B=|J|^{1/2}.
$$

We distinguish this operator $B$ from the velocity vector $B_N$. Let $Q$ project onto the simultaneous left $G$ invariants. On each simultaneous spin $\ell$, $J$ keeps only magnetic number zero, multiplying it by the Legendre value $P_\ell(0)$, and vanishes for half-integral spin. Indeed the zonal matrix coefficient between the two axes is the zonal spherical harmonic normalized to one at the pole, and the axes are perpendicular. Thus $J$ is self-adjoint, equals one on $Q$, kills spin one and has norm at most $1/2$ off $Q$, since $P_{2r}(0)=(-1)^r\binom{2r}r/4^r$ and $P_{2r+1}(0)=0$. On individual sites $A,B$ preserve the left representation spins.

An untwisted interior step is $T=B D_* A$. Restrict all individual spins to any fixed finite range. For a set $S$ of sites carrying nonzero spins, let

$$
 \delta_i=\min(1,\min_{j\ne i}\operatorname{dist}(\theta_i-\theta_j,\pi\mathbb Z)),
 \qquad \delta_S=\max_{i\in S}\delta_i ,
$$

using $1$ for a lone site and $\delta_\varnothing=0$. On the indicated sector

$$
 \|T\|\le 1-c\delta_S^2 . \tag{2}
$$

In fact, if a unit vector loses squared norm $\epsilon^2$ under $T$, it is within $C\epsilon$ of its projection $g$ onto $Q$, and $(1-Q)D_*g$ is $O(\epsilon)$. A simultaneous half turn taking $Z$ to $-Z$ fixes $Q$ pointwise, hence $D_*^{-1}g=D_*g+O(\epsilon)$. Thus every $D_*^m g$ is within $O((1+m)\epsilon)$ of $Q$ for $m\ge0$. Apply the simultaneous raising operator and conjugate back. This gives

$$
 \left\|\sum_j e^{\pm 2im\theta_j} E_j g\right\|\le C(1+m)\epsilon
$$

with the same sign throughout and $E_j$ the raising operator on site $j$. Average against the opposite frequency of $i$ for $0\le m<M$, $M=\lceil C_0/\delta_i\rceil$. All other coefficients are $O(1/C_0)$. For $i\in S$, $\|E_i g\|\ge c_0\|g\|$ by rotational invariance and the positive spin Casimir at $i$. This holds also in sums of sectors having $i$ active. Taking $C_0$ large proves (2).

### Marking velocities and keeping track of active sites

Every polynomial we need is a linear combination of derivatives at zero of single-site expressions
$g_i(U_i)\exp(i t_i\cdot B_{N,i})$ with $g_i$ a polynomial in entries and conjugates. The twist on a step is multiplication by

$$
 M=\exp\left(i\sum_i t_i\cdot R(U_i)^{-1} e/\sqrt N\right).
$$

It commutes with $D_*$ and $P$. The density after one unweighted step is obtained by applying $D_* P\mathcal H$. Consequently the joint expectation is the terminal integral against $\prod g_i$ of

$$
 D_* M A\,(B D_* M A)^{N-2}\, B D_* M h,\qquad h=P\mathcal H\delta_{(I,\ldots,I)} .
 \tag{3}
$$

The formula is also valid by duality on polynomial tests. At any fixed derivative order only a fixed finite range of spins is needed. The terminal functions have finite degree, translation preserves each spin and one velocity mark changes an individual spin by at most one by tensoring with spin one. Thus the projected initial measure has bounded norm in the relevant spaces.

At every cut in (3), between successive steps, insert individual Haar projections and their complements. A site is active at that cut if it carries the complement. If a site is inactive at every cut, it factors out exactly, with value

$$
 b_{i,N}(t_i)=e^{i t_i\cdot a_1/\sqrt N}
 \operatorname{sinc}(|t_i|/\sqrt N)^{N-2}
 \int g_i(U)e^{i t_i\cdot R(U)^{-1}e/\sqrt N}\,dU,
 \quad\operatorname{sinc}(s)=\sin(s)/s .
$$

Indeed the first axis is fixed, each interior passive integral is a Haar average, and the last integrates the terminal function as well. Restricted to trivial sites the simultaneous operators are exactly those of the remaining sites. By inclusion-exclusion, centering each factor by $b_{i,N}$ keeps exactly the paths on which every site is active somewhere. The same identity holds after taking derivatives. Write $b_N(F)$ for this centering extended linearly with the chosen expressions.

A differentiated interior step of order $r\ge1$ carries $N^{-r/2}$, with bounded remaining matrix, and changes the active set on at most $r$ sites. For order one let that remaining matrix be $C_1=B D_* m A$, where $m$ is multiplication by one axis coordinate, up to a constant. Since $m Q$ has simultaneous spin one, $B m Q=A^*m^*Q=0$. Commuting $m$ past $D_*$ gives

$$
 \|C_1 v\|^2\le C(\|v\|^2-\|Tv\|^2),\qquad
 \|C_1^* v\|^2\le C(\|v\|^2-\|T^*v\|^2).
 \tag{4}
$$

For example the first norm is controlled by $\|(1-Q)D_*Av\|$, whose square is bounded by twice the loss in applying $B$. Sector restrictions before and after $C_1$ are harmless. In a sector $S$, summing $\|C_1 T^n\|$ over $0\le n\le N$ costs at most $C\min(\sqrt N,1/\delta_S)$, and the same bound holds for $\|T^n C_1\|$ with $S$ on the other side. Indeed summing squared norms on a block starting at $n_0$ costs $C e^{-c n_0\delta_S^2}$ by telescoping (4) over a finite orthonormal basis. Use Cauchy–Schwarz in successive blocks of length $\min(N+1,\lceil\delta_S^{-2}\rceil)$. For an empty sector use length $N+1$.

We obtain the bound

$$
 \left|\mathbb E\prod_i (F_i-b_N(F_i))\right|
 \le C \prod_i(1+\sqrt N\,\delta_i)^{-1}.
 \tag{5}
$$

To see all powers of $N$, fix the orders and labels of the differentiated steps. Only their positions remain to sum. The undifferentiated interior runs between them, including the two outer runs, have constant active sets, with runs of length zero allowed. Boundary derivatives in (3) are bounded with their powers of $N^{-1/2}$. Choose a longest run. Its length is determined by the others and is at least $c N$ for large $N$. Its exponential in (2) supplies the factors in (5) for all sites present there. Move outward on each side of it. Each intervening differentiated step is grouped with the next run farther out. When its order is one, the preceding summed estimate, including $N^{-1/2}$, pays $(1+\sqrt N\,\delta_S)^{-1}$ for that outer run. For order $r\ge2$, (2) and a geometric sum pay

$$
 C N^{1-r/2}(1+\sqrt N\,\delta_S)^{-2}
 \le C_r (1+\sqrt N\,\delta_S)^{-r}.
$$

At most $r$ new sites can appear crossing this step. These bounds therefore pay for all newly seen sites. Enlarging the shorter run sums independently to $0,\ldots,N$ is valid after taking norms. The number of patterns is bounded in terms of the fixed polynomials. This proves (5). In particular the true mean differs from $b_N$ by $O(N^{-1/2})$ by taking $k=1$, negligible even after normalized integration.

### Integration and pairing

In local coordinates each inverse factor is bounded by a constant times $(1+\text{nearest distance})^{-1}$. Draw a directed edge from each point to its nearest neighbor. Except on null ties, every component consists of a mutual pair and trees feeding it, since distances strictly decrease until a mutual pair. Integrating a leaf gives at most $C\log(2+L)$, and a mutual pair costs $C L$ since its distance has exponent two. Thus a pattern with $b$ components contributes at most

$$
 C L^{b-k/2}\log(2+L)^{k-2b}
$$

to a normalized moment. Only pure pairings remain. For a fixed pairing take one macroscopic coordinate in $[0,\pi)$ per pair and one signed local separation in $[-L/2,L/2)$, with the normalized center measure $d\theta/\pi$. At distinct fixed macroscopic centers and fixed separations, the pattern occurs for all large $N$. Section 1 gives convergence to independent local copies and the means converge. The integrable majorant from (5) is a product of inverse squared distances with one added to each distance. Dominated convergence gives the Gaussian moments with the asserted covariance integral. The first moment follows from the centering estimate. This proves the polynomial claim, including convergence of second moments.

## 3. Uniform estimates at two separated fields

Take separation $d$ in field angle, $0<d\le\pi/2$, and $h=\sqrt N\,d$. The shorter arc suffices by ordering the two sites and allowing the sign of an endpoint. We prove the following bound for $h\ge H_0$ with $H_0$ a fixed large constant.

Let $U,U'$ be the two terminal matrices, $B_N,B_N'$ their velocities. Consider the measure on endpoints with weight

$$
 \cos(t\,n\cdot B_N)\cos(s\,n'\cdot B'_N)
$$

for unit vectors $n,n'$. Subtract the product of the two corresponding weighted marginal measures. Its density against product Haar satisfies

$$
 |\Delta_N(t,s)|\le C h^{-2}\quad(t,s\in\mathbb R),
 \qquad
 |\Delta_N(t,s)|\le C_R h^{-2}\quad(|t|,|s|\le R,\ t,s\in\mathbb C).
 \tag{6}
$$

The constants are uniform in directions. We can use any vectors of norm at most one and can select them measurably from the respective endpoints. We give the details since both uniformity in real frequency and the power of $h$ matter for crossing counts.

### Exact relative motion

Set $W_j^*=U_j(\theta)^\dagger U_j(\theta+d)$, starting at $I$, and write $E_d(a)=\exp(i d a\cdot\sigma)$. Then

$$
 W_j^*=E_d(a_j) W_{j-1}^*,\qquad
 a'_j=R(W_{j-1}^*)^{-1}a_j=R(W_j^*)^{-1}a_j .
$$

Use normalized area on $S^2$ and Haar on $G$. On functions of $(a,W)$ let $J$ now denote great-circle averaging in $a$ and let $\Pi$ denote averaging over the entire sphere at fixed $W$. As before, $J=A B$ by signed square roots, $J=1$ on $\Pi$ and has norm at most $1/2$ on its complement, from the same Legendre values. For vectors $p,q$ put

$$
 (\mathcal L F)(a,W)=
 e^{i(p\cdot a+q\cdot R(W)^{-1}a)}
 F(a,E_d(a)W),\qquad
 K_m=(\mathcal L J)^{m-1}\mathcal L.
$$

For the exponential weight use $p=tn/\sqrt N,\ q=sn'/\sqrt N$. The kernel of $K_N$ from $(a_1,I)$ to $(a_N,W_N^*)$ gives the required weighted density before symmetrizing signs. The remaining diagonal fiber is uniform. Haar disintegrates as uniform axis and uniform fiber, and $(U,W)\mapsto(U,UW)$ preserves product Haar. We will bound kernels uniformly, or equivalently their essential suprema. Bounds simultaneous in the frequency vectors follow first on countable dense sets and then by continuity of the conditional expectations. For the fixed initial state the kernel bounds below apply to its row as well.

### Mixing and bounded endpoint densities

Write $\mathcal L_0$ for the unweighted shift. Its compression $\Pi\mathcal L_0\Pi$ on functions of $W$ is convolution by a conjugacy class. On spin $j$, dimension $b=2j+1$, it equals

$$
 \frac{\sin(bd)}{b\sin d}.
$$

For clarity, the dimension and character here follow from the weights $b-1,b-3,\ldots,1-b$ of the symmetric power of the defining representation, and the class average is scalar by Schur's lemma. For $b\ge2$ the modulus is bounded by $1-c\min(1,b^2 d^2)$. For $bd\le1$ use the mean of the cosines of these weights times $d$ and their mean square $(b^2-1)/3$. For $bd$ large use $\sin d\ge2d/\pi$. On the intervening compact range the gap follows from strict inequality for each $b$ and the limiting sinc function as $b\to\infty$.

We use a simple contraction observation. If $\mathcal U$ is unitary and $\|\Pi\mathcal U\Pi\|\le1-\gamma$ on the sphere constants, then $\|B\mathcal U A\|\le1-c\gamma$. Indeed, for a unit vector of norm loss squared $1-\|B\mathcal U A f\|^2=\epsilon^2$, both $(1-\Pi)f$ and $(1-\Pi)\mathcal U A f$ have norm $O(\epsilon)$. But $(1-\Pi)\mathcal U\Pi f$ has norm at least $\sqrt\gamma\,\|\Pi f\|$. The same proof works on invariant subspaces. Thus for the unweighted spin $j>0$ block the middle transfer $T_0=B\mathcal L_0 A$ contracts by at least $c\min(1,b^2d^2)$.

We also need summability at arbitrarily high spin. We record a direct estimate

$$
 \|(T_0)_j\|\le C (bd)^{-\eta}\quad(bd\ge 1)
 \tag{7}
$$

for some $\eta>0$. In a Fourier block on $G$ the shift is multiplication by a unitary spin matrix $D_j(E_d(a))$ in one index, up to the choice of dual representation. Truncate the sphere harmonics on both sides to degrees at most $M$. Each discarded tail costs $O((M+1)^{-1/4})$ by the square roots of the Legendre values. For an orthonormal basis $Y_r$ of the retained harmonics let $C_{rs}$ be the compression blocks of this multiplication matrix. Then $\sum_{rs} C_{rs}^\dagger C_{rs}$ commutes with the spin representation by simultaneous rotation of $a$ and conjugation, so is scalar. Its trace is bounded by

$$
 (M+1)^4\iint \left|\chi_j(E_d(a)^{-1} E_d(b'))\right|\,da\,db'
 \le C(M+1)^4/d .
$$

Here the addition kernel has absolute value at most $(M+1)^2$. The conjugacy angle $\alpha$ has cosine $\cos^2 d+\sin^2 d\,a\cdot b'$, uniform on $[\cos(2d),1]$. Integrating $1/\sin\alpha$ against that law gives $d/\sin^2 d$. Summing $\|\sum_s C_{rs}v_s\|^2\le (M+1)^2\sum_s\|C_{rs}v_s\|^2$ over $r$ bounds the squared block operator norm by $(M+1)^2$ times the norm of the above scalar sum. Thus the norm is at most $C(M+1)^3/\sqrt{bd}$. Taking $M$ of order $(bd)^{1/10}$ proves (7).

It follows that for

$$
 m\ge m_0+C_0 d^{-2}
 \tag{8}
$$

the unweighted kernel of $K_m$ is bounded by an absolute constant. Indeed in a spin block a fixed number of steps at each end maps point masses in the sphere coordinate to bounded $L^2$ functions, and likewise backwards. Unitary matrices do not increase pointwise norms under the average, and $J^4$ has uniformly bounded row $L^2$ norms by $\sum_\ell (2\ell+1)|P_\ell(0)|^8<\infty$. The middle uses powers of $T_0$. Fourier inversion in $G$ costs at most $b^2$ per spin, from the dimension factor and the trace. For $bd\le1$ the sum is bounded by $\sum b^2 e^{-c m d^2 b^2}$ plus the constant block. For $bd>1$ spend a fixed number of the powers in (7) to gain $(bd)^{-5}$ up to a constant, and use the uniform gap on the remaining powers. This costs at most $C e^{-c m}d^{-3}$ for large enough $m_0$. These absolutely convergent estimates give the claimed densities from every initial point. They also bound the moduli of real-frequency kernels by domination.



### Large real frequencies

For real $p,q$, $\mathcal L$ is unitary, and the sphere compression $\Pi\mathcal L\Pi$ is self-adjoint on $G$ by reversing a step with $a\mapsto-a$. Fix any $\kappa>0$. We claim that if $\max(|p|,|q|)\ge\kappa d$, then

$$
 \|\Pi\mathcal L\Pi\|\le1-c_\kappa d^2 .
 \tag{9}
$$

Take a unit vector $F(W)$ and choose a sign $\tau=\pm1$. Denote the phase exponent without $i$ by $\psi(a,W)$. If the signed Rayleigh quotient is $1-\epsilon^2/2$, then

$$
 \|e^{i\psi(a,W)} F(E_d(a)W)-\tau F(W)\|_{L^2(da\,dW)}=\epsilon .
$$

Taking moduli and using the gap of the unweighted class average on mean-zero functions gives $\||F|-1\|_2\le C\epsilon/d$. Indeed the Dirichlet form of $|F|$ is at most $\epsilon^2/2$ and its squared norm is one.

Use a closed sequence of rotations. Take $k=\lfloor2\pi/d\rfloor$ consecutive steps about one axis. The residual angle $2\pi-kd$ lies in $[0,d)$ and can be obtained about that same axis as a product of two steps of angle $d$. This follows from the cosine formula used in (7) and conjugation. Call the full sequence $a_1^*,\ldots,a_{k+2}^*$ and the successive products starting at $I$ by $V_r$, so $V_{k+2}=I$. This loop tests the sphere compression, where individual steps are averaged over the full sphere. Define

$$
 A_*=\sum_r a_r^*,\qquad B_*=\sum_r R(V_{r-1})^{-1}a_r^* .
$$

Both lengths are at least $k-2\ge c/d$. Rotate the whole loop by a uniform rotation $O$ and start at independent Haar $W$. At each step the axis is uniform and independent of the current state, since multiplication preserves Haar for every fixed loop. Telescoping the errors in $L^2$ costs $(k+2)\epsilon$. Replacing $|F|$ by one in the resulting loop estimate costs $O(\epsilon/d)$. Hence

$$
 \left\|\exp\{i(p\cdot O A_*+q\cdot R(W)^{-1}O B_*)\}-\tau^{k+2}\right\|_2
 \le C\epsilon/d .
$$

The mean exponential is $\operatorname{sinc}(|p|\,|A_*|)\operatorname{sinc}(|q|\,|B_*|)$, whose modulus is bounded away from one in the stated range. This proves (9) for both signs. The contraction observation and (8), applied to two end portions of length $m$ each and the middle transfer, now bound the whole weighted kernel by $C e^{-c_\kappa h^2}$ whenever $h$ is sufficiently large.

### Small frequencies and the constant mode

Write $P_0$ for projection onto the joint constant, $Q_0=1-P_0$, $T=B\mathcal L A$, and $\rho=|p|+|q|$. The following argument works for complex vectors with $\rho\le\kappa_0 d$, for an absolute sufficiently small $\kappa_0$. Norms use complex moduli. The scalar block of $T$ is

$$
 z=\int e^{i p\cdot a}\,da\int e^{i q\cdot a}\,da .
$$

Both off-diagonal blocks relative to $P_0,Q_0$ have norm $O(\rho^2)$. The linear term vanishes because $\psi$ is a first sphere harmonic for fixed $W$ and is unchanged by $W\mapsto E_d(a)W$. For $f$ in $Q_0$ we have

$$
 \|(T-T_0)f\|
 \le C\rho\,\|(1-\Pi)\mathcal L_0 A f\| + C\rho^2\|f\| .
$$

Indeed multiplication by $\psi$ sends sphere constants into the kernel of $B$. The first norm on the right is bounded by $C(\|f\|^2-\|T_0 f\|^2)^{1/2}$. Absorbing half the defect in the squared norm estimate, and using the unweighted gap (including the nonconstant sphere part at spin zero), gives

$$
 \|Q_0 T Q_0\|\le 1-c d^2 .
$$

Here and below $\kappa_0$ may be decreased. For real frequencies $|z|\le1-c_1\rho^2$. For $n\ge1$ these block bounds give

$$
 \|T^n-z^n P_0\|
 \le C e^{-c n d^2}
 + C e^{-c n\rho^2}
       \left(\frac{\rho^2}{d^2}+\frac{n\rho^4}{d^2}\right).
 \tag{10}
$$

For complex frequencies replace $e^{-c n\rho^2}$ on the right by $e^{C n\rho^2}$. To verify the estimate, majorize the blocks by the symmetric matrix with diagonal $1-c_1\rho^2$ (or $1+C\rho^2$) and $1-cd^2$ and off-diagonal $C\rho^2$. Its top eigenvalue is at most the first entry plus $C'\rho^4/d^2$ by the quadratic formula. The larger eigenvalue in modulus is the top one, since the diagonals are nonnegative after decreasing constants. This bounds $\|T^n\|$ by the indicated slow exponential. Iterating the lower block recursion gives the pure fast exponential plus $C\rho^2/d^2$ times the slow exponential. Substitution in the top block recursion gives (10).

Take $m=\lceil m_0+C_0 d^{-2}\rceil$ and $h$ large enough that $2m\le N/2$. Exactly,

$$
 K_N=K_m A\,T^{N-2m} B K_m .
$$

The rows and columns of $K_m$ have bounded $L^2$ norms by (8) for real twists. For $|t|,|s|\le R$ complex the norms are bounded by $C_R$. Indeed the squared weighted density is bounded by the unweighted density times the density weighted by the squared modulus, by conditional Cauchy–Schwarz. The integrated latter density is bounded by the exponential martingale estimate. In the forward chain both axis sequences are bounded martingale differences after the initial step, since $W$ has already updated when the next perpendicular axis is drawn. Backwards the shift is inverted first and then the perpendicular axis drawn, giving the same estimate with a fixed final axis. These arguments are uniform in the starting or ending state.

Replacing $T^{N-2m}$ by $z^{N-2m}P_0$ leaves two end masses, a row sum and a column sum of $K_m$. Their product, averaged over simultaneous reversal $(p,q)\mapsto(-p,-q)$, is $1+O(m\rho^2)$ for real twists. It is the mean cosine of two independent end sums added together, with second moment bounded by $C m\rho^2$. For the complex disk the same bound holds with constant $C_R$ by the exponential moments. Also $|1-z|\le C\rho^2$. It follows from (10) and $m=O(d^{-2})$ that the symmetrized joint kernel differs from $z^N$ by at most $C/h^2$ for all small real twists. In particular $(\rho^2+N\rho^4)e^{-c N\rho^2}/d^2\le C/h^2$. Averaging both signs separately gives the cosine product estimate. For bounded complex $t,s$ the same reasoning gives $C_R/h^2$ once $h$ is large compared with $R$.

Finally, for large real twists the kernel bound after (9) applies, and $|z|^N\le C e^{-c h^2}$ there by the sinc bound. Thus for every real pair the joint cosine density differs by $O(h^{-2})$ from the constant $z^N$. The latter factors into its two single-frequency versions. Setting one frequency to zero and integrating the unused endpoint gives the corresponding marginal estimates. This proves (6) for real frequencies. To cover bounded complex frequencies on the remaining compact range $H_0\le h\le C(R)$, each conditional exponential moment density is bounded by $C_R$. Split the original products at half time. The two independent pieces have bounded joint terminal densities by (8) for $H_0$ sufficiently large. Each total velocity is a sum of piece velocities up to rotations and normalizing factors at most one. An exponential of the sum of norms is bounded by a sum of exponentials in individual pieces with twice the exponent. Condition on that piece and use the density of the other, by Haar invariance of the multiplication. The same argument bounds all real-frequency derivatives of the joint density, of every fixed order uniformly in real frequency. This completes (6).


## 4. From polynomials to actual crossings

For stationary local observables $Y_N(x)$ with period $L$, the squared $L^2$ norm of their centered integral divided by $\sqrt L$ is

$$
 \int_{-L/2}^{L/2} \operatorname{Cov}(Y_N(0),Y_N(h))\,dh .
 \tag{11}
$$

We use this for differences as well. If the limsup of that norm for an approximation error tends to zero, convergence to a centered normal and convergence of the variance pass to the target whenever they hold for every fixed approximant. Indeed the limiting standard deviations are Cauchy by the triangle inequality, and the characteristic functions differ by at most the frequency times the error norm.

### Absolute speeds

Take first a fixed even polynomial $g$ of $f_N$. The result of §2 extends to observables

$$
 g(f_N)\,\frac2\pi\int_\epsilon^T \frac{1-\cos(t w_N)}{t^2}\,dt ,
 \qquad 0<\epsilon<T<\infty .
$$

Use the finite even Taylor sums of cosine. On bounded separations the error tends to zero in $L^2$ uniformly in $N$ by the exponential velocity moments. On the remaining separations, apply (6) on a complex bidisk of radius $2T+1$ with $n=-u,\ n'=-u'$ chosen from the endpoints. Cauchy's coefficient bounds give an error tending to zero times $h^{-2}$ for the covariance of the Taylor remainders. Indeed that covariance is obtained by deleting the retained powers in both variables of $\Delta_N$, then integrating against $g$ in each endpoint and the finite frequency measures. This proves the assertion by (11).

To remove the frequency cutoffs we give a uniform bound. All real derivatives up to order 16 of $\Delta_N$ are bounded independently of $h\ge H_0$, by the last argument of §3. Interpolation with the real bound in (6) gives, for orders $j\le4$, a bound $C h^{-2+j/8}$. For example use Taylor interpolation at 16 fixed distinct multiples of $h^{-1/8}$ along a line about the evaluation point. The order-16 remainder and each value are $O(h^{-2})$. Directional derivatives suffice by polarization. With $\Delta=\Delta_N$ we get

$$
 |\Delta(t,s)-\Delta(0,s)-\Delta(t,0)+\Delta(0,0)|
 \le C h^{-3/2}\min(1,t^2)\min(1,s^2).
 \tag{12}
$$

This uses evenness separately at small frequencies and the mixed derivative of order $(2,2)$ when both are small. The identity $|w|=(2/\pi)\int_0^\infty(1-\cos(tw))t^{-2}dt$ and (12) now give the conclusion for $g(f_N)|w_N|$. Indeed at large separations the omitted parts have an integrable majorant and tend to zero under frequency integration. Locally the tail at large frequency is bounded by $C/T$, and the low-frequency error by $C\epsilon w_N^2$. Moreover, for any two such weighted speeds the covariance at $h\ge H_0$ is bounded by

$$
 C h^{-3/2}\left(\int_G |g_1(u_0)|\,dU\right)
             \left(\int_G |g_2(u_0)|\,dU\right) . \tag{13}
$$

The corresponding bound when one speed is replaced by a bounded endpoint test follows by using only one frequency difference with the other frequency set to zero.

### Removing the smoothing in the level

Let $g_m(y)=c_m(1-y^2)^m$ normalized to have integral one on $[-1,1]$. Its Haar $L^1$ norm is bounded since the density of $u_0$ is $(2/\pi)\sqrt{1-u_0^2}$. Define the unit-window observables

$$
 Z_{N,m}(x)=\int_x^{x+1}g_m(f_N(y))|w_N(y)|\,dy,\qquad
 C_N(x)=\#\{y\in[x,x+1):f_N(y)=0\}.
$$

Their integrals over the circle are respectively the smoothed total and $K_N$. We claim

$$
 \lim_{m\to\infty}\limsup_{N\to\infty}\mathbb E|Z_{N,m}(0)-C_N(0)|^2=0 .
 \tag{14}
$$

Here are the needed uniform integrability details. The law of $U_N$ has bounded Haar density uniformly for large $N$, either by the one-axis $J^4$ estimate with one additional smoothing portion or by integrating the two-point density at $d=\pi/2$. Hence $\mathbb P(|f_N(0)-b|<r)\le C r$ uniformly in the real level $b$. Jensen's formula applied to $f_N-b$ on two fixed nested disks containing the unit interval in the smaller one bounds level counts by a constant times the sum of a positive log supremum and $\log^-|f_N(0)-b|$. Section 1 controls the supremum in second moment uniformly for $|b|\le1$. Thus counts have bounded moments of every fixed order uniformly in these levels, and the same holds in the local limit. By one-dimensional coarea $Z_{N,m}$ is the average of level counts against $g_m(b)\,db$, so its moments satisfy the same bounds.

The limiting curve has almost surely simple zeros and nonzero endpoints on the interval. Indeed a multiple zero under a bounded second derivative forces a value of order mesh squared on a mesh, excluded by the bounded one-point density on refining the mesh. One then removes the derivative bound. The same holds for large finite $N$. For fixed $m$, joint convergence of the count and the smoothed count now follows from analytic convergence and stability at simple zeros. The moment bounds give convergence of the mean square difference. On the limiting interval the level count is constant for levels sufficiently close to zero almost surely, by simplicity, compactness and nonzero endpoints. The $g_m$ concentrate at zero, and the moment bounds control the remaining levels, giving (14).

For separated windows, integrating (13) bounds all smoothed covariances by $C h^{-3/2}$ when $H_0+2\le h\le L/2$, using circle distance. The same bound holds with either or both windows replaced by the actual count by taking level limits for fixed large $N$. This passage uses the same simplicity and moment argument. Thus the difference in (14) has an integrable covariance majorant on distant windows independent of $m,N$. On bounded separations Cauchy–Schwarz and (14) suffice. Formula (11) proves the approximation at the fluctuation scale. Consequently

$$
 \frac{K_N-\mathbb E K_N}{\sqrt L}\Longrightarrow\mathcal N(0,\sigma^2),\qquad
 \frac{\operatorname{Var}K_N}{L}\longrightarrow
 \sigma^2=\int_{\mathbb R}\operatorname{Cov}(C(0),C(h))\,dh<\infty ,
 \tag{15}
$$

where $C$ counts in a unit window of the stationary limit (1). The integral identification follows directly by local convergence and the same domination. This window argument includes the contribution of a zero paired with itself.


## 5. Strict positivity from an adjoint character

Compare the count with the integral of $G_N=4 f_N^2-1$. This is the character of the spin-one representation. In (1) its limit $G$ has mean zero. By Haar orthogonality and the mean rotation of the Brownian product,

$$
 \mathbb E G(0)G(h)=\tfrac13\mathbb E\operatorname{tr} R(Q_1(h))
                 =e^{-4h^2/3},\qquad
 I_*=\int_{\mathbb R}e^{-4h^2/3}\,dh=\frac{\sqrt{3\pi}}2 .
$$

Thus the variance per length of the integrated probe tends to $I_*$ by §2. Its covariance per length with $K_N$ tends to $\int_{\mathbb R}\mathbb E[C(0)G(h)]\,dh$ by the single-speed version of (13), the window argument and local convergence.

We evaluate this last integral. Conditional on the Brownian curve the Haar endpoint makes $f$ a projection of a unit quaternion curve onto a uniform direction. The coarea calculation of Zhang and Cui, §4, with the bounded factor $G(h)$ inserted, and stationarity give

$$
 \mathbb E[C(0)G(h)]=\int_0^1 k(h-x)\,dx,\qquad
 k(r)=\frac2\pi\,\mathbb E\!\left[
 |b|\,\operatorname{tr}\big(R(i n\cdot\sigma)R(Q_1(r))\big)\right],
 \quad b=\frac{n\cdot W(1)}{\sqrt3}.
$$

Here conditioning $f(0)=0$ restricts $V$ to $i n\cdot\sigma$ on its equator, the density factor is $2/\pi$, and rotational invariance allows a fixed unit $n$. Equivalently apply the level approximation of §4 first at a single point under Haar and then integrate in the window. At a level near zero the conditional vector has length $\sqrt{1-f(0)^2}$, so dominated convergence applies. The bound following (13), first for level smoothings and then in the local limit, makes $k$ integrable.

The signed measure in $b$ weighted by the trace in this formula has Fourier transform

$$
 e^{-t^2/6-4r^2/3}\left(1-2\cosh(2tr/3)\right).
 \tag{16}
$$

Indeed let $J_n$ be the skew matrix for cross product with $n$. The rotation noise generators in (1) are $-2r J_{e_i}/\sqrt3$, up to the common orientation convention, and $\sum J_{e_i}^2=-2I$. Applying Itô's rule also to the scalar exponential of $it n\cdot W/\sqrt3$ gives the mean matrix at time one as the scalar exponential in (16) times $\exp(-2itr J_n/3)$. The half turn $R(i n\cdot\sigma)$ is one on the axis and minus one on its perpendicular plane, proving (16).

For a justification of the integrated first absolute moment, Fourier inversion of (16) gives a density bounded in absolute value by
$(e^{-4r^2/3}+2e^{-2r^2/3})$ times the centered normal density of variance $1/3$. This follows by completing the square in the two shifted Gaussians in $t$. We can therefore integrate the signed measure in $r$ before taking the moment. Its transform becomes

$$
 I_*(e^{-t^2/6}-2e^{-t^2/12}).
$$

The two normal variances are $1/3$ and $1/6$. The limiting covariance per length is consequently
$(2/\pi) I_* \sqrt{2/(3\pi)}(1-\sqrt2)$, which is nonzero. By Cauchy–Schwarz the variance in (15) is at least the square of this number divided by $I_*$. Since $L=\pi\sqrt N$, $v=\pi\sigma^2$, which proves the stated bound and both limits.

## Sources and scope

The physical normalization, one-center limit and the local analytic and counting arguments build on [Xinglang Zhang and Zhiqing Cui, *Exact orthogonality in a random Ising ring*](https://github.com/DelicateNorman/random-ising-orthogonality/blob/a190783d3cabf661ea7394e78ca884f6de3a26c8/proof.md), linked in [the original proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/14206). The transfer estimates here use the perpendicular axes and independent uniform phases of that specific model. The Gaussian comparison of [Federico Dalmao](https://arxiv.org/abs/1504.05355) concerns a different law with the same normalized covariance. No universality in the phase law or pulse angle is assumed.
