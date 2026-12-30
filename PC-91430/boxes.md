# A density estimate in the full signed coefficient box

**Theorem.** Fix $0<A<B$ with $A/B$ irrational. The number of exceptions to the proposed corner property with
$$
 |m|,|n|\le M,\quad d=mA+nB\ge2B-A
$$
is at most $O_{A,B}(M^{3/2})$. The estimate includes combinations of opposite signs, with no bound on the amount of cancellation between their two summands.

Here we refine the [profile estimate](profile.md) to handle growing ranges of $x=(m+1)A/T$, where $T=A+B+d$. We use that proof's notation throughout. Its §1 gives a uniform absolute error. For large $|x|$ the signal is itself exponentially small, and an absolute error would leave most combinations of nearly cancelling times uncontrolled.

## 1. An inverse on the line

Let $\kappa=2b_1$ be the decay rate from the first pole pair in §2 of the profile proof. The regular part of the inverse is the kernel $g$ with Fourier transform
$$
 \widehat g(k)=\frac{\widehat b(k)}{1-\widehat b(k)}-\frac{12}{k^2},
\qquad \widehat b(k)=\left(\frac{\sin(k/2)}{k/2}\right)^2 .
$$
The origin is removable. We have $|g(u)|\le C e^{-\kappa |u|}$. Indeed the next poles above the first pair lie at height $2b_2>\kappa$. Shift the contour to a fixed height between the two, using the first pair's simple residues and the uniform $O((1+|\Re k|)^{-2})$ bound at large real part in this strip. Reflect for negative $u$.

Suppose $p$ is bounded, $p-b*p=F$ pointwise and $F$ decays exponentially. Then $\int F=0$. Pair the equation against a smooth compactly supported function of $u/L$ equal to one near zero. By Taylor expansion and the vanishing first moment of $b$, applying $I-b*$ to this test gives $L^1$ norm $O(L^{-1})$. Consequently
$$
 p(u)=C_p+F(u)-6\int |u-v|F(v)\,dv+(g*F)(u).                  \tag{1}
$$
For verification, put $q(u)=-6|u|$. The compactly supported function $q-b*q$ has second derivative $-12(\delta_0-b)$, hence Fourier transform $12(1-\widehat b)/k^2$. It follows that $(I-b*)(q+g)=b$ by uniqueness of Fourier transforms. Also $q*F$ is bounded by the first absolute moment times six since $\int F=0$. The remaining bounded homogeneous solution is constant. Indeed its distributional transform is supported at zero since $\widehat b(k)=1$ on the real axis only at zero. Thus it is a polynomial, which must be constant by boundedness. The equation fixes its pointwise representative.

## 2. A bound with nearly the pole rate

Let $c$ be the positive rate in (3) of the profile proof. Fix $0<\sigma<\min(c,\kappa/2)$. For $\kappa/2\le\rho<\kappa$ and $L>0$ take
$$
 w(u)=\exp\{\sigma|u|+(\rho-\sigma)\min(|u|,L)\},\qquad
 M_w=\sup_{i,j} w(x_i)|P_i+Q_j|
$$
over actual edges off both axes. It is finite for fixed $L$ by (3). The weight changes by at most a factor $e^{\kappa a}$ under shifts of length at most $a$, and increases outwards at least at rate $\sigma$ in the exponent. Write $\|v\|_w=\sup w|v|$. Constants below do not depend on $L,\rho,T$ for large $T$.

The local proof of (4) in the profile argument gives
$$
 \|E_P\|_w+\|E_Q\|_w \le \frac{C}{T}(1+M_w).                \tag{2}
$$
In detail, within a distance $O(T^{-1})$ of either strip edge a grid sum $P_i+Q_j$ can be compared with at most three actual edge values by using a nearby admissible column and a common row. All row coordinates differ by bounded amounts from $x_i$. The grid-to-integral discrepancy has total absolute weight $O(T^{-1})$ on precisely such pairs or on genuine edges, and there are only the extra bounded-coordinate terms near the axes. The same estimate for a column uses $\bigl||y_j|-|x_i|\bigr|\le1$ on the strip. Thus (2) uses only the local weighted supremum and the axial estimates.

Apply (1) to
$$
 P-b*P=F_0+E_1,\qquad F_0=\chi-b,\qquad E_1=E_P-KE_Q.
$$
Both terms on the right have zero integral, by the first part and $\int F_0=0$. Also $\|E_1\|_w\le C(1+M_w)/T$ because $K$ reflects and translates by at most one.

