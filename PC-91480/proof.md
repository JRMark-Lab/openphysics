# A single threshold for the first scattering

## 1. What is decided by the first derivative

In [PC-91480](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91480), write $A(s;a,g)$ for the absorbed fraction at scattering depth $s$, absorption depth $a$ and Henyey–Greenstein parameter $g$. Use the unit slab, uniform incoming radiance on both faces and spherical probability measure of that question.

**Theorem.** For each $0\le g<1$ there is exactly one absorption depth $a_0(g)>0$ for which $A_s(0;a,g)=0$. This derivative is strictly positive below $a_0(g)$ and strictly negative above. The zero as a function of $a$ is simple. The first-scattering threshold $a_0$ extends to a positive finite $C^1$ function on $[0,1]$, is real analytic for $0\le g<1$, and has
$$
                      a_0'(0)>0,\qquad a_0'(1)>0.               \tag{1}
$$
The threshold at 1 refers to the limiting derivative per unit *reduced* scattering depth $(1-g)s$. The single simple crossing at fixed angular law also holds for **any** rotationally invariant transition on the sphere with deflection angle strictly between zero and $\pi$ almost surely. In this class the sharp universal upper bound on the threshold is the positive root of $(1+a)e^{-a}=1/2$, approached by small fixed deflection angles.

Thus the two cases in the question always divide the absorption axis into two intervals. For the Henyey–Greenstein family the initial enhancement at small $a$ can be taken uniform in $g$, and the threshold moves strictly upward with anisotropy near both ends. We make no monotonicity claim in the interior of the $g$ interval. The result concerns the first derivative at zero scattering. It leaves open the possible extra stationary points of $A$ at positive scattering outside known cases.

