# Small heights and a bound uniform over every stretching step

This supplement uses the conventions and the large-height and analyticity results of [the main proof](proof.md). The angle equations in the diagnostic of [Zhang and Cui, §7](https://github.com/DelicateNorman/split-circle-film/blob/97bdae05e9227d4c3df16a3caca5068554296b7a/proof.md) suggest using a different aspect ratio near zero. We construct the solution directly in a wide rectangle and verify that it projects to the required disk.

**Theorem.** Put $\sigma=\pi/2$ and $a=F(H)/(2H)$. As $a\to\infty$,
$$
            H=2\pi e^{-\sigma a}\exp h(a),\qquad
        |h|+|h'|+|h''|\le C e^{-\delta a}                         \tag{9}
$$
for some $C,\delta>0$. Thus
$$
 F(H)=\frac4\pi H\log(2\pi/H)+o(H),\qquad
                  F''(H)\sim-\frac4{\pi H}.                      \tag{10}
$$
There are $0<H_-<H_+<\infty$ and a finite integer $N$ independent of $s>0$ such that $R_s$ has strictly positive derivative below $H_-$ and strictly negative derivative above $H_+$. It has at most $N$ critical points counted with multiplicity on the whole positive axis. We do not obtain $N=1$.

## 1. Constructing the graph

Work on $-a<r<a$, $0<t<1$. For an even continuous $g>0$ of integral $\pi$, let $U$ be harmonic, zero on the two sides, with $U_t=0$ at $t=0$ and $U_t=g$ at $t=1$. Write $A(r)=U(r,1)$. We seek
$$
                        g(r)=H\cosh A(r).                         \tag{11}
$$
The solution of the linear mixed problem has a continuous top trace, as also follows from the kernel below. For example the sine expansion on $(-a,a)$ has top coefficients equal to the flux coefficients times $\coth \xi/\xi$ at the positive Dirichlet frequencies $\xi$. Thus the trace is in $H^1_0$. The harmonic conjugate $\beta$ for $U+i\beta$ vanishes on the middle $t=0$ after fixing its constant. Its top trace has derivative $-g$, and is odd in $r$. Both functions extend continuously to the closed rectangle. Indeed the series for $U$ and its conjugate converge absolutely and uniformly there by Cauchy–Schwarz on the flux coefficients and the inverse frequencies. Extend $U$ evenly and $\beta$ oddly in $t$ to $-1<t<1$. By positivity of the top flux, $U>0$ in the interior, as follows by testing against the negative part and the strong maximum principle.

Define the horizontal complex coordinate $Z$ by $Z(0,0)=0$ and
$$
         Z_r=H e^{i\beta}\cosh U,\qquad
         Z_t=iH e^{i\beta}\sinh U .
$$
The Cauchy–Riemann equations give equality of mixed derivatives and harmonicity of $Z$. The surface $(\Re Z,\Im Z,Ht)$ is conformal and harmonic. The sides have constant horizontal images since $U=0$ there. On the top, $\theta=\pi/2-\beta$ increases from zero to $\pi$ with derivative $g$. By (11), $Z_r$ is exactly the derivative of $-\cos\theta+i\sin\theta$. The additive offset vanishes by the left-right symmetry and the fact that both sides meet the real image of the middle. The bottom is the reflected semicircle. In the interior the horizontal Jacobian is $H^2\cosh U\sinh U>0$. The boundary winds once about each point of the disk, with the sides collapsed to its two endpoints. The maximum principle for linear projections places the interior inside the disk. The degree formula now gives exactly one preimage of each interior point. This proves that the minimal surface is the required bounded graph by uniqueness. On the middle, $u_y=1/\sinh U$ and $dx=H\cosh U\,dr$. Consequently $F=2aH$ exactly.

## 2. Top kernel and the limiting flux

The Neumann-to-Dirichlet kernel on top, acting on even $g$, has the representation
$$
 \begin{split}
 A(r)&=\frac{\pi a}{2}+\int_{-a}^a
               \{-|r-s|/2+k_a(r,s)\}g(s)\,ds,\\
 k(x)&=-\frac1\pi\log(1-e^{-\pi x})\quad(x>0),\\
 k_a(r,s)&=\sum_{j\in\mathbb Z}
      \{ k(|r-s+4ja|)-k(|r+s+2a+4ja|)\}.
 \end{split}                                                       \tag{12}
$$
Logarithmic singularities are integrated. To see this, expand the harmonic function in cosines of $m\pi t$. Its constant mode is the Dirichlet inverse of $-\partial_r^2$ applied to $g$. The Green kernel is $a/2-|r-s|/2-rs/(2a)$, giving the first two terms by evenness and mass. Each mode $m\ge1$ contributes on top twice the Dirichlet inverse of $-\partial_r^2+(m\pi)^2$ applied to $g$, by integration by parts in $t$. Its free kernel after doubling is $e^{-m\pi|r-s|}/(m\pi)$. Odd images enforce the side conditions. Summation gives (12), also justified by the integrable logarithmic bound.

On the infinite interval let
$$
 R_\infty(r,s)=\frac{|r|-|r-s|}{2}+k(|r-s|),\qquad
 g_0(r)=\sigma\operatorname{sech}(\sigma r),\qquad
 v_0(r)=-\log(1+e^{-2\sigma|r|}).
$$
Then $\int_\mathbb R g_0=\pi$ and
$$
               v_0(r)=\int_\mathbb R R_\infty(r,s)g_0(s)\,ds .
                                                                    \tag{13}
$$
Indeed the harmonic function
$$
       U_0(r,t)=-2\log\left|2\cosh\big(\pi(r+it)/4\big)\right|
$$
has bottom derivative zero, top derivative $g_0$, top value $-\log(2\cosh(\sigma r))$ and asymptotic $-\sigma|r|+o(1)$ uniformly in $t$. The same cosine decomposition on the line gives its constant mode as the convolution with $-|r|/2$, since the affine ambiguity vanishes by evenness and the two end asymptotics. The nonconstant modes decay and use the free kernels in (12). Adding $\sigma|r|$ on top proves (13).

For an interval of half-width $a$ write
$$
 R_a(r,s)=\frac{|r|-|r-s|}{2}+k_a(r,s),\qquad
 A(r)=\sigma(a-|r|)+v(r),\quad H=2\pi e^{-\sigma a+h}.
$$
We use $R_a$ also for its integral operator. Equations (11)–(12) with the mass constraint become
$$
 \begin{split}
 g(v,h;r)&=\pi e^h\big\{e^{-\sigma |r|+v(r)}
                         +e^{-2\sigma a+\sigma |r|-v(r)}\big\},\\
 \mathcal B_a(v,h)&=\left(v-R_a g(v,h),\ \int_{-a}^a g(v,h)-\pi\right)=0 .
 \end{split}                                                       \tag{14}
$$
The unknowns are an even continuous function and a scalar, with the maximum of the two sup norms. We center at $(v_0,0)$ restricted to the interval. The first exponential with its factor $\pi$ then gives exactly $g_0$.

## 3. Bounds on the integral equation

Here and below a bound $O(e^{-\delta a})$ allows reducing the positive absolute $\delta$. We detail the estimates, including the dependence on $a$ needed to differentiate the answer.

For large real $a$, $R_a$ maps densities bounded in modulus by $M e^{-\sigma|s|}$ to functions bounded by $C M$ and tending uniformly to zero at large $|r|$ if the densities are even. Indeed the absolute value of the first kernel in $R_a$ is at most $|s|/2$. On pairing $s,-s$ it vanishes for $|s|\le|r|$. The kernel $k$ is integrable on the line after even extension, with exponential tails. Its convolution with the displayed envelope decays exponentially. All images except $k(|r-s|)$ give an exponentially small contribution uniformly in $r$. On $|s|\le a/2$ their distances are at least $a/2$ and grow in steps of order $a$ apart from a bounded number. On the rest the envelope is exponentially small and the sum of integrals of the absolute image kernels is bounded by a constant, by translating and reflecting disjoint intervals. These estimates also show that on each fixed compact $r$ interval the outputs of bounded such densities along $a\to\infty$ are asymptotically equicontinuous. For the main convolution use translation continuity in $L^1$ of $k$, and for the first kernel its uniform Lipschitz bound.

It follows from (13) that
$$
                     \|\mathcal B_a(v_0,0)\|=O(e^{-\delta a}).    \tag{15}
$$
Indeed truncation of the line integral costs an exponentially small tail, including the factor $|s|$. The second exponential in (14) is $O(e^{-\sigma a})$ and its contribution is still exponentially small even with a polynomial loss in $a$.

For parameter derivatives identify every space with even continuous functions on $[-1,1]$ by $r=ax$, $s=ay$. We record a useful uniformity of (15). Center $\mathcal B_a$ at $(v_0(a\,\cdot),0)$ and vary $a$ in a complex disk of radius $1/4$ about a large real number $a_0$. In the formulas for distances use $a|x-y+4j|$, $a|x+y+2+4j|$, $a|x|$ etc., and the measure $a\,dy$. Use the series for $k$ on the right half-plane and
$$
                     v_0(ax)=-\log(1+e^{-2\sigma a|x|}).
$$
These are analytic continuations of the real formulas. The latter is uniformly bounded there, and $|k(az)|\le k((\Re a)z)$ for real $z>0$. The preceding integral bounds apply with $\Re a$ in place of $a$ and bounded factor $|a|/\Re a$. Thus the centered maps are analytic and uniformly bounded on these disks and on a fixed small ball of complex function and scalar perturbations. One can verify analyticity of the integral maps by integrating Cauchy's formula under these bounds, using the integrable logarithmic singularities. The infinite identity (13) after the same rescaling holds by analytic continuation in $a$ for fixed $x$. The same image, truncation and second-exponential estimates therefore give (15) throughout each disk with $a_0$ in the exponent. Cauchy's estimates give uniformly bounded derivatives of the centered maps through order three on smaller balls. At zero perturbation the first two parameter derivatives of the residual are exponentially small.

## 4. Uniform invertibility

For each fixed large $a$ the derivative of (14) in $(v,h)$ at $(v_0,0)$ is identity plus compact on the product space. The integral part is compact by the weak logarithmic singularities, or by translation continuity as in §3, and scalar terms have finite rank. We prove a uniform lower bound by contradiction.

Suppose $a\to\infty$ and unit perturbations $(V_a,b_a)$ have derivative images tending to zero. The density variations $f_a$ are bounded by $C e^{-\sigma |r|}$ by (14), with
$$
 V_a-R_a f_a\to0,\qquad \int_{-a}^a f_a\to0 .
$$
The estimates in §3 give a subsequence with $b_a\to b$, $V_a\to V$ locally uniformly and $V_a$ uniformly small outside large compact intervals along the sequence. Hence $\max(\|V\|_\infty,|b|)=1$. The second exponential disappears in the limit. Passing to the limit gives
$$
 f=g_0(V+b),\qquad \int_\mathbb R f=0,\qquad
 V(r)=\int_\mathbb R\{-|r-s|/2+k(|r-s|)\} f(s)\,ds .             \tag{16}
$$
The subtracted mass term vanishes, and $V$ is even and tends to zero at both ends.

Let $W$ be the harmonic extension from the last formula by the free cosine kernels of §2 with flux $f$. Thus $W$ has bottom Neumann data zero and top value $V$. It is bounded and of finite Dirichlet energy. In detail, its constant mode has derivative given by a tail integral of $f$ and decays at both ends by the zero mean, evenness and exponential decay of $f$. The other cosine coefficients are convolutions with $(-1)^m e^{-m\pi|r|}/(m\pi)$, bounded by $C/m^2$. Their energies sum finitely by the bound $2\|f\|_2^2/(m\pi)^2$ for each, from the one-dimensional resolvent. This also justifies the weak flux condition by testing on finite cosine sums and passing to the limit.

Reflect evenly across $t=0$. On the full strip $-1<t<1$, the bounded finite-energy harmonic function $W+b$ has normal derivative $g_0(W+b)$ on both horizontal boundaries. The conformal map
$$
                 \zeta=\tanh(\pi(r+it)/4)
$$
takes the strip to the unit disk. The boundary length scale is exactly $\sigma\operatorname{sech}(\sigma r)=g_0(r)$. Thus the transported function $w$ satisfies $\partial_\nu w=w$ on the unit circle. Initially this weak identity holds away from the two images of infinity. It extends across them by logarithmic cutoffs, using finite energy, boundedness and the vanishing Dirichlet energies of cutoffs supported in shrinking disks and equal to one near their centers. By the usual harmonic Fourier expansion on the disk only first harmonics can occur. The separate even symmetries in $r,t$ become reflection symmetry in both coordinate axes and exclude both first harmonics. Hence $W+b=0$. Since $V$ decays, $b=0$ and $V=0$, a contradiction.

This lower bound and the Fredholm alternative give inverses of uniformly bounded norm for all sufficiently large $a$.

## 5. Solving and differentiating

In the fixed space from §3 put $X=(v-v_0,h)$ and denote the centered equation by $B(a,X)=0$. Its derivative $L_a=B_X(a,0)$ is uniformly invertible. By (15) and the uniform second derivative bound, $X\mapsto X-L_a^{-1}B(a,X)$ is a contraction into a ball of radius $C e^{-\delta a}$ about zero for a sufficiently large fixed $C$ and all sufficiently large real $a$. This yields a real solution. It is unique in a fixed small ball by the same derivative bound. The solution varies smoothly by the implicit function theorem, and $B_X(a,X)$ stays uniformly invertible. Since $B_a(a,0)$ and $B_{aa}(a,0)$ are exponentially small, the bounded mixed derivatives through order three give the same estimates at the solution. Differentiating twice therefore yields $\|X'\|+\|X''\|=O(e^{-\delta a})$.

In (14) the density is positive with total mass $\pi$. Section 1 thus supplies an actual graph, proving (9). The resulting height is strictly decreasing to zero, so all sufficiently small positive heights are covered. Since $d\log H/da=-\sigma+O(e^{-\delta a})$ with derivative $O(e^{-\delta a})$, differentiating $F=2aH$ gives
$$
 F'=2a-\frac2\sigma+o(1),\qquad
 H F''=-\frac2\sigma+o(1).
$$
This proves (10).

## 6. Uniform control of critical points

Put $L=F'/D$. By (10),
$$
                L'=F''/D+(F'/D)^2<0
