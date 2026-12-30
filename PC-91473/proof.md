# The logarithmic power for opposite van Hove impurities

## Result and strategy

Use the geometry of [PC-91473](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91473). Thus $M=4n^2$, $r=2n$, and the free operator $H$ hops with amplitude $-1$ through all four diagonals on the even sublattice of an antiperiodic $M$ by $M$ square. Let $H'=H+|0\rangle\langle0|-|d\rangle\langle d|$ for $d=(2r,0)$. The projections $P_0,Q_0$ are onto negative energies of $H,H'$ respectively. We prove

$$
F_M=\det(P_0 Q_0 P_0|_{\operatorname{ran}P_0})
  \sim C M^{-3/4}(\log M)^{15/4},\qquad 0<C<\infty .
$$

We use the two channel estimates in [Zhang and Cui, §§1.1–1.2](https://github.com/DelicateNorman/opposite-van-hove-impurities/blob/d961773df8d79098b4f2d492bea69b23674c3f38/proof.md), referred to as ZC. They prove the leading term for this pair. Their scalar spectral shift calculation applies to a single channel. For opposite signs the perturbation exchanges channels. The channel Green functions differ by a diverging ratio near the earlier infrared cutoff.

We factor this ratio with one analytic multiplier on each side of a compressed matrix symbol. An exact commutator contribution must be retained. The middle symbol is unitary. Its eigenvectors rotate in a window translated by $\log\log M$ from the earlier cutoff. We show that the correction from this rotation has a strictly positive finite limit, even though the inverses of the scalar compressions need not have uniformly bounded operator norms. The final scalar energies give the power.

## 1. The exact compression identity

Use the Fourier transform from time to frequency with phase $e^{it\omega}$. On the full frequency line let $P$ project onto the image of positive times and write $T(A)=PAP|_{\operatorname{ran}P}$ for compression of multiplication by $A$. The projection acts componentwise. All determinant identities below use ordinary Fredholm determinants of identity plus trace class. For the trace-class and Hilbert–Schmidt determinant facts see for instance [Bornemann, §§2–3](https://arxiv.org/pdf/0804.2543).

Write $J$ for the two columns $(|0\rangle\pm|d\rangle)/\sqrt2$, in that order, and $X,Z$ for the usual exchange and diagonal Pauli matrices. Put $V=JXJ^*=H'-H$. Both Hamiltonians are invertible and have the same inertia. Indeed the free cosines never vanish, and sublattice antisymmetry gives $J^*H^{-1}J=0$, so the determinant is constant along $H+sV$. Define
$$
A(\omega)=I+J^*(H-i\omega)^{-1}JX.
$$
Its inverse is $I-J^*(H'-i\omega)^{-1}JX$. We claim
$$
 F_M=\det\big(T(A)T(A^{-1})\big). \tag{1}
$$
The time kernel of the free resolvent equals $e^{-tH}(I-P_0)$ at $t>0$ and $-e^{-tH}P_0$ at $t<0$, with the analogous formula for $H'$. Subtract the cross term through negative times from $T(AA^{-1})$. For the inner integral use
$$
 \int_0^\infty e^{-sH}(I-P_0)VQ_0 e^{sH'}\,ds=-(I-P_0)Q_0,
$$
obtained by differentiation of the product without $V$. Thus the operator on the right in (1) is identity plus the finite-rank kernel
$$
 J^* e^{-tH}(I-P_0)Q_0 e^{uH'}JX,\qquad t,u>0 .
$$
Cycle the two factors through the finite-dimensional space $\operatorname{ran}Q_0$, using the adjoint integral. This gives $\det(I-Q_0(I-P_0)Q_0|_{\operatorname{ran}Q_0})=F_M$ by equality of ranks.

## 2. Balancing the symbol

From now on $t=-\log|\omega|$ denotes a log energy. For $\omega>0$, $J^*(H-i\omega)^{-1}J=i\operatorname{diag}(g_+,g_-)$ by reflection and sublattice symmetry. The two positive functions $g_\pm(t)$ are given in §3. At negative frequencies change the sign. Use the even symbols
$$
 k=\sqrt{g_+ g_-},\qquad
 a=\tfrac12\log(1+k^2),\qquad h=\tfrac12\log(g_+/g_-).
$$
For a real symbol $p$ write $p_+=Pp$, $p_-=\overline{p_+}$ and let $\mathcal H$ be the Hilbert transform with kernel $1/(\pi(\omega-\omega'))$, so $p_+-p_-=i\mathcal H p$. Define
$$
 E(p)=\|(I-P)pP\|_{\rm HS}^2
 =\frac{1}{8\pi^2}\iint_{\mathbb R^2}
 \frac{|p(\omega)-p(\omega')|^2}{(\omega-\omega')^2}\,d\omega\,d\omega'.
$$
The formula follows by taking the two corners of $[P,p]$. For fixed $M$, $a,h$ are smooth real functions of $\omega$, decaying with their derivatives at infinity, with bounded Hardy parts. This follows from the rational formula for $g_\pm$ and their positive linear behavior as $|\omega|\to0$. The scalar phases used below are also Lipschitz with square-integrable first derivative and square-integrable values, for each fixed size. These properties suffice for bounded Hardy parts, by the one-dimensional Sobolev inequality. Multiplication by a positive Hardy part or its exponential preserves the Hardy space, as one sees by convolution in time. The adjoint statement holds for a negative part. Hence exterior factors in such order pull out of a compression exactly.

Let $\theta=\mathcal H h$ (odd), and put
$$
 U=\frac{\cos\theta\,I+i\sin\theta\,Z+i\operatorname{sgn}(\omega) k X}
 {\sqrt{1+k^2}} .
$$
This is unitary with determinant one, and
$$
 A=e^{a_- I+h_- Z} U e^{a_+ I-h_+ Z},
 \qquad A^{-1}=e^{-2a}ZAZ.
$$
We will show $|\theta|$ stays strictly below $\pi/2$. Hence for each fixed size $T(U)$ is invertible by strict accretivity of both it and its adjoint. The key identity is
$$
 \log F_M=2E(a)+2E(h)+\log\det(T(U)^* T(U)). \tag{2}
$$

Here are details of the determinant bookkeeping. For bounded $B,C$ with trace-class commutator,
$$
 \det(e^B e^C e^{-B}e^{-C})=\exp(\operatorname{tr}[B,C]).
$$
Indeed scale $B$ by $s$ and differentiate the determinant along the path. Its logarithmic derivative is the trace of $B-e^C B e^{-C}$ by conjugation. Integrate the derivative of $e^{uC} B e^{-uC}$ to get the claim. The same integral justifies the trace-class differences. For $D=T(p_+)$, the compression identity gives $[D^*,D]=Pp_+(I-P)p_-P$ on the Hardy space, with trace $E(p)$. Consequently $J_p=e^D e^{-D^*}$ obeys
$$
 \log\det(J_p^*J_p)=E(p).
$$
For diagonal real $p$ use the sum of the component energies.

Extract the exterior factors from (1) and conjugate by the leftmost one. The product becomes
$$
 T(U) Z\, J_{aI-hZ}\, T(U) Z\, J_{-aI-hZ}.
$$
For invertible factors $B_j$ with $B_j^*B_j-I$ trace class, the determinant of the modulus squared of a product is the product of those determinants. For two factors this follows by inserting $C C^{-1}$ in $C^*B^*BC=(C^*C)C^{-1}(B^*B)C$. Here $T(U)^*T(U)-I$ is trace class by the corner formula, since $U$ is unitary and has Hilbert–Schmidt off-diagonal corners. Taking half the real log gives (2), since the determinant in (1) is now nonzero and positive. This method avoids assigning determinants to the individual Hardy factors.

For later use, for real $p$,
$$
 \log\det(T(e^{ip})^* T(e^{ip}))=-E(p). \tag{3}
$$
Indeed $T(e^{ip})=e^{iD^*}e^{iD}$ and the commutator identity applies. Also $E(\mathcal H p)=E(p)$ by the unit modulus Fourier multiplier of the Hilbert transform and the translation-difference formula above.

## 3. Uniform channel estimates

Set
$$
 \ell=\log M,\quad L=3\ell/2,\quad D=2\ell,\quad R=L+\log\ell,\quad \gamma=1/(2\pi).
$$
Here $D$ is an endpoint and no longer denotes the compression in §2. All derivatives below are with respect to $t$. Uniform bounds and lower bounds for limiting profiles are asserted for sufficiently large $M$. At any single fixed size, strict positivity of the cosine in §2 follows already from (7) and the strict bound on $|h'|$ given by the finite averages in §4. Bounds for a fixed number of derivatives may have constants depending on that number. We only need finitely many.

At $\omega=e^{-t}$ the grid formula is
$$
 g_\pm(t)=\frac1{M^2}\sum_{p,q}
 (1\pm\cos(2rp))\frac{\omega}{\omega^2+16\cos^2p\cos^2q},
 \qquad p,q\in\{(2j+1)\pi/M:0\le j<M\}.
$$
Let $A_0(t),B_0(t)$ be the lengths of $[t-\ell,t]$ intersected with $[0,\ell/2]$ and $[\ell/2,\ell]$ respectively. ZC (1)–(5) give
$$
 g_+=\gamma(A_0+2B_0)+O(1),\qquad g_-=\gamma A_0+O(1),\qquad
 |g_\pm^{(j)}|\le C_j\quad(j\ge1). \tag{4}
$$
For clarity the higher-derivative version follows directly from their one-dimensional sum. At $x=(2j+1)\pi/M\in(0,\pi/2)$ the summand apart from $4(1\pm\cos(2rx))/M$ is
$$
 \frac{\tanh[(M/2)\operatorname{arsinh}(\omega/(4\sin x))]}
 {\sqrt{\omega^2+16\sin^2 x}} .
$$
For $\omega\le x\le M\omega$ every positive-order log derivative is bounded by $C_j x^{-1}((\omega/x)^2+e^{-cM\omega/x})$. This follows by the chain rule, absorbing powers of the large argument in the exponential. Outside this region the differentiated bounds are $C_j/\omega$ below $\omega$ and $C_jM\omega/x^2$ above $M\omega$. Geometric summation gives (4). The fixed-$t$ limits of both channels coincide and are strictly positive, and their translates at $D$ for plus and $L$ for minus have positive limits, by ZC §1.2. Convergence on compact intervals holds with every fixed number of derivatives by (4) and compactness. The fixed limit is strictly increasing in $t$, by the integral in ZC §1.2.

Use $D_+=D$, $D_-=L$. Then
$$
 g_i(t)\asymp
 \begin{cases}
 e^t & t\le0,\\
 1+\min(t,D_i-t)&0\le t\le D_i,\\
 e^{D_i-t}&t\ge D_i .
 \end{cases} \tag{5}
$$
We include the required tail precision. For $t\ge D_i$ write $g_i(t)=c_{i,M}e^{D_i-t}(1+\epsilon_i(t))$. The constants are bounded above and below and have strictly positive limits. For $j\ge0$,
$$
 |\epsilon_+^{(j)}|\le C_j e^{-2(t-D)},\qquad
 |\epsilon_-^{(j)}|\le C_j\min(e^{L-t},e^{L+D-2t}). \tag{6}
$$
Indeed $c_{i,M}$ is $e^{-D_i}$ times the sum for $g_i/\omega$ at $\omega=0$. The error in each term relative to its zero-frequency value and all positive-order derivatives are bounded by a constant times $\min(1,(\omega/E)^2)$ for free absolute energy $E$. The plus bound follows from $E\gtrsim M^{-2}$. For minus, group the cosines by their odd distances $j,l$ from their zeros in units of $\pi/M$. Then $E\asymp jl/M^2$ and the weight before averaging is at most $C j^2/M$. Put $z=M^2\omega$. The absolute difference $|e^{-L}g_-/\omega-c_{-,M}|$ is thus bounded by
$$
 C M^{-1/2}\sum_{l\ge1} l^{-2}\sum_{j\ge1}\min(1,(z/(jl))^2)
 \le C' M^{-1/2}\min(z,z^2).
$$
The same estimate holds for derivatives of the error. The coefficients themselves are bounded below by the values of $g_i(D_i)$ and bounded above by those values plus a bounded error (for plus use the free minimum energy directly). Dividing by $c_{i,M}$ proves (6). Evaluate first at $D_i+s$ for fixed large $s$ and then let $s$ increase to see that both coefficients converge. This proves (5) together with the fixed-end limits and (4).

At the opposite end $g_i=e^t(1+O(e^{2t}))$ with the same control of derivatives inside the parentheses for $t\le0$. For large $M$ the first two even moments of the local spectral measures agree between channels, since the sites cannot be joined in two hops. Hence $h=O(e^{4t})$ there, also after any fixed number of derivatives. These assertions follow by expansion at large $\omega$ with the bounded free spectrum, extending the estimates across fixed compact intervals by (5).

## 4. The two angles

Use $\theta(t)$ for the positive-frequency value. In log coordinates
$$
 \theta=K*h',\qquad K(s)=\pi^{-1}\log\coth(|s|/2),\qquad
 \int K=\pi/2 . \tag{7}
$$
Indeed evenness in frequency reduces the Hilbert transform to convolution with the principal value kernel $1/(\pi\sinh(u-t))$ integrated in $u$. Integrate by parts. The mass follows by expanding the logarithm in odd powers of $e^{-|s|}$. In particular $K$ is positive and decays exponentially away from zero.

We record precise bounds used below. Primes and higher derivatives in these estimates refer to $t$, and $d_0(t)=\min(t,L-t)$ for $0\le t\le L$.
* $|\theta|\le\pi/2-c$ uniformly for some $c>0$.
* At $0\le t\le L$, $|\theta^{(j)}|\le C_j/(1+d_0(t))$ for $j\ge0$. At $L\le t\le D$,
$$
 |\theta-\pi/4|+\sum_{j=1}^m|\theta^{(j)}|
 \le C_m\left(e^{-(t-L)/2}+(1+D-t)^{-1}\right). \tag{8}
$$
* For $t\le0$, $\theta=c_M^0 e^t+O(e^{3t})$. For $t\ge D$,
$$
 \theta=c_M^1 e^{-(t-D)}+O(e^{-2(t-D)}),
$$
with both error estimates valid through any fixed derivative order. The coefficients are uniformly bounded, and $c_M^1$ is bounded below by a positive constant. In fact
$$
 \theta(t)\ge c'\min(1,e^{D-t}),\qquad t\ge L+C_0. \tag{9}
$$

To justify these statements, let $q_i=(1+(\log g_i)')/2$. Each is an average of $\omega^2/(E^2+\omega^2)$ with the positive weights of its channel resolvent. Then $h'=q_+-q_-$. In $[0,L]$ every positive log derivative of each $g_i$ (that is, a derivative of $\log g_i$) is bounded by $C_j/(1+d_0(t))$ by (4)–(5). On $[L,D]$ the corresponding bounds on $h'-1/2$ and its derivatives are $C_j((1+D-t)^{-1}+e^{L-t})$ by (6). On the outer tails $h'$ and derivatives are bounded by $C_j e^{4t}$ on the left and $C_j e^{-2(t-D)}$ on the right. Convolution gives the middle estimates. For the two expansions use $K(s)=(2/\pi)e^{-|s|}+O(e^{-3|s|})$ for $|s|\ge1$. For example on the right the coefficient is $(2/\pi)\int e^{u-D}h'(u)\,du$. The integral of the error from $u<D$ is $O(e^{-3(t-D)})$ for $t>D+1$, while that from $u>D$ is $O(e^{-2(t-D)})$, including the integrable singularity. The argument with derivatives on $h'$ gives the differentiated expansions by integration by parts.

For uniform strictness, $|h'|$ is uniformly below one. To verify it, consider any sequence of points. On compact intervals at zero and on the far left, $h'$ tends to zero. In the interior diverging from $0,L,D$, the middle estimates for $h'$ give zero or $1/2$ in the limit, and on the far right the tail bound gives zero. At bounded distance from $L$, $q_+\to1/2$. At bounded distance from $D$, $q_-\to0$ and $q_+\le \omega^2/(E_{\min}^2+\omega^2)$ stays below one since $E_{\min}\gtrsim e^{-D}$. This proves the strict bound by (7).

For (9), $q_+$ is bounded below on $[L,D]$. Away from $D$ this follows from (4)–(5) and near $D$ one can use a single minimum-energy pair of momenta, with plus weight bounded below and contribution to $g_+$ of order one. For $t\ge D$ the same pair carries a uniformly positive fraction by (5), giving $q_+\gtrsim e^{-2(t-D)}$. The minus error bound (6) now shows $h'\ge c_1>0$ on $[L+C_1,D]$ and $h'\ge0$ afterwards, for sufficiently large fixed $C_1$. Convolve with $K$, using a unit interval near $t$ or near $D$ for a lower bound. Any negative contribution from $u<L+C_1$ is $O(e^{-(t-L-C_1)})$ for $t>L+C_1+1$. Increasing $C_0$ gives (9).

Pointwise profiles with derivatives exist at each of $0,L,R,D$ after translation. For $\theta$ this follows by (7) and dominated convergence. At $R+s$ for fixed $s$ we have in particular
$$
 k\longrightarrow k_* e^{-s/2},\qquad \theta\longrightarrow\pi/4,\qquad
 k_*=\sqrt{\gamma\lim c_{-,M}}>0 , \tag{10}
$$
since $g_+/\ell\to\gamma$ there and (6) controls $g_-$. At $L+s$ the value of $k$ tends to infinity, while at $D+s$ it tends to zero. These statements about $k$ with derivatives are understood after dividing by $\sqrt\ell$ near $L$ and multiplying by $e^{(D-L)/2}$ near $D$.

## 5. Rotation of the channel basis

On the positive side set
$$
 \phi(t)=\arccos\frac{\cos\theta(t)}{\sqrt{1+k(t)^2}},\qquad
 \kappa(t)=\arctan\frac{\sin\theta(t)}{k(t)} .
$$
Extend $\phi$ oddly and $\kappa$ evenly in frequency. There is a real orthogonal matrix $O(t)$ with
$$
 U=O\,d\,O^*,\qquad d=\exp(i\phi Z).
$$
For example take the plane rotation of angle $\pi/4-\kappa/2$. We need the following localization facts.
1. $\phi$ and its first log derivative are uniformly bounded. At $R+s$ both have limits on compact intervals, and the limiting cosine is strictly positive for every finite $s$.
2. After translating $t=R+s$, $O$ converges with derivatives on compact intervals. For $1\le j\le 3$ the sums of the suprema of $\|O^{(j)}\|$ on the intervals $m\le s\le m+1$ are uniformly bounded and tight, meaning that the contribution of $|m|>A$ tends to zero as $A\to\infty$ in the upper limit in $M$.

For the first assertion use (10) and the bound
$$
 |\phi'|\le |k'|/(1+k^2)+|\theta'|/\sqrt{1+k^2}.
$$
Indeed $\phi$ is the spherical distance of $(\cos\theta,\sin\theta,k)/\sqrt{1+k^2}$ from the first axis. For the second assertion it suffices to check derivatives of $\kappa$. Log derivatives of $k$ of positive order are uniformly bounded by the spectral sums. At $t\le0$ the expansions of §4 show $\sin\theta/k=c_M^0+O(e^{2t})$, with differentiated errors of the same order. At each fixed $t$ the derivatives of $\kappa$ tend to zero as the two channel limits agree there and $\theta\to0$. Thus the sum from this region tends to zero by domination. On $[0,L]$ the derivatives are $O((1+d_0(t))^{-2})$ by §4 and (5), and vanish in both end profiles, at $L$ because $k$ diverges. On $[L,R]$ the bound is $C e^{-(R-t)/2}$ since $k\asymp e^{(R-t)/2}$. On $[R,D]$ use $\pi/2-\kappa=\arctan(k/\sin\theta)$ and (9), obtaining $C e^{-(t-R)/2}$. For $t>D$ apply the right expansions in §§3–4. The ratio $k/\sin\theta$ is a constant of size $O(e^{-(D-R)/2})$ plus an error $O(e^{-(D-R)/2}e^{-(t-D)})$ with the same differentiated bounds. This proves both assertions, using (10) for local convergence.

### A localized projection difference

Identify the full frequency line unitarily with the two signs of $\omega$ on the log axis by multiplying by $e^{-t/2}$ and translating to $s=t-R$. Under this transformation $P$ is independent of $R$. Apart from $I/2$, its kernel on equal signs is, up to sign and a constant, $\operatorname{pv}(2\sinh((s-u)/2))^{-1}$ and on different signs $(2\cosh((s-u)/2))^{-1}$. This follows by substitution in $P=(I+i\mathcal H)/2$. In particular $P$ acts boundedly in the supremum of the $L^2$ norms on unit intervals. Use its ordinary norm on the three nearest intervals and the exponential bound elsewhere.

Let $P'=O^* P O$. The kernel of $P'-P$ is the indicated kernel multiplied by $O(s)^*(O(u)-O(s))$. It is smooth across the diagonal. On the product of unit intervals $I_i,I_j$ with integer endpoints let $m_{ij}$ bound the supremum of this kernel and its first two $u$ derivatives, taking the sum of the actual suprema over matrix entries. These $m_{ij}$ are summable and tight uniformly in the limiting sense of assertion 2. For $|i-j|\le2$ apply the integral difference quotient to $O$, using three derivatives. Otherwise use
$$
 m_{ij}\le C e^{-|i-j|/2}
  \sum_{\nu=\min(i,j)}^{\max(i,j)}
  \sum_{l=1}^3\sup_{I_\nu}\|O^{(l)}\|.
$$
Summing first at fixed separation proves the claim, including tightness.

Expand each kernel block in the cosine basis on its input interval. Its column of index $p\ge0$ has $L^2$ norm at most $C m_{ij}/(1+p^2)$ by two integrations by parts, retaining the derivative boundary terms. This gives
$$
 P'-P=X_0 Y_0 ,
$$
through an auxiliary sequence space. For each column take $w=m_{ij}/(1+p^2)$, put the output column divided by $\sqrt w$ in $X_0$, and the input basis vector times $\sqrt w$ in $Y_0^*$, with the finite component indices included. Use zero vectors when $w=0$. Thus both arrays have square summable column norms, each column supported in a unit interval. They converge in Hilbert–Schmidt norm on the translated space by local convergence and tightness (use the column bound also when $w\to0$). In particular $P'-P$ is trace class.

## 6. The rotation has a finite, nonzero determinant correction

Write $B_Q=I+(d-I)Q$ for $Q=P,P'$, in either frequency representation. It factors as
$$
 B_Q=(QdQ+I-Q)(I+N_Q),\qquad N_Q=(I-Q)dQ .
$$
Both factors are invertible at each finite size by strict accretivity and $N_Q^2=0$. Also $N_{P'}-N_P$ is trace class of trace zero. Indeed for $\Delta=P'-P$ the trace is $\operatorname{tr}(d(\Delta(I-P')-P\Delta))=0$. The relative determinant of the second factors is one. With a parameter $s$ multiplying both nilpotents, the logarithmic derivative of the determinant of $(I+sN_{P'})(I-sN_P)$ is the trace of $N_{P'}-N_P$, by conjugation with $I+sN_{P'}$.

Taking the relative determinant and conjugating the $P'$ compression by $O$, we obtain
$$
 \frac{\det(T(U)^*T(U))}{\det(T(d)^*T(d))}
   =|\det(B_P^{-1}B_{P'})|^2
   =|\det(I+\mathcal K_M)|^2,\qquad
 \mathcal K_M=Y_0 B_P^{-1}(d-I) X_0 . \tag{11}
$$
Here compression factors on the full space act by identity on the complementary subspace. Their squared moduli differ from identity by trace class, and their relative determinant is legitimate because $P'-P$ is trace class. The last equality uses cycling. We next prove that these determinants converge and their limiting modulus is positive.

### An inverse with bounded local action

Write $b_0=\exp(i(P\phi) Z)$ on the frequency line. For fixed size the scalar analytic factorization of $d$ and the inverse of each triangular factor give
$$
 B_P^{-1}=I-(d-I) b_0^{-1} P b_0 d^{-1}. \tag{12}
$$
Indeed $T(d)^{-1}P=b_0^{-1} P b_0 d^{-1}$, and one solves for $Pf$ first in $B_P f=g$.

On the log axis $b_0^{-1} P b_0$ equals $P$ plus an integral operator with **uniformly bounded kernel**. To see this, the Hilbert transform of the odd phase at positive frequency is
$$
 (\mathcal H\phi)(e^{-t})=-\frac2\pi\int_{-\infty}^t\phi(u)\,du+
 \frac2\pi\operatorname{pv}\!\int_{\mathbb R}
 \left(\frac1{e^{2(u-t)}-1}+\mathbf1_{u<t}\right)\phi(u)\,du . \tag{13}
$$
This follows by pairing the signs. The second kernel in parentheses is odd with exponentially decreasing tails and a simple pole. Its integral against $\phi$ is uniformly bounded and has uniformly bounded derivative: use subtraction at the pole and the first two derivative bounds for $\phi$. For the second derivative bound, on $[0,L]$ use $k\gtrsim1$ and the bounded log derivatives of $k$ with (7). On $[L,D]$ use (9) or the large $k$ on $[L,L+C_0]$. On either remaining tail one can use
$$
 \sin\phi=\frac{\sqrt{k^2+\sin^2\theta}}{\sqrt{1+k^2}}
$$
where $\phi$ is small. At the far left factor $e^t$ out of the numerator and at the far right factor $e^{D-t}$ out, using §§3–4 and (9) to keep the residual square root away from zero. This gives bounded derivatives there too.

Since $0\le\phi(t)\le\pi/2$ on the positive side, the modulus of each diagonal entry of $b_0(u)/b_0(t)$ is bounded by $C e^{|u-t|/2}$, for either choice of frequency signs. The log derivative on each sign is bounded. Hence the difference from identity in that ratio cancels the same-sign pole at $u=t$, and the growth is canceled by the decay of the kernel of $P$. This proves the bounded-kernel assertion. On translated compact sets the kernels of the difference converge almost everywhere. Indeed in ratios only increments of the primitive in (13) enter, and the residual integral has a local limit by dominated convergence with subtraction. Thus (12) maps the sum of the $L^2$ norms on unit intervals to their supremum with a uniform bound. Its blocks between fixed translated unit intervals converge strongly, by (10), (13) and local bounded-kernel convergence.

### Passage to the limit

The entries of $\mathcal K_M$ converge and are bounded by a constant times the norm of the corresponding column of $Y_0^*$ times that of the corresponding column of $X_0$. This uses exactly the unit supports in §5. The tight square sums show convergence in Hilbert–Schmidt norm and convergence of the traces by summing the diagonal. Thus $\det(I+\mathcal K_M)$ converges to $\det_2(I+\mathcal K_\infty)$ times the exponential of the limiting trace. This is the usual continuous regularization $\det_2(I+K)=\det((I+K)e^{-K})$ for Hilbert–Schmidt $K$, seen also by the norm-convergent power series starting at degree two for the trace-class difference from identity.

If this limit were zero, take a unit vector $c$ with $(I+\mathcal K_\infty)c=0$ by compactness and the Fredholm alternative. Define
$$
 f_M=B_P^{-1}(d-I)X_0 c.
$$
Its local $L^2$ norms are uniformly bounded since the sum of the local norms of $X_0 c$ is bounded by Cauchy–Schwarz on the columns. The residual
$$
 B_{P'} f_M=(d-I)X_0(I+\mathcal K_M)c
$$
tends to zero in the sum of local norms. The local norms of $P'f_M$ remain uniformly bounded by §5. Pairing with it gives
$$
 \int \cos\phi\, |P'f_M|^2=\operatorname{Re}\langle P'f_M,B_{P'} f_M\rangle\longrightarrow0 .
$$
The integral includes both signs in the translated coordinates. On each fixed compact set $\cos\phi$ has a strictly positive lower bound by (10). Hence $P'f_M$ and then $f_M$ converge to zero locally in $L^2$. The tight column square sums of $Y_0^*$ imply $Y_0 f_M\to0$ in sequence norm, contrary to $\mathcal K_M c\to-c$. This proves the assertion.

Combining (2), (3) and (11) gives
$$
 \log F_M=2 E(a)+2 E(\theta)-2 E(\phi)+C_0'+o(1), \tag{14}
$$
for a finite real $C_0'$.

## 7. Evaluation of the divergent energies

Let $f(t)$ denote the positive-frequency profile of an even or odd real symbol. Use
$$
 J_s(z)=(4\sinh^2(z/2))^{-1},\qquad J_c(z)=(4\cosh^2(z/2))^{-1},
 \qquad D_f(z)=\int_{\mathbb R}|f(t+z)-f(t)|^2\,dt .
$$
The difference formula in §2 with frequencies of the same and opposite signs gives
$$
 E_{\rm even}(f)=\frac1{4\pi^2}\int (J_s+J_c)D_f,\qquad
 E_{\rm odd}(f)=\frac{1}{\pi^2}\int f^2+
 \frac1{4\pi^2}\int (J_s-J_c)D_f . \tag{15}
$$
For the latter use $(x+y)^2=2x^2+2y^2-(x-y)^2$ and $\int J_c=1$. Also $\int z^2(J_s+J_c)\,dz=\pi^2$ by expansion in exponentials on each half-line.

We use a simple observation about translated profiles. Say an array of functions splits in $L^2$ at $0,L,R,D$ if, after cutting at the midpoints and translating each piece to its respective center, the four pieces extended by zero converge in $L^2$. For such an array $b$ the squared norm of $\int_0^z b(\cdot+x)\,dx$ converges at each fixed $z$, since different translated limits become orthogonal. It is bounded by $z^2\|b\|_2^2$. We use the same observation for differences of fixed translates.

The derivatives $\theta',\phi',a''$ split this way. Here are bounds and details to specify the precision needed for a limiting constant.

* For $t<0$ and $t>D$ use the integrable exponential bounds in §§3–5 at the two exterior ends. On $[0,L]$ use $C/(1+\min(t,L-t))$ for each derivative listed above. This follows from (4)–(7), the spherical bound in §5, and $a'=k^2(\log k)'/(1+k^2)$. It applies to $a'$ too.
* On $[L,D]$, $\theta'$ satisfies (8), and
$$
 |\phi'|+|a''|\le
 C\big(e^{-|t-R|/2}+ e^{-(t-L)/2}+(1+D-t)^{-1}\big).
$$
Indeed $k\asymp e^{(R-t)/2}$ on $[L,R]$ and $k\le C e^{-(t-R)/2}$ on $[R,D]$. For $\phi'$ use §5. For $a''$ differentiate the formula for $a'$ and use (4)–(6) on the derivatives of $\log k$.
* At each center use the compact convergence in §§3–4. In differentiating $\phi$ near $D$ the limiting angle is positive on every compact set by (9). Near $L$, $k$ diverges and its log derivatives stay bounded. These estimates give the claimed $L^2$ convergence by domination on the four pieces.

Thus the second terms of $E_{\rm odd}(\theta)$ and $E_{\rm odd}(\phi)$ in (15) converge to finite constants by dominated convergence. For the even term subtract $\|a'\|_2^2/4$. For $z>0$ the integrand difference uses
$$
 D_a(z)-z^2\|a'\|_2^2
 =-\tfrac12\int_0^z\!\!\int_0^z
 \|a'(\cdot+x)-a'(\cdot+y)\|_2^2\,dx\,dy .
$$
It has a limit by splitting $a''$, and absolute value at most $C z^4\|a''\|_2^2$. The negative $z$ case follows by symmetry. So the even difference has a finite limit.

On the interval $[L,R]$,
$$
 a'=-1/2+O\left(e^{-(t-L)}+\ell^{-1}+e^{-(R-t)}\right)
$$
by (4)–(6). On $[R,D]$ one has $|a'|\le C e^{-(t-R)}$. The exterior estimates and the bounds on $[0,L]$ above imply
$$
 \|a'\|_2^2=\tfrac14\log\ell+\text{constant}+o(1).
$$
Indeed subtract $1/4$ from the squared integrand on $[L,R]$ and integrate at the two endpoints, using the profile limits. The middle error $O(\ell^{-1})$ integrated over length $\log\ell$ vanishes. We conclude
$$
 2E(a)=\tfrac18\log\ell+\text{constant}+o(1). \tag{16}
$$

It remains to integrate $\theta^2-\phi^2$. On $t<0$ the difference has a finite limiting integral. On $[0,L]$ the same holds for $\theta^2$ by §4. There
$$
 \phi^2=\pi^2/4-\pi/k+
 O\big(k^{-2}+\theta^2/k\big).
$$
The error has a limiting integral by the bound $C/(1+\min(t,L-t))^2$ and the two end limits. We have
$$
 \int_0^L \frac{dt}{k(t)}=\gamma^{-1}\log\ell+\text{constant}+o(1).
$$
On $[0,\ell/2]$ subtract $1/(\gamma(1+t))$ using (4) with error $O((1+t)^{-2})$ and take the fixed-end limit. On $[\ell/2,L]$ substitute $t=\ell x$. Then $\ell/k(\ell x)$ converges in the interior by (4) and is dominated by $C/\sqrt{3/2-x}$ by (5). This deals with both parts of the integral.

On $[L,R]$ subtract $\pi^2/16$ from $\theta^2$ and $\pi^2/4$ from $\phi^2$. Both residual integrals converge by (8), (10) and $|\phi-\pi/2|\le C e^{-(R-t)/2}$. On $[R,\infty)$ the difference $|\theta^2-\phi^2|$ is bounded by $C k^2\le C' e^{-(t-R)}$ since the derivative of the squared arccosine is bounded on $[0,1]$. It therefore also has a limiting integral. Substitution in (15) gives
$$
 2E(\theta)-2E(\phi)
 =-\tfrac12 L+\tfrac{2}{\pi\gamma}\log\ell-\tfrac38\log\ell+
 \text{constant}+o(1). \tag{17}
$$
Combining (14), (16), (17), with $2/(\pi\gamma)=4$ and $L=3\ell/2$, yields
$$
 \log F_M=-\tfrac34\log M+\tfrac{15}4\log\log M+\text{constant}+o(1).
$$
Every constant here is a finite real limit. Exponentiating proves the claimed strictly positive finite prefactor and the uniqueness of the requested power.

### Fixed opposite strengths

The same argument gives, for each fixed $\lambda>0$,
$$
 F_M(\lambda,-\lambda)\sim C_\lambda M^{-3/4}(\log M)^{4/\lambda-1/4},
 \qquad 0<C_\lambda<\infty .
$$
In §1 use $\lambda X$ in the potential and resolvent formulas. This multiplies the off-diagonal symbol entries by $\lambda$. In §§2–7 replace $k$ by $\lambda k$ throughout, leaving $h,\theta$ and the two free channel functions unchanged. The translated limit in (10) is multiplied by $\lambda$ and continues to be positive. The bounds on derivatives and the rotation argument hold with constants depending on $\lambda$. The slope on $[L,R]$ is unchanged, since multiplying $k$ by a fixed number moves the crossover by only a fixed distance. In (17) the coefficient $2/(\pi\gamma)$ is divided by $\lambda$ by the integral of the reciprocal of $\lambda k$. No uniformity as $\lambda$ tends to zero is intended.
