# The asymptotic time saved by adaptive identification of half the spins

## 1. The answer as a real number specified by finite convex problems

An unknown set $x$ of exactly half of $n$ spins experiences $H_x=\frac12\sum_{i\in x} Z_i$. Write $T(n)$ for the infimum exposure time for perfect identification with arbitrary fast controls independent of $x$, idle ancillas and a final measurement. Let $n$ range over even integers.

We give a variational value for the limit. It uses only the oscillator chain with coefficients $2\sqrt{j+1}$. In particular the prescription for the constant does not call $T(n)$ at any size.

For an integer $S\ge 4$, put
$$
 M=(S+3)^2,\qquad \Delta=2^{-S^4},\qquad
 d=S^{-1/8},\qquad D_S(z)=(1+z/S^6)^{-S^6}.
$$
For $0\le\lambda\le 2$ use the following finite feasibility test.

* At times $l\Delta$ from $0$ through $S$ take probability vectors $p^l$ on $0,\ldots,M$, starting at the point mass at zero. Write $P_j^l=\sum_{i=0}^j p_i^l$. For consecutive times impose for $0\le j<M$
$$
 |P_j^{l+1}-P_j^l|\le 2\Delta\sqrt{(j+1)(p_j^l+v)(p_{j+1}^l+v)},\qquad
 v=8(S+3)\Delta .                                               \tag{1}
$$
* Denote the final cumulative sums by $P_j$. Impose, for $S^2/4\le j<M$,
$$
 P_j\le D_S\!\left(2(\lambda+S-\sqrt j-d)_+^2\right)+d.           \tag{2}
$$
* For $0\le j\le S^2$, set $a=S-j/S$ and impose
$$
 P_j\le (1+3a)D_S(a(S+2\lambda))(S^2/j)^j .                      \tag{3}
$$
The last power is one at $j=0$.

Let $L_S$ be the largest passing $\lambda$, with value zero if none passes. The feasible set is compact. At each trial value these are second-order cone constraints with prescribed coefficients. Equivalently $L_S$ is specified using just real algebraic numbers and order. The oversized time grid is for a simple exact definition.

**Theorem.** With natural logarithms,
$$
 \boxed{\displaystyle \lim_{n\to\infty}\sqrt n\,(\pi-T(n))
            = 4\lim_{S\to\infty}L_S.}                             \tag{4}
$$
Both limits exist. More precisely, if $c$ denotes the left-hand side, then for all sufficiently large $S$
$$
 0\le 4L_S-c\le 20(\log S)^{-1/6}.                              \tag{5}
$$
This is an exact approximation formula. Its convergence bound is intended for analysis. We do not claim a decimal evaluation or identify the number with a previously conjectured decimal.

The difficulty is the exact endpoint. A bound on the distribution at each fixed quantile leaves room for a tiny probability near level zero, potentially fatal to perfect identification. Condition (3) controls these probabilities down to the very first level. To use it we add a small auxiliary distribution that can carry the required probability current across every edge of the lower tail at once.

## 2. The finite chain and its distance coordinate