$$
for all sufficiently small $H$, and $L(H)\to+\infty$ there. On the complement of this initial interval $L$ is bounded by the main proof, with limit $\pi$ at infinity. Taking $H_-$ sufficiently small gives $L(H)>L(H+s)$ below $H_-$ for every $s>0$, by strict decrease within the initial interval and the bound outside it. This is exactly the sign of $(\log R_s)'$. The main proof supplies $H_+$.

Finally on the compact interval $[H_-,H_+]$ consider
$$
                   G_s(H)=\frac{L(H)-L(H+s)}{1-e^{-s}} .
$$
For any sequence of steps one can extract a subsequence converging in $[0,\infty]$. The functions converge with every fixed number of derivatives on this interval. At step zero the limit is $-L'$, by differentiation, and at infinity it is $L-\pi$, by the convergent expansion of §6 of the main proof. At a finite positive step the limit is the same formula. All these limits are real analytic and none is identically zero, by the strict signs and the endpoint behavior. Each has finitely many zeros on this compact interval. Around each zero a derivative of finite order stays nonzero, and hence does the corresponding derivative along the subsequence eventually. Rolle's theorem bounds the number of zeros there including multiplicities, and uniform convergence excludes other zeros away from these neighborhoods. This contradicts any sequence with unbounded counts and proves the asserted uniform bound.
