# Uniform bounds for the number of axial stability bands

## 1. Statement

Take any $n\ge1$ concentric positive Newtonian wires of radii $0<r_1<\cdots<r_n$ and masses $m_i>0$. With
$$
 V(z)=-\sum_i\frac{m_i}{\sqrt{r_i^2+z^2}},\qquad
 \ddot z=-V'(z),\qquad \ddot q=V''(z(t))q/2 ,
$$
let $M(A)$ advance the transverse data from an upward central crossing to the next central crossing, for axial amplitude $A$. Count the components of $|\operatorname{tr}M(A)|<2$.

**Theorem.** There are absolute constants $C>1$ and $L>1$ with the following property. Split the ordered list of radii wherever $r_{i+1}/r_i>L$. For each resulting group $G$ put $w_G=\log(\max_G r_i/\min_G r_i)$. The number of stability bands is at most
$$
                        C\sum_G \exp(Cw_G).                         \tag{1}
$$
The same bound holds for the number of edge equations' real zeros counted with multiplicities, after increasing $C$ if needed. In particular all systems of $n$ rings have at most $\exp(C' n)$ bands for an absolute $C'$. The bound is linear in the number of groups for groups of bounded radius span, regardless of the number of wires in each group or the ratios of their masses.

This is a partial answer to [PC-91475](https://github.com/OpenRSI-Foundation/physics-commons/issues/14359). The proposed $2n-1$ remains open. The proof uses the angular equation of [Zhang and Cui, §§2–4](https://github.com/DelicateNorman/concentric-ring-stability/blob/71dfaa6f51ab00ad06cd12fdbbe8413bc3697dee/proof.md) and the endpoint ratios and concentration method of [Xie, §§1–3](https://github.com/zqxie77/physics-commons/blob/0872291187b2cbcd11d75574accb3410dde6b58e/solutions/zqxie77/PC-91475/submission/proof.md). We need concentration uniformly over an unbounded number of inner radii, including clusters. The cross terms between these radii will be retained.

## 2. Endpoint equations

Write $\ell=\pi/2$, $t=\log A$, $z=A\sin\theta$, $s=\sin\theta$, $c=\cos\theta$ on $0\le\theta\le\ell$. Set
$$
 U_i=(r_i^2+A^2s^2)^{1/2},\quad T_i=(r_i^2+A^2)^{1/2},\quad
 B_i=\frac{2m_i}{U_iT_i(U_i+T_i)},\quad
 J_i=\frac{A^2}2\left(\frac1{U_i^2}+\frac1{U_i(U_i+T_i)}\right),
$$
$$
 B=\sum B_i,\qquad P_i=B_iJ_i,\qquad P=\sum P_i,\qquad
 J=P/B,\qquad K=\tfrac34s^2J(2+c^2J).
$$
Energy conservation gives $\dot\theta=\sqrt B$ and $(\log\sqrt B)'=-scJ$, with a prime denoting an angular derivative. Then $w=B^{1/4}q$ solves
$$
                           w''=(1/2-K)w.                            \tag{2}
$$
For instance, if $v=\dot z$ then $vv_z=-V'$ gives $(\sqrt v\,q)_{zz}+(3/4)(v_z/v)^2\sqrt v\,q=0$. Substitution of $v=Ac\sqrt B$ gives (2), regular through the two ends.

Write the angular transfer matrix as
$$
                     W=\begin{pmatrix}a&b\\e&f\end{pmatrix},
                     \qquad af-be=1.
$$
The changes to physical coordinates at the ends are diagonal since $B'=0$ there. Time reversal about the turning point therefore gives $\operatorname{tr}M=2+4be=4af-2$. For the solution with initial column $(0,1)$ the physical displacement starts with positive velocity and
$$
 \frac d{d\tau}(z\dot q-\dot zq)
       =\sum_i\frac{3m_i r_i^2 zq}{2U_i^5},
$$
where $\tau$ is physical time. Thus $q/z$ increases while $q>0$ and stays positive up to the turn, where $\dot q>0$ too. This proves $b,f>0$, and the second-column solution is positive on $(0,\ell]$. The two ratios
$$
                 R_D=a/b,\qquad R_N=e/f,\qquad R_D-R_N=1/(bf)
$$
give the stability test $R_D>0>R_N$. A finite edge must be a zero of exactly one numerator.

For either $j=D,N$, $R_j$ is the minimum of
$$
              \int_0^\ell (g'^2+(1/2-K)g^2)\,d\theta               \tag{3}
$$
over smooth real $g$ with $g(0)=1$, imposing $g(\ell)=0$ only for $D$. Indeed the solution with initial column $(1,-R_j)$ is stationary with this value. On a variation $h(0)=0$ the form equals $\int_0^\ell v_2^2((h/v_2)')^2\,d\theta+(f/b)h(\ell)^2$, using the second-column solution $v_2$.

## 3. Uniform local bounds

Below all constants are independent of $n$, the radii and the masses. Put $d=1/\sqrt2$ and
$$
 q_D=d\coth(d\ell),\qquad q_N=d\tanh(d\ell),\qquad
                         \eta=q_N/4 .
$$
These $q_j$ are the ratios for $K=0$. We use the following facts whenever $|R_j(t)|\le\eta$.

* $\int_0^\ell K\,d\theta\le C_0$ for an absolute $C_0$. In (3) take one fixed test function equal to one up to $\ell/2$ and zero at $\ell$. On the other half $J\le\max_i J_i\le s^{-2}$.
* For some absolute $r>0$ all entries of $W$ extend holomorphically to $|\zeta-t|\le 4r$ and have modulus at most an absolute $M$ there. In the formulas replace $A$ by $A\exp(\zeta-t)$. For $r$ sufficiently small, $U_i,T_i$ have moduli comparable to their real values and arguments bounded by $4r$. Thus $B_i$ stay in a common sector about the positive axis of half-angle at most $12r$, with comparable moduli. It follows that $|B(\zeta)|\gtrsim B(t)$ and $|P(\zeta)|\lesssim P(t)$, pointwise in $\theta$. Hence $|K(\zeta)|\lesssim K(t)$. The iterated integral series for (2) gives both assertions.
* The denominator of $R_j(t)$ is bounded below by $1/[M(1+\eta)]$. Indeed $1=af-be$ and the corresponding numerator is at most $\eta$ times the denominator. In particular, when $|R_j(t)|=\eta$, its numerator has modulus at least $m_0=\eta/[M(1+\eta)]$.

## 4. Behavior far from every radius

We claim there is an absolute $B_*>0$ such that
$$
  |R_j(t)|\le\eta,\qquad \min_i|t-\log r_i|>B_*
                \quad\Longrightarrow\quad R_j'(t)\ge q_N,          \tag{4}
$$
where now the derivative is in $t$. Suppose otherwise and take a sequence of counterexamples with the minimum distance tending to infinity. Pass to a subsequence with $j$ fixed. All wires split into inner radii at most $\delta A$ and outer radii at least $A/\delta$ for some $\delta\to0$. The two groups may vary arbitrarily. Put
$$
 H=\sum_{\rm out}m_i/r_i^3,\qquad h(z)=\sum_{\rm in}
                 m_i(r_i^2+z^2)^{-3/2},\qquad
 I=\int_0^\infty z^2h(z)^2\,dz,\qquad Q=(I/A^3)^{1/2}.
$$
The outer sums satisfy $B_{\rm out}=H(1+O(\delta^2))$ and $P_{\rm out}=O(\delta^2 H)$ uniformly. We show that
$$
             Q=O(H),\qquad H>0,\qquad B/H=1+o(1).                 \tag{5}
$$

Let $m=\sum_{\rm in}m_i$. The case $m=0$ in the following estimates is immediate. Otherwise $I\gtrsim m^2/(\delta A)^3$ by integration up to $\delta A$, while $h(z)\le m/z^3$. With $u=\sqrt\delta$ these imply
$$
 \int_{uA}^\infty z^2h^2\,dz=o(I),\qquad
 \int_{s>u}s^2h(As)^2\,d\theta
      \lesssim m^2 A^{-6}u^{-3}=o(Q^2).                           \tag{6}
$$
Here $\int_{s>u}s^{-4}\,d\theta\lesssim u^{-3}$. The exact identity
$$
 P_i=\frac{m_i A^2}{U_i^3 T_i^2}
            \left(1-\frac{U_i^2}{(U_i+T_i)^2}\right)
$$
gives $P_{\rm in}\le h(As)$ everywhere and $P_{\rm in}=(1+o(1))h(As)$ uniformly on $s\le u$. On that short interval $d\theta=(1+o(1))\,ds$, so
$$
                 \int_{s\le u} s^2 P_{\rm in}^2\,d\theta
                              =(1+o(1))Q^2.                       \tag{7}
$$
Since $B(\theta)\le B(0)$, the quadratic term in $K$ and §3 now yield $Q\lesssim B(0)$. On the other hand
$$
 B_{\rm in}(0)\le \frac{2}{A^2}\sum_{\rm in}\frac{m_i}{r_i}
       \lesssim \frac1{A^2}\int_0^{\delta A} z h(z)\,dz
       \le \sqrt\delta\,Q .
$$
In this chain the last bound is for the integral with its factor $A^{-2}$, and the implied constant in the preceding comparison carries through. Indeed each integrated summand contributes at least $(1-1/\sqrt2)m_i/r_i$ before division by $A^2$. Thus $B_{\rm in}(0)=o(B(0))$, proving (5).

Combining (5)–(7), the quadratic part of $K$ concentrates at angle zero with integral
$$
                  \kappa+o(1),\qquad \kappa=\frac{3I}{4H^2 A^3}.
$$
The linear part has integral $o(1)$ by Cauchy–Schwarz on $s\le u$ and (6) on its complement. In particular $\int\theta K\,d\theta=o(1)$. These conclusions hold also when $A$ is replaced by $Ae^\sigma$ for each fixed real $|\sigma|\le r$. The split is unchanged up to enlarging $\delta$ by a constant, $H,I$ are unchanged, and (5) still holds since $Q$ is only multiplied by $e^{-3\sigma/2}$. The new concentration strength is $\kappa e^{-3\sigma}$.

Extract a subsequence with $\kappa\to\kappa_\infty$. Variation of constants in (2) gives, for each such real $\sigma$,
$$
 W(t+\sigma)\ \longrightarrow\
 \begin{pmatrix}
 \cosh(d\ell)&\sinh(d\ell)/d\\d\sinh(d\ell)&\cosh(d\ell)
 \end{pmatrix}
 \begin{pmatrix}1&0\\-\kappa_\infty e^{-3\sigma}&1\end{pmatrix}.
$$
In fact the integral correction to a column is minus the integral of $K w$ times the free propagator from $\theta$ to $\ell$ applied to $(0,1)^\top$. Both $w$ and the propagator can be replaced by their values at $\theta=0$ with error $O(\int\theta K)$, since the columns and their first angular derivatives in the scalar equation are bounded by the integral bound on $K$. The uniform holomorphic bound in §3 and the identity theorem give convergence of derivatives at $\sigma=0$ as well, by normal families. Both limiting denominators are positive. Hence
$$
             R_j(t)\to q_j-\kappa_\infty,\qquad
             R_j'(t)\to 3\kappa_\infty\ge 3(q_N-\eta)>q_N .
$$
This contradiction proves (4). In particular no assumption on relative spacings inside the two groups was used.

## 5. Counting with contacts

Take the windows $[\log r_i-B_*,\log r_i+B_*]$ and merge overlapping windows. In any complementary gap, every zero of $R_j$ is a strict upward crossing by (4). Thus each gap has at most one zero of a given type. Moreover any interval in that gap on which $|R_j|<\eta$ has length at most $D_*=2\eta/q_N$.

Choose $\log L=2B_*+D_*+1$ in (1). Enclose the windows of each group in their smallest closed interval $I_G$ of length $w_G+2B_*$. Successive $I_G$ are separated by more than $D_*$. A connected component of $|R_j|<\eta$ meeting $I_G$ cannot reach another such interval and has length at most $w_G+2B_*+2D_*$. It has finite endpoints where $|R_j|=\eta$. The complement of all $I_G$ consists of at most one more gap than there are groups, with at most one simple zero per type per gap.

Cover $I_G$ by $O(1+w_G)$ closed intervals of length at most $r$ from §3. In one containing a zero pick such a zero $t_0$, and denote the relevant numerator by $U$. Join $t_0$ to one endpoint of its component of $|R_j|<\eta$ by real centers $t_0,t_1,\ldots,t_k$, successive distances at most $r$, with $k\le C_1(1+w_G)$. At every center §3 applies, including the endpoint. Let $M_i$ be the maximum modulus of $U$ on the closed disk of radius $r$ about $t_i$. At the last center $M_k\ge m_0$. Hadamard's three-circle theorem at radii $r,2r,4r$ gives
$$
                  M_{i+1}\le (M_i M)^{1/2},\qquad
        \log(M/M_0)\le 2^k\log(M/m_0).
$$
The branches coincide on overlaps by the analytic formulas. Take a point of maximum for $M_0$. Its disk of radius $3r$ stays in the $4r$ disk about $t_0$, and its closed disk of radius $2r$ covers the whole small real interval. Jensen's inequality for zeros bounds their total multiplicity there by $\log(M/M_0)/\log(3/2)$. Summing, absorbing $1+w_G$ into the exponential with a larger constant, proves the edge bound (1). The argument includes tangencies. Removing these finitely many points leaves at most one more interval than there are points, proving (1) for bands too. Finally $w_G\le(|G|-1)\log L$, which yields the asserted uniform exponential bound in $n$.