[Zhang and Cui, §§3–4 and 9–11](https://github.com/DelicateNorman/diffuse-slab-absorption/blob/02c1c60c478174424589b7a68f55d027a63bfcec/proof.md) obtain the unique initial threshold and the full shape at $g=0$, initial enhancement and suppression in the two absorption limits for fixed $g<1$, and an anisotropic example. [Xie, §§1–7](https://github.com/zqxie77/physics-commons/blob/9e74f9cb451c251d2895cc50944304d6cf7751cb/solutions/zqxie77/PC-91480/submission/proof.md) proves the shape criterion for $g\le10^{-4}$ and gives exclusions at large optical depths for all $g$. We use the derivative identity of those works and a geometric representation by the projected width of a triangle.

## 2. The projected triangle

For a rotation-invariant transition $P$ let $v$ be uniform on the sphere, $w$ sampled from $P(v,\cdot)$, and let $\mu,\nu$ denote their signed direction cosines relative to the slab normal. Both directions have uniform marginals. The transition can equivalently be sampled by first drawing the angle $\alpha$ between the directions and then taking a uniform common rotation of a fixed pair with that angle.

At $s=0$ the radiance from the upstream boundary is
$$
  I(x,v)=
    \begin{cases}e^{-a x/\mu},&\mu>0,\\
                  e^{-a(1-x)/|\mu|},&\mu<0 .
    \end{cases}
$$
Write $B=1-I$ and $\mathcal R f(x,v)=f(x,-v)$. Then
$$
 D(a,P):=\tfrac12 A_s(0)=
 \int_0^1 \langle\mathcal R B,(1-P)B\rangle\,dx .                \tag{2}
$$
Indeed integration along rays gives a bounded inverse of $\mu\partial_x+a$ with zero inflow, of norm at most $1/a$ on bounded functions. A Neumann series at zero gives the derivative of radiance solving the same left side with source $(P-1)I$ and zero inflow. The formal adjoint on $\mathcal R B$ gives $a$ with zero outflow. Integration by parts along the rays gives (2).

Take two independent unit exponential variables $E_1,E_2$, independent of the angles. Represent the factors in $\int_0^1 B(x,-v) B(x,w)\,dx$ by independent threshold events. If $\mu,\nu$ have the same sign, the allowed $x$ interval has length
$$
          \left(1-\frac{E_1|\mu|+E_2|\nu|}{a}\right)_+ .
$$
For opposite signs the sum is replaced by the maximum. Put $t=E_1+E_2$, $p=E_1/t$, $q=1-p$. The joint density is $t e^{-t}$ on $0<t<\infty$, $0<p<1$. Thus the second term of (2) uses the random variable
$$
      R=\max\{p|\mu|,\ q|\nu|,\ |p\mu+q\nu|\}.
$$
Equivalently $R$ is the width along a uniform direction $n$ of the triangle with vertices $-pv,0,qw$, with $v,w$ now fixed at the sampled angle. The first term uses $w=v$ and gives the uniform random variable $U=|\mu|$ on $[0,1]$.

Write $F$ for the distribution function of $R$, over all angles and $p$. Integration over $t$ gives
$$
 \begin{aligned}
   D(a,P)&=\mathbb E[H_a(U)-H_a(R)],\\
   H_a(r)&=\int_0^\infty (1-tr/a)_+\,t e^{-t}\,dt,\\
   aD(a,P)&=\int_0^1 K(a/r)[r-F(r)]\,dr,\qquad
                 K(y)=\int_0^y t^2 e^{-t}\,dt .                 \tag{3}
 \end{aligned}
$$
The last identity follows from $-a H'_a(r)=K(a/r)$ and integration of the distribution functions. The angular normalization has not been changed.

## 3. A median bound for projected width

Fix $0<p<1$ and $0<\alpha<\pi$. Denote the conditional distribution function of $R$ by $F_{p,\alpha}$ and the longest side by $L$. We prove
$$
 \frac{F_{p,\alpha}(r)}r\ \text{is nondecreasing on }(0,L],
 \qquad F_{p,\alpha}(1/2)\ge1/2 .                               \tag{4}
$$
In particular $1/2\le L\le1$. Place the longest side from $0$ to $L e_1$, with third vertex $cL e_1+b e_2$, $b>0$ and $0\le c\le1$. The last restriction follows since both remaining lengths are at most $L$. By symmetry take $n\cdot e_1$ uniform on $[0,1]$. Condition on $L n\cdot e_1=ru$ with $0\le u\le1$. Width at most $r$ requires that the third projection lie in $[ru-r,r]$. For uniform azimuth $\phi$ this says
$$
 -\frac{r(1-(1-c)u)}{b\sqrt{1-(ru/L)^2}}
     \le \cos\phi\le
  \frac{r(1-cu)}{b\sqrt{1-(ru/L)^2}} .
$$
For fixed $u<1$ the interval expands as $r$ increases up to $L$. Its probability integrated in $u$ and divided by $L$ is $F_{p,\alpha}(r)/r$. This proves the first assertion and shows that the ratio tends to zero at zero.

For the second assertion exchange directions if necessary so that $p\le1/2\le q$, and put $\lambda=p/q$. Since $p|\mu|\le1/2$, the only ways to exceed the half-width on the positive side are
$$
        q\nu>1/2\quad\hbox{or}\quad q\nu\le1/2<q\nu+p\mu .
$$
The negative side is the antipodal event. The first probability is $(1-1/(2q))/2$. In the second put $q\nu=1/2-pt$, $0\le t\le1$. Its probability is
$$
     \frac{p}{2q}\int_0^1
        \Pr\{\mu>t\mid \nu=1/2+\lambda(1/2-t)\}\,dt.             \tag{5}
$$
We show this integral is at most $1/2$.

Pair $t_\pm=1/2\pm d$, $0<d<1/2$, with $u_\pm=1/2\mp\lambda d$ the corresponding conditioning values. Given $\nu=u$, the other cosine is $u\cos\alpha+\sqrt{1-u^2}\sin\alpha\cos\phi$. Define
$$
       h_\pm(\alpha)=
       \frac{t_\pm-u_\pm\cos\alpha}{\sqrt{1-u_\pm^2}\sin\alpha}.
$$
If the probability at $t_+$ is zero the sum of the pair is already at most one. Otherwise
$$
        \alpha>\alpha_0=\arccos u_+-\arccos t_+>0,
$$
since for smaller angles even the maximal possible cosine does not exceed $t_+$. At $\alpha_0$ we have $h_+=1$ and $h_-\ge-1$. For the latter, the function
$\arccos(1/2-d)+\arccos(1/2+d)$ decreases with $d$ by differentiation. Comparing $\lambda d$ and $d$ gives
$$
                  \alpha_0\ge\arccos t_- -\arccos u_- .
$$
Thus $\cos(\arccos u_-+\alpha_0)\le t_-$, as both angles being compared lie in $[0,\pi]$. This proves the claim at $\alpha_0$. The sum $(h_++h_-)\sin\alpha$ is nondecreasing in $\alpha$ because $u_\pm\ge0$. Hence $h_++h_-\ge0$ for the relevant angles. Symmetry of $\cos\phi$ proves the sum of the two probabilities is at most one. This gives (5) at most $p/(4q)$ and the union of the positive and negative sides has probability at most $1/2$. The proof of (4) is complete.

## 4. One change of sign for all noncollinear angular laws

Let $w_{p,\alpha}(r)=r-F_{p,\alpha}(r)$. Its ratio to $r$ decreases weakly on $(0,1/2]$, tending to one at zero by §3. On $[1/2,L]$ it is nonpositive by (4), and for $r\ge L$ it equals $r-1$. Also $F_{p,\alpha}(r)\le r/L\le2r$. Consequently the same sign conclusions hold after averaging in $p,\alpha$, with the limit at zero justified by domination. The average $w(r)=r-F(r)$ has strictly negative integral. In fact with $\ell=|pv+qw|$ we have
$$
            \int_0^1 w_{p,\alpha}(r)\,dr
               =\mathbb E[R\mid p,\alpha]-1/2
               =\frac{\ell-1}{4}<0.                             \tag{6}
$$
For three projected vertices their range equals half the sum of the three absolute projected differences. A side of length $d$ has mean absolute projection $d/2$, giving (6).

It follows that $w$ is positive near zero and has just one transition from nonnegative to nonpositive, allowing a zero interval. The function $aD$ in (3) tends to $2\int_0^1 w<0$ as $a$ tends to infinity. At zero we have $D(a,P)\sim a/2$. Indeed after $r=au$, the integral $D(a,P)/a$ has integrand
$u K(1/u) w(au)/(au)$ on $u\le1/a$. The last factor is bounded in absolute value by one and tends to one. Integration in the opposite order gives $\int_0^\infty u K(1/u)\,du=1/2$.

Every zero is simple with strictly negative slope. To see this, the logarithmic derivative of $K$ is controlled by
$$
        \frac{y K'(y)}{K(y)}
           =\left(\int_0^1 v^2 e^{y(1-v)}\,dv\right)^{-1}.
$$
This is strictly decreasing in $y>0$. Hence $a\partial_a\log K(a/r)$ increases strictly with $r$. In the derivative of (3) at a zero, subtract its value at the sign transition from this multiplier. Both nonzero sign regions then contribute strictly negatively in total. Differentiation under the integral is justified by the bounded multiplier. The endpoint signs and this strict crossing prove existence and uniqueness.

## 5. The singular forward limit

For the Henyey–Greenstein law put
$$
       Q(a,g)=D(a,\mathcal P_g)/(1-g),\qquad 0\le g<1.
$$
In (3) this uses the angular measure with $c=\cos\alpha$ and density
$$
        \rho_g(c)=\frac{1+g}{2(1+g^2-2gc)^{3/2}},\qquad -1<c<1 .
$$
The limiting measure $\rho_1(c)\,dc$ is infinite, but the projected differences are integrable. Indeed $1-L\le1-\ell\le2pq(1-c)\le(1-c)/2$, so
$$
     (w_{p,\alpha}(r))_- \le r(1/L-1)\le r(1-c),\qquad
     \int_0^1 |w_{p,\alpha}(r)|\,dr\le 1-c                       \tag{7}
$$
by (6). For $g\ge1/2$ the densities are bounded by $(1-c)^{-3/2}$. Thus (3) with $w$ replaced by the integral of $w_{p,\alpha}$ against $dp\,\rho_g(c)\,dc$ defines a continuous extension of $Q$ to $g=1$ for each $a>0$. The $a$ derivative is also continuous there by the same domination, locally uniformly in positive $a$.

The resulting signed function of $r$ at $g=1$ has the same single transition of sign. Its ratio to $r$ decreases weakly up to $1/2$ and is nonpositive from there on, by (4) and (7). It is finite almost everywhere by (7), hence finite throughout the open first interval by monotonicity and the lower bound. As $r\downarrow0$ the ratio tends to $+\infty$ by monotone convergence after adding $1-c$ to each conditional ratio before integration. The total integral remains strictly negative by (6). For small $a$ the contribution in (3) from $0<r<a$ is bounded below by a positive constant times $a^2$, whereas the negative part is $O(a^3)$ since it is separated from zero and $K(y)\le y^3/3$. Thus $Q(a,1)$ too has one simple positive zero in $a$ by §4. In particular all zeros define a continuous threshold $a_0(g)$ on the compact interval $[0,1]$, by bracketing any zero between two fixed $a$ values of opposite sign.

## 6. A sharp universal upper bound

Denote by $a_{\rm B}$ the unique positive root of
$$
                         (1+a_{\rm B})e^{-a_{\rm B}}=1/2 .
$$
All thresholds proved above, including the limiting one at $g=1$, are strictly less than $a_{\rm B}$. This upper bound is sharp among noncollinear rotationally invariant angular laws.

Fix $p,\alpha$ as in §3, write $D_{p,\alpha}$ for the conditional difference in (3) and keep $\ell=|pv+qw|$. The projection of the side joining the two nonzero vertices has absolute length $\ell U$ for a uniform $U$ on $[0,1]$. We may use this same $U$ in the first term of (3), as dependence between the two terms has no effect on their expected difference. Since $R\ge\ell U$,
$$
 aD_{p,\alpha}(a)=
 \mathbb E\int_{\ell U}^R K(a/r)\,dr-
 \mathbb E\int_{\ell U}^U K(a/r)\,dr .                           \tag{8}
$$
The first term is strictly less than $2\mathbb E(R-\ell U)=(1-\ell)/2$ by (6). The second is at least
$$
 (1-\ell)\int_0^1 u K(a/u)\,du
           =(1-\ell)\{1-(1+a)e^{-a}\},
$$
by monotonicity in $r$ and a change of integration order. This proves the strict upper bound after averaging.

Both comparisons are asymptotically equalities after division by $1-\ell$ as $\alpha\downarrow0$. In the first term $R>\ell U$ requires direction cosines of opposite signs. There $R\le|\mu-\nu|\le|v-w|$, so $K(a/r)$ tends to two uniformly over its integration range. In the second term $K(a/r)$ is uniformly continuous on $0\le r\le1$ with its limit at zero. These statements are uniform for $a$ in compact subintervals of $(0,\infty)$ and $0<p<1$. As $c=\cos\alpha\uparrow1$ we have $(1-\ell)/(1-c)=2pq/(1+\ell)\to pq$. Thus, writing $D_c(a)=\int_0^1 D_{p,\alpha}(a)\,dp$,
$$
        \frac{D_c(a)}{1-c}\ \longrightarrow\
          B(a)=\frac{(1+a)e^{-a}-1/2}{6a}.                        \tag{9}
$$
Taking a fixed scattering angle tending to zero makes the threshold tend to $a_{\rm B}$ by (9) and the unique sign change. In particular the simple upper bound is sharp even within fixed-angle scattering.

## 7. How the threshold moves at the two ends

Equation (2) with the explicit Henyey–Greenstein density gives real analyticity of $Q(a,g)$ for $a>0$ and $|g|<1$, by taking small complex neighborhoods with $\operatorname{Re} a>0$. At $g=0$ the derivative of the transition density with respect to spherical probability measure is $3v\cdot w$, the orthogonal projector kernel on first harmonics. Reversal has negative sign on this space. Consequently
$$
 Q_g(a,0)=Q(a,0)+3\int_0^1|\langle v I(x,v)\rangle|^2\,dx .
$$
The last term is strictly positive by the nonzero first moment near either face.

At $g=1$ the limit measure is singular. We show
$$
                 Q_g(a,1)=B(a)-Q(a,1) .                          \tag{10}
$$
For $0\le g<1$ we have $\int_{-1}^1 (1-c)\rho_g(c)\,dc=1$, by direct integration or the first angular moment $g$ of Henyey–Greenstein scattering. Dominated convergence gives the same identity at one. With $d_c(a)=D_c(a)/(1-c)$, write
$$
 Q(a,g)=B(a)+\int_{-1}^1 (1-c)\rho_g(c)[d_c(a)-B(a)]\,dc .
$$
The bracket is bounded by (7) on compact positive $a$ ranges and tends uniformly to zero as $c\uparrow1$ by (9). Pointwise for $c<1$, $\partial_g\rho_g(c)\to-\rho_1(c)$. Moreover the signed measures $(1-c)\partial_g\rho_g(c)\,dc$ have uniformly bounded total variation for $1/2\le g<1$. Indeed, writing $u=1-c$ and $\delta=1-g$, the absolute density is bounded by a constant times
$$
                  u^{-1/2}+\frac{\delta u}{(\delta^2+u)^{5/2}}.
$$
The second term has bounded integral by $u=\delta^2 v$. Splitting at a fixed small $1-c$ and then letting the split approach zero proves (10) by differentiation for $g<1$ and passage to the limit. This also proves continuity of $Q_g$ at the endpoint. The correction $B(a)$ accounts for the concentration of the differentiated measure there.

At each threshold $Q_a<0$ by §4, including the limiting case by §5. The implicit function theorem gives analyticity for $0\le g<1$, and $a_0'=-Q_g/Q_a$ extends continuously to one, giving the one-sided derivative there. Since $a_0(1)<a_{\rm B}$, (10) is strictly positive at that zero. The formula at $g=0$ gives the same strict sign there. This proves (1).