We use [Huai-Ming Yu, Theorem 1](https://github.com/hmyuuu/OP/blob/dab4bc1ee33d34ffa984d5e5d7ebe18cc5ec0852/problems/op-0082-adaptive-control-half-spins-field/proof.md). The following is the exact reduction from that theorem in scaled time $s=\sqrt n\,t/4$. Let $k=n/2$, $A=\pi\sqrt n/4$, and put
$$
 h_j=\frac{\sqrt n\sqrt{1-1/(4J^2)}}{2\sqrt{(j+1)(n+1-j)}},
 \qquad J=k-j,\quad 0\le j<k.
$$
A probability path from the point mass at zero is admissible if it is absolutely continuous and
$$
 |\dot P_j|\le\sqrt{p_jp_{j+1}}/h_j,\qquad P_j=\sum_{i=0}^j p_i.
                                                                    \tag{6}
$$
The least time, in the sense of infimum, to reach
$$
 P_j^*=\binom n j/\binom n k,\qquad p_j^*=P_j^*-P_{j-1}^*
$$
is $\sqrt n\, T(n)/4$. We use no numerical bound on this infimum. Nonnegative multiples of admissible paths add to an admissible path of their total mass by Cauchy–Schwarz. A mass can be transferred fractionally or completely across one edge in time at most $\pi h_j$ by splitting it into proportions $\cos^2\theta,\sin^2\theta$ with $\dot\theta=1/(2h_j)$.

For the half-infinite chain use $h_j^\infty=1/(2\sqrt{j+1})$ and the same rule (6). Set
$$
 z=\lim_{m\to\infty}\left(\sqrt m-\sum_{i=1}^m\frac1{2\sqrt i}\right),
 \qquad r_j=z+\sum_{i<j}h_i,\qquad
 \sigma_j=\sqrt n\arcsin\sqrt{j/n}.
$$
On the half-chain $r_j^\infty$ uses $h_i^\infty$. The difference defining $z$ increases and lies in $[0,1]$ by integral comparison, with remainder $O(m^{-1/2})$. Uniformly in the finite chain,
$$
 r_j=\sigma_j+O((j+1)^{-1/2}),\quad r_j\asymp\sqrt{j+1},
 \quad h_j\asymp(j+1)^{-1/2}.                                  \tag{7}
$$
Indeed replacing $h_i$ by $(1-i/n)^{-1/2}/(2\sqrt{i+1})$ costs in total
$O(\sum_{i<k}(n^{-1}+(k-i)^{-2})/\sqrt{i+1})=O(n^{-1/2})$.
In the correction to $h_i^\infty$ one may replace $i/n$ by $(i+1)/n$ at the same cost. The correction is now a right Riemann sum for the increasing function
$((1-u/n)^{-1/2}-1)/(2\sqrt u)$ with end value $O(n^{-1/2})$. Its integral to $j$ is $\sigma_j-\sqrt j$. The spacings $h_i$ decrease, and for $1\le j<k$
$$
 0\le h_{j-1}-h_j\le C(j+1)^{-3/2}
                   + C (j+1)^{-1/2}(k-j)^{-2}.                 \tag{8}
$$
These follow directly by differencing the two factors in $h_j$.

Under the target probabilities,
$$
 A-r_j\ \Longrightarrow\ Y,\qquad
 \Pr(Y\ge y)=e^{-2y^2}\quad(y\ge0).                             \tag{9}
$$
Indeed at $j=k-J$ with $J=O(\sqrt n)$ the distance is $J/\sqrt n+o(1)$ and the binomial ratio is $\exp(-2J^2/n+o(1))$, by the product of successive ratios. For all $J$ this product is at most $\exp(-J^2/n)$ since the factors are $(k-i+1)/(k+i)$ for $1\le i\le J$. Also $A-r_{k-J}\le C(1+J/\sqrt n)$ by (7), first for $J\le n/4$ and then by the trivial bound. Thus the exponential moments of every fixed order are bounded uniformly.

Write $B_n=A-\sqrt n\,T(n)/4$ and $B=\limsup_n B_n$. Time $\pi$ is feasible by independent spin probes, so $B_n\ge0$. From (6), $\frac{d}{ds}\mathbb E r_j\le\sum_{j<k}\sqrt{p_jp_{j+1}}\le1$. Thus $B\le z+\mathbb E Y<2$. We first prove $B\le L_S$ for all large $S$.

## 3. Two necessary conditions at finite oscillator time

Take a subsequence of admissible paths reaching the target at $s_n=A-B+o(1)$. By a diagonal compactness argument their restrictions to fixed times converge locally uniformly in each coordinate to a path on the half-chain. Indeed, (6) gives fixed-coordinate Lipschitz bounds. Probability cannot escape at bounded times by (7) and the bound on the mean distance. The integrated inequalities on each interval give (6) in the limit. We use $p_j(s),P_j(s)$ for this half-chain path below.

### A bound through the main part of the distribution

Let $f(r,s)$ be increasing in $r$. Differentiation along the finite chain and the arithmetic-geometric mean inequality give
$$
 \frac{d}{ds}\mathbb E f(r_j,s)
 \le\mathbb E\left[f_s(r_j,s)+(D_{j-1}+D_j)/2\right],\qquad
 D_i=\frac{f(r_{i+1},s)-f(r_i,s)}{h_i}.                         \tag{10}
$$
Set the two absent slopes to zero. For decreasing $f$ the inequality reverses. At an interior point the difference between the averaged slope and $f_r$ is bounded by
$$
 C |h_{j-1}-h_j|\sup |f_{rr}|+C h_{j-1}^2\sup |f_{rrr}|,        \tag{11}
$$
using adjacent intervals for the suprema. At the top endpoint one may add a fictitious outgoing slope of the prescribed sign to obtain the same one-sided estimate.

Put $F_\lambda(x)=\exp(-2(\lambda-x)_+^2)$. Fix a large integer $S$, a level $S^2/4\le l<M$ and $x=r_l^\infty-S$. Use a smooth increasing cutoff $f(r,s)=\psi((r-s-x)/w)$, zero for argument at most zero and one for argument at least one, with $w=d/3$. Then $f_s+f_r=0$. For $s\ge S$ the active intervals satisfy $r_j\ge s/3$ for large $S$. For fixed $S,x$ the integral of (11) from $S$ to $s_n$ is at most
$$
 Cw^{-3}/S+o_{n\to\infty}(1).
$$
In fact $h_{j-1}^2=O(s^{-2})$, and the second term of (8) is $O(s^{-2})$ except possibly when $k-j<\sqrt n$. Such levels can be active only within $O(1+|x|)$ of $A$ and there the spacing difference is $O(n^{-1/2})$. The fictitious slope at $k$ can use $h_{k-1}$. No active interval meets level zero.

Integrate (10) and pass to the subsequence limit using (9). At time $S$ the expectation is at most $1-P_l(S)$, while at the target it is at least $1-F_B(x+w)$ in the limit. Since $r_l^\infty=\sqrt l+O(1/S)$ and $w^{-3}/S=o(d)$,
$$
 P_l(S)\le F_B(\sqrt l-S+d)+d.                                 \tag{12}
$$
The same argument, with $S$ real and $w$ fixed and then sent to zero, gives for each $x$
$$
 \limsup_{s\to\infty}\Pr(\sqrt j-s\le x)\le F_B(x).              \tag{13}
$$
For example take $l=\lfloor(s+x)^2\rfloor$ in the argument.

### Exponential integrability

To use (13) for unbounded test functions we need a bound on the far left. Take a smooth convex $g$ on $[0,\infty)$ equal to the identity above $3/4$ and constant below $1/4$, with $0\le g'\le1$. Such a function is obtained by integrating a smooth increasing transition of the derivative and matching the identity. For fixed $b>0$ use the decreasing test
$$
 f(r,s)=\exp\{b(s-sg(r/s))\}.
$$
For $y=r/s$ we have $f_s+f_r=bf[1-g(y)-(1-y)g'(y)]\ge0$ by convexity at $1$. The spatial derivatives through order three on an adjacent pair of intervals are bounded by $C_b f(r_j,s)$ for $s\ge1$. Wherever a derivative is active and $s$ is sufficiently large, $r_j\ge s/5$. Now use the reversed (10), (11), and the coarser bound $C(s^{-2}+n^{-1/2})$ in (8) on this region. We obtain
$$
 \frac d{ds}\mathbb E f(r_j,s)
 \ge -C_b(s^{-2}+n^{-1/2})\,\mathbb E f(r_j,s).
$$
The time integral of this coefficient is bounded independently of $n$. At the target $f\le e^{b(s_n-r)}$ since $g(y)\ge y$, so (9) bounds the terminal expectation. For $0\le r\le s$, convexity gives $s-sg(r/s)\ge(s-r)/4$. Passing to the half-chain at each fixed $s$ and using $r_j^\infty-\sqrt j=O(1)$ proves
$$
 \sup_{s\ge1}\mathbb E\exp(b(s-\sqrt j))<\infty
                 \quad\text{for every } b>0.                    \tag{14}
$$

### An exact exponential test on the half-chain

For $a>0$ and $s>a$, the quantity $U_a$ below is nondecreasing.
$$
 U_a(s)= e^{as}\sum_{j\ge0} p_j(s) (1-a/s)^j.                  \tag{15}
$$
Indeed write $q=1-a/s$ and $u_j=e^{as}q^j$. On edge $j$ the largest possible loss in its expectation is
$$
 2(a/s)u_j\sqrt{(j+1)p_jp_{j+1}}
 \le a u_j p_j + a(j+1)u_j p_{j+1}/s^2.
$$
After summation this is exactly $\sum_j \dot u_j p_j$. The sums and derivatives converge on compact intervals in $s>a$ by geometric decay. Continuity extends the comparison to $s=a$, taking $0^0=1$.

For bounded $X=\sqrt j-s$, the factor $u_j$ converges uniformly to $\exp(-2aX-a^2/2)$ as $s\to\infty$. Everywhere $u_j\le\exp(-2aX)$ by $\log(1-a/s)\le-a/s$. Thus (13) and (14) bound the limiting upper expectation by the expectation at $X=B-Y$, by truncation and integration of the distribution functions. In particular
$$
 U_a(S)\le e^{-2aB-a^2/2}\mathbb E e^{2aY}
 \le (1+3a)e^{-2aB}\qquad (0<a\le S).                          \tag{16}
$$
For the second inequality integrate the tail in (9) and complete the square to get $\mathbb E e^{2aY}\le1+\sqrt{2\pi}a e^{a^2/2}$.

Taking $a=S-j/S$ proves the bound (3) with the exponential in place of $D_S$, since $q=j/S^2$ at time $S$ and the weight is decreasing in the level. The case $a=0$ is automatic. Both (2) and (3) follow since $D_S(z)\ge e^{-z}$ for $z\ge0$. Collapse all levels at and above $M$ into $M$, which preserves admissibility by increasing the available last mass. Sampling this path on the time grid gives (1), because each coordinate changes at speed at most $4\sqrt M$. This proves
$$
 B\le L_S\qquad\text{for all sufficiently large }S.             \tag{17}
$$

## 4. Transport between individual levels

We give a direct lemma for the finite chain. In particular there is no need to approximate a point mass at the end.

**Lemma 1.** Moving a point mass from level $j$ to level $l$ costs at most $|r_l-r_j|+C_0$, where $C_0$ is an absolute constant. If $r_j,r_l\ge H$ with $H$ large, the bound improves to
$$
 |r_l-r_j|+O(H^{-1/3}).
$$

**Proof.** Use a nonnegative $C^2$ density $\phi$ supported on $[-1,1]$, positive inside and equal to a positive multiple of the fifth power of the distance to the endpoint near either end. Such a density is obtained by smooth interpolation and normalization. Write $\phi_\delta(x)=\phi(x/\delta)/\delta$.

For an interval of length $h$ immediately to the left or right of $x$, let $A_-,A_+$ be the respective averages of $\phi_\delta$. For $h/\delta$ sufficiently small,
$$
 \sqrt{A_- A_+}\ge (1-C h^2/\delta^2)\phi_\delta(x).            \tag{18}
$$
On a compact interior region this follows from Taylor expansion with cancellation of the linear terms. At an edge, write $w=h/\operatorname{dist}(x,\partial\operatorname{supp}\phi_\delta)$ for interior $x$. For the pure fifth power, the square of the ratio on the left to the value at $x$ is
$$
 \frac{((1+w)^6-1)(1-(1-w)_+^6)}{36w^2}
 \ \ge\ 1+c_0\min(w^2,1)                                      \tag{19}
$$
for an absolute $c_0>0$. For $0<w\le1$ the numerator equals
$36w^2+15w^4+22w^6-15w^8+6w^{10}-w^{12}$.
For $w\ge1$ the quotient is increasing and at least $63/36$. When the value is zero there is nothing to show.

For $l>j$ and $r_l-r_j\ge2\delta$, let the center $u$ increase from $r_j+\delta$ to $r_l-\delta$. Place mass $\int_{r_{i-1}}^{r_i}\phi_\delta(x-u)\,dx$ on site $i$ for $1\le i\le k$, with zero at site zero. Across edge $i$ the required current is $\dot u\,\phi_\delta(r_i-u)$. Since $h_{i-1}\ge h_i$, the mass on the left is at least that on the subinterval of length $h_i$. Hence (18), (7) allow
$$
 \dot u=1-C'/(\delta^2u^2)
$$
for $u$ sufficiently large compared with $1/\delta$. The loss in time is $O(1/(\delta^2 H))$ when $r_j\ge H$. Preparing the initial packet and collapsing the final one use successive adjacent transfers, at cost $O(\delta+H^{-1})$ by summing the spacings. Shorter trips use just those transfers. Choose $\delta=H^{-1/3}$, and reverse paths when needed. To cover the first assertion take a fixed large $H$ and traverse the remaining initial segment by adjacent transfers. $\square$

## 5. A small auxiliary distribution

We need a distribution with an exact low tail, compact support on its high side, and an admissible motion over a long interval. For $0<u\le A+1$, let
$$
 y=\sin^2(u/\sqrt n),\qquad
 w_j=\binom n j y^j(1-y)^{n-j},\qquad
 C_j=\sum_{i\le j}w_i .
$$
Here the binomial distribution runs over all $n+1$ sites. Direct differentiation gives
$$
 -C'_j(u)=2\sqrt{(j+1)(n-j)/n}\sqrt{w_jw_{j+1}}
              \le \sqrt{w_jw_{j+1}}/h_j\quad (j<k).             \tag{20}
$$
For $0<b<1/12$ define
$$
 G(x)=b\{1-(1-x/(6b))_+^6\}.
$$
Take cumulative masses $Q_j=G(C_j)$ up to $k-1$, and $Q_k=b$. Write $q_j=Q_j-Q_{j-1}$, with $Q_{-1}=0$.

**Lemma 2.** For $n$ sufficiently large, on intervals $u\ge U$ with $U\sqrt b$ sufficiently large, this distribution can be advanced from $u_0\ge U$ to $u_1\le A+1$ in time
$$
 u_1-u_0+O(1/(bU)).
$$

**Proof.** Only edges with $C_j<6b$ need checking. Set $a_-=w_j,\ a_+=w_{j+1},\ D=6b-C_j,\ r=a_-/D,\ t=a_+/D$. In (20) the square of the available factor after applying $G$, divided by $G'(C_j)^2$, is at least
$$
 \frac{q_j q_{j+1}}{a_- a_+ G'(C_j)^2}
 \ \ge\ F(r,t):=\frac{(1+r)^6-1}{6r}\,
                  \frac{1-(1-t)_+^6}{6t}.                    \tag{21}
$$
The possible increase of mass at $k$ only helps. We prove $F(r,t)\ge1-C/(bu^2)$.

For $u\le A+1$ the binomial mean $\mu=ny$ and variance $ny(1-y)$ are comparable to $u^2$ for large $n$. Uniformly,
$$
 \max_j w_j\le C/u,\qquad \max_j |w_{j+1}-w_j|\le C/u^2 .
$$
Indeed Fourier inversion uses a characteristic function of modulus at most $\exp(-c u^2 v^2)$ on $[-\pi,\pi]$, and differencing adds a factor at most $|v|$.

At equal arguments use (19). The second factor in (21), denoted by $V(t)$, is decreasing. If $t\le r$ we are done. If $t>r$ and $C_j\le 3b$, then $t-r\le C/(bu^2)$. The logarithmic derivative of $V$ is bounded on $[0,\infty)$, since it is continuous at zero after removal of the singularity and $V(t)=1/(6t)$ for $t\ge1$. This proves the desired estimate in that case.

Finally suppose $3b<C_j<6b$ and $t>r$. Chebyshev's inequality implies $j\ge\mu-Cu/\sqrt b$, hence $j\ge c u^2$. The binomial ratio gives
$$
 0<\frac{t}{r}-1
     =\frac{\mu-j-(1-y)}{(j+1)(1-y)}
     \le C/(u\sqrt b)=:\xi.
$$
The quantity $|(1+t)V'(t)/V(t)|$ is bounded. Hence $V(t)/V(r)\ge 1-C\xi\min(r,1)$. Multiplication with (19) and completion of the square give $F(r,t)\ge1-C'\xi^2$.

Thus $\dot u=1-C''/(bu^2)$ is allowed for a sufficiently large absolute constant and $U\sqrt b$ large. Integration proves the claim. $\square$

## 6. Turning any passing certificate into exact finite systems

Fix a large $S$, with any passing $\lambda$. In the argument $S$ is chosen first and then $n$ is arbitrarily large depending on $S$. All estimates as $S\to\infty$ below are uniform for $0\le\lambda\le2$. Put
$$
 \eta=(\log S)^{-1/6},\quad R=\eta^{-2},\quad
 K=\lceil(S-R)^2\rceil,\quad
 b=\Phi(-2(R+\lambda-5\eta/4)),                                 \tag{22}
$$
where $\Phi$ is the standard normal distribution function. Then $b\to0$ and $b^{-1}=S^{o(1)}$. We will repeatedly use that
$$
 \Phi(-v)\asymp (1+v)^{-1}e^{-v^2/2}\quad(v\ge0)
$$
and $R\eta\to\infty$. In particular fixed powers of $S^{-1}$ are negligible compared to $b$.

### Preparing the two distributions

First convert the grid certificate into an exact path. Linearly interpolate its probability vectors and add the time-independent masses
$$
 e_j=2^{-S^3} S^{-6j},\qquad 0\le j\le M.
$$
Normalize by $1+\sum e_j$. The interpolated coordinates on a time step differ from the left endpoint by at most $2v$ for large $S$, directly from (1) applied to adjacent cumulative sums. Each $e_j\ge3v$ for large $S$, including $j=M$. Thus the interpolated, augmented path satisfies (6) with $h_j^\infty$ exactly. Its initial distribution can be made from level zero by passing the mass intended for subsequent sites to the next site, successively. At each step the needed proportion is $O(S^{-6})$, so the total time is $O(S^{-3}\sum_{j<M}h_j^\infty)=O(S^{-2})$. Embedding this finite chain into the first $M+1$ levels of the $n$-chain costs a time factor at most $1+O_S(1/n)$ by the formulas for $h_j$. Denote its normalized final distribution by $p$ and its cumulative masses by $P_j$. Compared to the certificate each $P_j$ changed by at most $O(2^{-S^3})$.

Use total mass $1-b$ for this preparation. In parallel prepare the mass $b$ of Lemma 2 at parameter
$$
 u_0=S+\lambda-\eta .
$$
We give the details that ensure enough space and time for this preparation. For fixed $S$, as $n\to\infty$ the binomial law at $u_0$ tends to the Poisson law of mean $u_0^2$. In this law, at indices $j=(S-R+w)^2+O(1)$ with $w=0,1$, the cumulative masses are
$$
 \Phi\!\left(-2(R+\lambda-\eta-w)+O((1+R)^2/S)\right)+O(1/S).
$$
This is the ordinary Berry–Esseen estimate for a Poisson variable, also obtained by splitting it into $\lfloor u_0^2\rfloor$ independent Poisson variables of bounded means between one and two. The normal tail estimate following (22) gives for large $S$ and then large $n$
$$
 C_K(u_0)<b,\qquad C_{\lfloor(S-R+1)^2\rfloor}(u_0)>6b .          \tag{23}
$$
For instance the first normal tail divided by $b$ tends to zero because its logarithm is $-\eta R+O(1)$, while the second ratio tends to infinity. Hence the auxiliary distribution is supported within $r_j\le S-R+O(1)$ by (7). It can be prepared by splitting the original mass $b$ according to the required distribution and applying Lemma 1 to each part, waiting at its destination. This takes at most $S$ for large $S$. Altogether the elapsed time is at most $S+\eta$.

### Moving the lower tail of the first distribution

With the auxiliary distribution held fixed, move all the mass of $(1-b)p$ below $K$ to $K$ by linear interpolation in time $\eta$. The required current on edge $j<K$ is $(1-b)P_j/\eta$. We show that the auxiliary mass alone supplies this much capacity in (6). The auxiliary mass remains present at the end of this step.

Let $\pi_j=e^{-u_0^2}u_0^{2j}/j!$. From (3), for $0\le j<K$ and $a=S-j/S$,
$$
 P_j\le C(1+a)e^{-a(S+2\lambda)}(S^2/j)^j .                    \tag{24}
$$
Indeed $D_S(z)\le e^{-z+O(S^{-2})}$ for $0\le z=O(S^2)$ and the additive $O(2^{-S^3})$ is negligible even at $j=0$. Stirling's bound $j!\le C\sqrt{j+1}(j/e)^j$ gives
$$
 \frac{P_j}{2u_0\pi_j}
 \le C(1+a)\frac{\sqrt{j+1}}{u_0}
       \exp\!\left(u_0^2-S^2-2\lambda a+
                         j\log(S^2/u_0^2)\right)
 \le C'(1+a)e^{-2\eta a}.                                    \tag{25}
$$
In the exponent use $u_0=S+\lambda-\eta$ and $j/S=S-a$ so the error from the logarithm is $O(1)$. All formulas include $j=0$. As $a\ge R$ on this range for large $S$, the last bound is $o(\eta)$.

By (23), $G'$ is bounded below by $(5/6)^5$ on $[0,C_K(u_0)]$. Thus $q_i\ge(5/6)^5w_i$ for $0\le i\le K$. For fixed $S$ on this finite range
$$
 \sqrt{w_j w_{j+1}}/h_j\longrightarrow 2u_0\pi_j .
$$
The extra factor $1/\eta$ in the required current is therefore allowed by (25). At all other edges the prescribed interpolation requires zero current. This is an exact admissible path for the combined mass. After this step it can be separated into the original auxiliary mass and the remaining mass $1-b$, now supported on $K,\ldots,M$.

### Assigning the exact target

Advance the auxiliary distribution to $u_1=A+\eta$ using Lemma 2. The time is at most
$$
 D+\eta,\qquad D=A-S-\lambda+2\eta,                              \tag{26}
$$
since $1/(b u_0)=o(\eta)$. Write $q^{\rm end}$ for its final masses. They obey the pointwise inequalities
$$
 q_j^{\rm end}\le p_j^* .                                       \tag{27}
$$
Indeed at $u_1$ the binomial cumulative mass at $k-\lceil R\sqrt n/2\rceil$ tends as $n\to\infty$ to $\Phi(-R-2\eta)>6b$ for large $S$, by the central limit theorem and (22). All nonzero auxiliary masses are thus at $J=k-j\ge R\sqrt n/2$, and each is bounded by $w_j$ because $G'\le1$. On these levels $y\ge1/2$ and
$$
 \frac{w_j}{p_j^*}
 =\binom n k\, y^j(1-y)^{n-j}\frac{n-j+1}{n-2j+1}
 \le \frac{C\sqrt n}{J+1}<1.
$$
Here $y^j(1-y)^{n-j}\le2^{-n}$ on $y\ge1/2$ for $j\le k$.

It remains to match the mass on $K,\dots,M$ to the nonnegative distribution $p^*-q^{\rm end}$. We claim that matching in increasing order uses only pairs of levels $j,l$ with
$$
 r_l-r_j\le D .                                                \tag{28}
$$
It suffices that the target remaining through distance $r_j+D$ be at least the remaining source mass through $j$ for every $K\le j\le M$. Put $x=\sqrt j-S$. By (7), $r_j=\sqrt j+O(1/S)+o_{n\to\infty}(1)$ on these levels. If $x\ge\lambda-1.9\eta$ the distance already reaches $r_k$ for large $S,n$. Otherwise $-R\le x<\lambda-1.9\eta$ and $j<M$. The source cumulative mass equals $(1-b)P_j$ and is at most
$$
 F_\lambda(x+d)+2d
$$
by (2) and the augmentation estimate. The remaining target cumulative mass is at least
$$
 F_\lambda(x+1.8\eta)-b-o_{n\to\infty}(1)
$$
by (7), (9) and (26). Here the convergence is needed at only finitely many positions for each $S$. In this range
$$
 F_\lambda(x+1.8\eta)-F_\lambda(x+d)
 \ge (1-e^{-c_1\eta^2})e^{-2(R+\lambda-1.8\eta)^2}
$$
for an absolute $c_1>0$, by subtracting the two exponents. This lower bound divided by $b+d$ tends to infinity by (22), since $R\eta$ tends to infinity. This proves (28).

For a forward pair in (28), the starting distance is at least $S-R-O(1)$, so Lemma 1 moves it in time at most $D+\eta$. For a backward pair the distance is $O(S)$, and even the first bound in Lemma 1 suffices for large $n$. Split according to the matching, move all parts in parallel with the auxiliary distribution, and wait as necessary. At the end the distribution is exactly $p^*$ by (27). Every use of parallel motion here only adds nonnegative paths satisfying (6).

The total elapsed time is at most
$$
 S+\eta+\eta+D+\eta=A-\lambda+5\eta.
$$
Thus for every sufficiently large $S$,
$$
 \liminf_n B_n\ \ge\ L_S-5(\log S)^{-1/6}.
$$
Together with (17), this proves convergence of $B_n$ and $L_S$ to the same value and gives (4)–(5). $\square$

## 7. An equivalent variational value without a time grid

Here is a formulation in terms of a single limiting dynamics. Take all probability paths on the half-chain, starting at zero, locally absolutely continuous in each coordinate, satisfying (6) with $h_j^\infty$ and having the exponential bounds (14). Along each path let $X$ be the limiting random variable in distribution of $\sqrt j-s$. Then
$$
 \boxed{\displaystyle
 c=4\max_{\rm paths}\ \inf_{x\,\mid\,\Pr(X\le x)>0}
       \left(x+\sqrt{-\tfrac12\log\Pr(X\le x)}\right).}           \tag{29}
$$
In words, maximize the translation of $-Y$ whose distribution is stochastically dominated by the outgoing law of the chain.

To justify the existence of the law, truncate $r_j^\infty$ at any fixed height in the mean-distance estimate and then let the height increase. This gives $\mathbb E\sqrt j-s\le z+O(1)$. Together with (14), it bounds the expectations of the positive and negative parts of $\sqrt j-s$. The distributions are tight. For every smooth increasing step $\psi$ with derivative of compact support, the derivative of $\mathbb E\psi(r_j^\infty-s)$ is bounded above by $C_\psi/s^2$ at large $s$, by (10)–(11) on the half-chain. Only finitely many slopes contribute on bounded time intervals. Thus each such expectation has a limit, since its increase is bounded by an integrable function. These tests distinguish probability laws, and $r_j^\infty-\sqrt j$ tends to zero in probability by tightness and (7). Hence the limiting law exists.

Write $\ell$ for the inner infimum in (29), possibly $-\infty$. If $\ell\ge0$, then $\Pr(X\le x)\le F_\ell(x)$ for every $x$. By (14) the negative parts are uniformly integrable, and Fatou's inequality for the positive parts gives $\mathbb E X\le z$, using $\mathbb E|r_j^\infty-\sqrt j|\to0$. Consequently $\ell\le \mathbb E X+\mathbb E Y<2$. Integrate the smooth step estimate of §3 on this same half-chain from $S$ to infinity. The limiting expectation is at least $1-F_\ell(x+w)$, so the proof of (12) applies verbatim with $\ell$ in place of $B$. The exponential test (15)–(16) applies by (14) and the limiting law. Collapse and sample as in §3 to get $\ell\le L_S$ for all large $S$. Thus every path has $\ell\le c/4$.

Conversely, the path constructed in §3 satisfies (14). By (13), its limiting law has cumulative distribution at most $F_B$, first at continuity points and then everywhere by right continuity. It attains $\ell=B=c/4$, proving (29).