For $|u-u'|\le1$ we obtain
$$
 w(u)|P(u)-P(u')|
 \le C+\frac{C}{\kappa-\rho}\|E_1\|_w .                    \tag{3}
$$
For the direct term the estimate is immediate. For $q*E_1$, the difference of the two absolute-value kernels is constant on the half-line toward the origin up to the nearer of $u,u'$ if both are on the same side. Subtract this constant using $\int E_1=0$. The remaining contribution in absolute value is at most
$$
 12\int_{|v|\ge |u|-1}|E_1(v)|\,dv\le C w(u)^{-1}\|E_1\|_w
$$
using the outward growth at rate $\sigma$. When the two points straddle zero the same estimate follows directly. For $g*E_1$ use
$$
 w(u)\int e^{-\kappa|u-v|}|E_1(v)|\,dv
 \le \frac{2}{\kappa-\rho}\|E_1\|_w .
$$
The compactly supported $F_0$ gives a uniform constant even for $g*F_0$, by the exact decay at rate $\kappa$ and $w(u)\le e^{\kappa|u|}$. These prove (3).

On any actual off-axis edge we have
$$
 P_i+Q_j=P(x_i)-(KP)(y_j)+\chi(y_j)+E_Q(y_j).
$$
Every point entering the average of $P$ lies within distance one of $x_i$. By (2)–(3),
$$
 1+M_w\le C_0+\frac{C_1}{T(\kappa-\rho)}(1+M_w)
$$
with fixed positive constants. Take $\rho=\kappa-2C_1/T$ for large $T$ and then $L\to\infty$. We conclude that the residual $E$ in the equation for $H_T$ satisfies
$$
 |E(u)|\le C T^{-1} e^{-\rho |u|}.                            \tag{4}
$$
This step only absorbed an inequality for finite weighted norms. No initial decay assumption at a rate near $\kappa$ was used.

## 3. Signed combinations of large height

Since $\int E=\int vE(v)\,dv=0$, for $u\ge0$ one has
$$
 (q*E)(u)=-12\int_u^\infty(v-u)E(v)\,dv
$$
and there is a reflected formula on the left. In (1) applied to $H_T-H$, all terms now decay, so the constant is zero. The convolution of $e^{-\kappa|\cdot|}$ and $e^{-\rho|\cdot|}$ is at most $C(1+|u|)e^{-\rho|u|}$ by separating the segment between zero and $u$ from the two exterior half-lines. Hence
$$
 |H_T(u)-H(u)|\le\frac{C}{T}(1+|u|)\exp(-(\kappa-C'/T)|u|). \tag{5}
$$

Write $Z$ for the exterior zero set of the profile. Then
$$
 e^{\kappa|u|}|H(u)|\ge c_0\min(1,\operatorname{dist}(u,Z)),\qquad
 \#(Z\cap[-X,X])=O(1+X).                                    \tag{6}
$$
On compact ranges this follows from the simple zeros and the positive values of the continuous correction at both jumps. Far to the right, after multiplication by $e^{\kappa u}$, (5) of the profile proof gives a nonzero sinusoid of fixed frequency plus a term decaying to zero with its derivative. This follows by separating the first pair and using absolute convergence of the derivative series at $\tau=5$, with a further exponential factor for all later terms. Take small fixed disjoint neighborhoods of the sinusoid's zeros. The normalized profile is eventually bounded away from zero outside them, and inside each such neighborhood it has opposite signs at the two ends and derivative of one sign bounded away from zero. This proves both assertions there. Use reflection on the left.

Consequently for some fixed $\epsilon>0$, the only possible noncorners for large $T$ with $|x|\le\epsilon T$ satisfy
$$
 |(m+1)A-\xi T|\le C(1+|x|)\quad\text{for some }\xi\in Z,
 \qquad |x-\xi|<1 .                                         \tag{7}
$$
Indeed use (5)–(6) at $u=x$ and choose $\epsilon$ so that the normalized error is strictly less than $c_0$ on this range. The axes themselves are already known to be corners.

In any window $R\le T<R+1$ with $R$ large, among $|x|\le X$ there are thus
$$
 O((1+X)^2)                                                 \tag{8}
$$
possible exceptions, with a constant independent of $X\ge0$. For $X\le\epsilon R$, use (7) and the $O(1+X)$ zeros of size at most $1+X$. Each zero permits $O(1+X)$ choices for $m$, since $T$ varies by at most one, and each $m$ permits $O(1)$ choices for $n$. When $X>\epsilon R$, even the total number of pairs is $O(1+(R+1)X)=O((1+X)^2)$.

Finally, in the coefficient box the portion with $3B\le T\le\sqrt M$ has $O(M^{3/2})$ pairs by fixing $m$. For the rest use unit windows up to $(M+1)(A+B)$ with $X=(M+1)A/R$. Summing (8) gives
$$
 O\left(\sum_{\sqrt M-1\le R\le (M+1)(A+B)}(1+M/R)^2\right)
 =O(M^{3/2})
$$
over integer $R$. The number of eligible pairs is of order $M^2$ already in the positive quadrant. Therefore the exceptional fraction in the full signed box is $O(M^{-1/2})$. The argument does not decide whether even a single exception exists.
