# A strict one-third bound for the spin-pair concurrence gap

## 1. Setup

**Theorem.** If two explanations in [PC-91290](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91290) give the same angular distribution, the absolute difference of their concurrences is strictly below $1/3$.

Use the problem's Pauli coordinates
$$
 4\rho=I+(a\cdot\sigma)\otimes I+I\otimes(b\cdot\sigma)
       +\sum T_{ij}\sigma_i\otimes\sigma_j,\qquad
 R_0=\begin{pmatrix}1&b^\top\\ a&T\end{pmatrix}.
$$
Both $\rho,\rho'$ are complex positive semidefinite of trace one and rank at most three. The analyzing powers in $[1/3,2/3]$ give positive ratios $p=\alpha/\alpha'$, $q=\beta/\beta'$, $r=pq$. Equality of the angular data means $R'_0=D_pR_0D_q$, with $D_p=\operatorname{diag}(1,p,p,p)$ and similarly for $q$.

Suppose to the contrary, after ordering the states, that their concurrences $s,d$ satisfy $s-d\ge1/3$. For spin flip $J=\sigma_y\otimes\sigma_y$, denote the square roots of the eigenvalues of $\rho J\bar\rho J$ by $x\ge y\ge z\ge0$ and a fourth zero, so $s=x-y-z$. Denote primed quantities similarly. Define
$$
 \lambda=(x+y+z,\ x+y-z,\ x-y+z,\ x-y-z),\quad
 t=x^2+y^2+z^2,\quad W=-\det R_0.
$$
We use the factorization of [Zhang and Cui, §§2–3](https://github.com/DelicateNorman/rank-three-spin-gap/blob/5894230ef884c866bd3653ea3cc3bf748addbe32/proof.md)
$$
 W=\lambda_0\lambda_1\lambda_2\lambda_3\ge s^4,\qquad
 4t=\sum_{j=0}^3\lambda_j^2=1-|a|^2-|b|^2+\|T\|_F^2.
$$
Hence $W'=r^3 W>0$ and $d>0$ by the same factorization. The ratios straddle one, since otherwise one explanation is a local depolarization of the other. A strict depolarization on either qubit adds a positive definite product term, as each entangled state has full-rank marginals. This contradicts the rank cap. Swap particles if necessary to have $1/2\le p<1<q\le2$.

The sum of all primed roots is at most one by the trace norm bound on the product of the square roots of two density matrices, here $\rho'$ and its spin flip. Thus $W'\le d(1+d)^2/4$, by bounding the product of the two middle factors by the square of their arithmetic mean $x'\le (1+d)/2$. For $r\ge1$ this requires $4s^4\le(s-1/3)(s+2/3)^2$. But for $v_*=s-1/2\ge-1/6$ the difference is
$$
 4v_*^4+7v_*^3+(7/2)v_*^2+v_*/4+5/216
 \ \ge\ (7/3)v_*^2+v_*/4+5/216>0 .
$$
Thus $1/2<r<1$. We will use [Titov, (4)](https://github.com/DTitovAI/physics-commons-research/blob/d372a92c2ec999b44c971460aef006d3f4c1144b/pc-91290/proof.md) in the weaker form
$$
                     |b|\ge(1-r)/(q-p). \tag{1}
$$
For completeness, take a unit vector of $\ker\rho'$ in Schmidt form $\cos\theta|00\rangle+\sin\theta|11\rangle$ with $u_*=\cos(2\theta)\ge0$, $k_*=\sin(2\theta)\ge0$. Set $\xi=a_z,\ \eta_*=-b_z$ in those bases. The even principal block of $\rho'$ is $H$ times the projector orthogonal to this vector in the block, so $D_*=q\eta_*-p\xi=2u_* H$. The even block of $\rho$ has trace $(H-(1-r)/2)/r$, diagonal difference $(\xi-\eta_*)/2$ and off-diagonal magnitude $k_* H/(2r)$. Positivity gives
$$
 2H-(1-r)\ge\sqrt{r^2(\xi-\eta_*)^2+4k_*^2 H^2}.
$$
Hence $u_*>0$ and $D_*\ge(1+k_*)(1-r)/u_*$. Squaring, with $Z_*=(q-p)\eta_*$ and $r(\xi-\eta_*)=q(Z_*-D_*)$, gives $q^2(Z_*-D_*)^2\le(D_*-(1-r)/u_*)^2$. This implies (1).

## 2. A pencil comparison

Put $J_0=\operatorname{diag}(1,-1,-1,-1)$ and $\mathcal L=R_0J_0R_0^\top J_0$. We use the following elementary filtering argument, including a limit to cover singular states. Replace both states by the same convex admixture of $I/4$ with sufficiently small positive weight. The states remain entangled, the rescalings persist, and the fourth spin-flip root $z_4$ can now be positive. For this paragraph and the next, add $(z_4,-z_4,-z_4,z_4)$ to the displayed list defining $\lambda$, and likewise on the primed side.

In the full-rank case there are real matrices $H_1,H_2$ preserving $J_0$ such that
$$
 R_0=H_1 D H_2^\top,\qquad
 D=\operatorname{diag}(\lambda_0,\lambda_1,\lambda_2,-\lambda_3).
$$
Indeed minimize the trace under filtering by $G_1\otimes G_2$ with $G_j\in SL(2,\mathbb C)$, without renormalization. Positive definiteness bounds the objective below by a positive multiple of $\|G_1\|_F^2\|G_2\|_F^2$, so a minimum exists. Variation by traceless Hermitian generators makes both marginal matrices scalar. Local unitaries diagonalize the real correlation block by proper rotations. The resulting Bell-diagonal state has the four original spin-flip roots as eigenvalues. To see this, the roots of $L L^\dagger$ are the singular values of $L^\top J L$ by cycling factors, and $G_j^\top\sigma_y G_j=\sigma_y$. The Bell basis can be ordered by local rotations, or equivalently the diagonal correlations can be permuted and their signs flipped in pairs. Taking the correlation sign triples $(+,+,-),(+,-,+),(-,+,+),(-,-,-)$ in decreasing order of the eigenvalues gives $D$. The Pauli-coordinate actions of the filters and their inverses preserve $J_0$ because they preserve determinants of Hermitian two-by-two matrices. This proves the decomposition.

Consequently the pencil $R_0J_0R_0^\top-c^2J_0$ is congruent to the diagonal matrix with entries $\lambda_0^2-c^2,c^2-\lambda_1^2,c^2-\lambda_2^2,c^2-\lambda_3^2$. The primed pencil at $rc$ is congruent via $(qD_p)^{-1}$ to
$$
 R_0J_0R_0^\top-c^2J_0
 -(1-q^{-2})(1,a^\top)^\top(1,a^\top)+(1-p^2)c^2 e_0e_0^\top .
$$
At $c=\lambda_1$ this has at most one negative direction, so $\lambda'_2\le r\lambda_1$. At $c=\lambda_3$ it has at most two positive directions. For all sufficiently small admixtures $\lambda'_0>r\lambda_3$, since at zero admixture $W'=r^3W>(rs)^4$. Hence $\lambda'_2\ge r\lambda_3$. Taking the limit gives
$$
                         rs\le\lambda'_2\le r\lambda_1. \tag{2}
$$
Also $\mathcal L$ has eigenvalues $\lambda_j^2$ by the decomposition and continuity. For the original rank-deficient states we have
$$
 \operatorname{tr}\mathcal L=4t,\qquad
 2\operatorname{tr}\mathcal L^2-(\operatorname{tr}\mathcal L)^2+8W=0 \tag{3}
$$
by expanding the factors in §1, and similarly for the primed state.

## 3. Scalar coordinates

Define
$$
\begin{gathered}
 k=p^2,\quad P=k+q^2,\quad g=q^2-k,\quad K=P-2r^2,\quad
 A=r^2-k,\quad B=q^2-r^2,\quad \kappa=(1-k)(q^2-1),\\
 E=2r(1-r),\qquad Q=P-2r=\kappa+(1-r)^2=K-E .
\end{gathered}
$$
Thus $A,B,\kappa>0$, $AB=r^2\kappa$, $g=A+B$, $K=B-A$. Write
$$
 \eta=4yz,\quad f=2(t-s^2)=4(s(y+z)+y^2+yz+z^2),\quad
 w=f/s^2,\quad \epsilon=\eta/s^2,\quad \ell=\lambda_0/s.
$$
The useful identities and inequalities are
$$
 \ell^2=1+w+\epsilon,\quad W/s^4=1+w+(\ell+1)\epsilon,\qquad
 \epsilon\le w^2/16,\qquad
 \lambda_1^2/s^2\le1+w .
$$
Indeed $\lambda_1=s+2y$, $\lambda_2=s+2z$ and $w\ge4(y+z)/s$.

Set $X=1-s^2-f-|a|^2$, $Y=1-s^2-f-|b|^2$. To handle all possible degeneracies in the filtering argument let $\mathbf u=H_1^\top e_0$, $\mathbf v=H_2^\top e_0$ at positive admixture. They have $J_0$-norm squared one and $\mathbf u^\top D\mathbf v=1$. With $\Delta_i=\lambda_0^2-\lambda_i^2\ge0$ for $1\le i\le3$,
$$
 1-|a|^2=\mathbf v^\top J_0 D^2\mathbf v
         =\lambda_0^2+\sum_i\Delta_i\mathbf v_i^2 ,
 \qquad
 1-|b|^2=\lambda_0^2+\sum_i\Delta_i\mathbf u_i^2 .
$$
The weighted components are bounded, so pass to simultaneous subsequential limits
$$
 P_i=\lim\sqrt{A\Delta_i}\mathbf v_i/s,\qquad
 Q_i=\lim\sqrt{B\Delta_i}\mathbf u_i/s .
$$
No bound on the filters themselves is needed. From now on all quantities except explicit limiting formulas refer to the original states. We obtain $X,Y\ge\eta$ and
$$
 \begin{aligned}
 u&=(AX+BY)/s^2=g\epsilon+\sum_i(P_i^2+Q_i^2),\\
 v&=(BY-AX)/s^2=K\epsilon+\sum_i(Q_i^2-P_i^2).
 \end{aligned} \tag{4}
$$
In particular $u\ge|v|$ and $|b|^2\le1-\lambda_0^2$.

We must have $d<rs$. Indeed (1) gives $s^2\le \kappa/Q$, and $\kappa\le3(r^2-1/4)$ since $k\ge1/4$. For $r\ge2/3$ the strict inequality $s(1-r)<1/3$ follows directly. For $r\le2/3$ put $j=r-3/5$. Then
$$
 (1-r)^2-3(r^2-1/4)[9(1-r)^2-1]
 =0.0148-0.008j+22.63j^2-10.8j^3-27j^4>0
$$
on $|j|\le1/10$. All terminating decimals are rationals. This again gives $s(1-r)<1/3$, proving $d<rs$.

## 4. The second rank condition in three directions

Let $V=\kappa/s^2$, and let $d_i$ be the spatial diagonal entries of $D$, with their signs. Write
$$
 k_i=d_i^2/s^2-1+\epsilon
     \quad (k_1=4xy/s^2,\ k_2=4xz/s^2,\ k_3=\epsilon).
$$
Each $k_i$ is in $[0,w]$. The two equations we need are
$$
 4t'/s^2=4r^2+K-V+v+P w, \tag{5}
$$
$$
\begin{aligned}
 0={}&(u+gw)^2+2g u-2Vv+(K-V)^2-E^2+2w(g^2-VP-2r^2Q)\\
 &+4r^2\epsilon\{(\ell+1)(K\ell-Q)-2V\}\\
 &+4r^2\sum_i\left[k_i(Q_i^2-P_i^2)
       +\frac{2\sqrt V}r\,\frac{d_i}s P_iQ_i\right].
\end{aligned} \tag{6}
$$

Here is a derivation. At positive admixture put
$$
 a_j=\mathbf u^\top J_0D^j\mathbf u,\qquad b_j=\mathbf v^\top J_0D^j\mathbf v
 \quad(j=2,4),\qquad c_3=\mathbf u^\top D^3\mathbf v.
$$
The matrix $\mathcal L'$ is similar to
$$
 \begin{aligned}
 &D\big(q^2J_0+(1-q^2)\mathbf v\mathbf v^\top\big)
 D\big(kJ_0+(1-k)\mathbf u\mathbf u^\top\big)\\
 &\qquad=r^2D^2+B D^2J_0\mathbf u\mathbf u^\top
            -A D\mathbf v\mathbf v^\top D J_0-\kappa D\mathbf v\mathbf u^\top .
 \end{aligned}
$$
Write $N=B a_2-A b_2$. Taking the first two traces and using $\mathbf u^\top D\mathbf v=1$ gives
$$
 \begin{aligned}
 \operatorname{tr}\mathcal L'&=r^2\operatorname{tr}\mathcal L+N-\kappa,\\
 \operatorname{tr}(\mathcal L')^2&=r^4\operatorname{tr}\mathcal L^2+
 2r^2(Ba_4-Ab_4-2\kappa c_3)+(N-\kappa)^2+2AB a_2b_2.
 \end{aligned}
$$
In the second line the cross term between the $B$ and $-A$ summands is $-2ABc_3$, equal to the cross term between $r^2D^2$ and the last summand.

All these scalars have finite limits. With $L_0=s^2+f$, writing the same letters for the limits, we have
$$
 \begin{aligned}
 a_2&=L_0+Y,\qquad b_2=L_0+X,\qquad N=K L_0+s^2v,\\
 a_4&=(L_0+s^2)a_2+\lambda_0^2(\eta-s^2)
             +(s^4/B)\sum_i k_i Q_i^2,\\
 b_4&=(L_0+s^2)b_2+\lambda_0^2(\eta-s^2)
             +(s^4/A)\sum_i k_i P_i^2,\\
 c_3&=\lambda_0^2-\frac{s^2}{\sqrt{AB}}\sum_i d_i P_i Q_i .
 \end{aligned}
$$
For $a_4,b_4$ use $\lambda_0^4-d_i^4=(\lambda_0^2+d_i^2)\Delta_i$ and $\lambda_0^2+d_i^2=L_0+s^2+s^2 k_i$ at the limit. For $c_3$ subtract $\lambda_0^2\mathbf u^\top D\mathbf v$ first. This verifies the limits even when some $\Delta_i$ vanish.

The first trace gives (5). Substitute both traces in (3) for $\rho'$, using (3) for $\rho$ and $W'=r^3W$. This gives
$$
\begin{aligned}
0={}&8r^3(1-r)W+4r^2(Ba_4-Ab_4-2\kappa c_3)\\
 &+(N-\kappa)^2+4AB a_2 b_2-4r^2(L_0+s^2)(N-\kappa).
\end{aligned}
$$
Now $N^2+4ABa_2b_2=(g L_0+s^2u)^2$, $\lambda_0^2=L_0+\eta$, $W=s^2 L_0+s\eta(\lambda_0+s)$. Substituting the displayed limits and dividing by $s^4$ gives (6), using $g^2=K^2+4r^2\kappa$.

## 5. Scalar bounds

Set
$$
 h=d/s,\quad R=9(1-h)^2,\quad \tau=\lambda'_2/(rs),\quad
 e=V-Q,\quad D_*=\kappa R-Q.
$$
Then $0<h<r$, $h\le2/3$ and $1/s^2\le R$. By (2), (1) and §3,
$$
 1\le\tau^2\le1+w\le V/Q\le\kappa R/Q,\qquad 0\le e\le D_*.
$$
Thus $w\le e/Q$. Also $4r^3(1+w)\le3h(1-h)(3-2h)^2$ by $W'\le d(1+d)^2/4$, whence $h\ge1/54$. Define
$$
 M=2(h^2-rh+r^2/h-r^2),\qquad x_0=M-E=2(r-h)(r-h^2)/h>0,
 \qquad t_0=M-K+V=x_0+e .
$$
The factors $\lambda'_0,\lambda'_1$ differ by $\lambda'_2-d$, with product $r^2s^2(1+w+(\ell+1)\epsilon)/(h\tau)$. Since the sum of all four squares is $4t'$, equation (5) gives
$$
 v=t_0+2(\tau-1)[r^2(\tau+1)-rh+r^2/h]
   +\frac{2r^2}{h\tau}\{1+w-\tau^2+(\ell+1)\epsilon\}-Pw .
$$
For $T_*\ge\sqrt{1+w}$ choose any
$$
 0\le m\le\min\left(P,\frac{2r^2}{hT_*},2r^2+\frac{2r(r-h^2)}{h(1+T_*)}\right).
$$
Splitting $w=(\tau^2-1)+(1+w-\tau^2)$ gives
$$
                  v\ge t_0-(P-m)w+m(\ell+1)\epsilon . \tag{7}
$$
Including $Y$ in the bound from (1) gives $w+(u+v)/(2B)\le e/Q$. Since $u\ge v$ and $B-Q=2r-k-r^2\ge0$, we get the optional refinement
$$
                (m-k-r^2)w\le (B-Q)D_*/Q-x_0 . \tag{8}
$$

## 6. A tangent covering all three directions

Write $[z]_+=\max(0,z)$ and let $W_*$ be an upper bound on $w$. For a parameter $0\le b_0\le1$ define
$$
 L=(1+b_0)t_0,\quad C_b=K+L=V+M+b_0t_0,\quad
 F_b^2=(g+L)^2-4r^2V,\quad G_b=C_b-F_b.
$$
We use a tangent only when $F_b>0$ and we have a bound $0\le G_*\le M$ on $G_b$ from above for $Q\le V\le\kappa R$. Here are sufficient tests. Put $k_b=r^2/(1+b_0)-A$. Then
$$
 \begin{aligned}
 F_b^2&=(C_b-2k_b)^2+4r^2 J_b,\\
 J_b&=M-\frac{b_0 K}{1+b_0}+\frac{2A}{1+b_0}-\frac{r^2}{(1+b_0)^2},\\
 F_b^2&=C_b^2-4A\left((1-k)V/\kappa-A-M-b_0t_0\right).
 \end{aligned}
$$
When $J_b>0$, $F_b>0$ and $G_b$ increases with $V$ by differentiation. The same conclusion holds when $b_0=0$, $C_b\le2k$ at $V=\kappa R$ and the radicand there is positive, by the first line. We may bound $G_b$ by the positive part of its endpoint value in either case, rationalizing the difference using the last line. Also $G_b\ge-2A$ since $F_b\le g+L$.

Require in addition
$$
                M+b_0 x_0-G_*\ge [r^2-b_0 Q]_+ W_* . \tag{9}
$$
Then $F_b-V=M+b_0t_0-G_b\ge r^2 w$ since $e\ge Qw$. For each direction $i$ this implies
$$
 (g+L)(P_i^2+Q_i^2)-(F_b-2r^2 k_i)(Q_i^2-P_i^2)
            +4r\sqrt V\,(d_i/s)P_i Q_i\ge0. \tag{10}
$$
Indeed the trace of this quadratic form is positive and its determinant is
$$
 4r^2\{(F_b-V)k_i-r^2 k_i^2+V\epsilon\}\ge0,
$$
by $d_i^2/s^2=1+k_i-\epsilon$ and $0\le k_i\le w$.

Use $(u+gw)^2=2L(u+gw)-L^2+(u+gw-L)^2$ in (6). By (4) and (10), the terms linear in $u,v$ and the spatial sum together are bounded below by
$$
 2(F_b-V)v+2\epsilon\{(g+L)g-F_b K\}.
$$
Use (7) in this expression. Including the separate $\epsilon$ term of (6), the total coefficient of $2\epsilon$ is at least
$$
 \begin{aligned}
 &(g+L)g-F_b K+4r^2(E-V)+2m(F_b-V)\\
 &\qquad\ge H_*:=2A(g+(1+b_0)T_0)+4r^2(E-\kappa R)
                    +2m(M+b_0 x_0-G_*),\\
 &\hspace{50mm} T_0=M-K+\kappa R\ge t_0 .
 \end{aligned}
$$
Here $(\ell+1)(K\ell-Q)\ge2E$, $F_b\le g+L$ and $2A(1+b_0)-4r^2\le0$, so increasing $V$ to $\kappa R$ is allowed in $2A(g+L)+4r^2(E-V)$. Since $\epsilon\le wW_*/16$, the contribution is at least $2w\min(0,H_*)W_*/16$.

The square remainder is at least $[\beta_0w-\alpha_0]_+^2$ with $\alpha_0=b_0 T_0$, $\beta_0=[m-2k]_+$, by (7), $u\ge v$, and $g-P=-2k$. On collecting the other terms with $g^2-PK-2r^2 Q=-2rE$ we obtain
$$
 0\ge H+2J_* w-2G_b(t_0-(P-m)w)+[\beta_0w-\alpha_0]_+^2,
$$
where
$$
 \begin{aligned}
 H&=M^2-E^2-\alpha_0^2,\\
 J_*&=mM-2rE+\min(0,b_0m-2k(1+b_0))T_0+\min(0,H_*) W_*/16 .
 \end{aligned}
$$
Since $x_0+(m-2r)w\le t_0-(P-m)w\le T_0-(P-m)w$ and $-2A\le G_b\le G_*$, the right side is bounded below by the least of three functions
$$
         a_*+2 b_* w+[\beta_0w-\alpha_0]_+^2,\quad 0\le w\le W_*, \tag{11}
$$
with pairs
$$
     (H,J_*),\qquad
     (H-2G_*T_0,J_*+G_*(P-m)),\qquad
     (H+4A x_0,J_*+2A(m-2r)).
$$
To exclude a box it suffices that all three minima are positive for one tangent. With $b_*\ge0$ the minimum is $a_*$. With $b_*<0$ and $\beta_0>0$ it is attained at the smaller of $W_*$ and $(\alpha_0\beta_0-b_*)/\beta_0^2$. When $b_*<0$ and $\beta_0=0$ take $W_*$. Thus $w$ has been eliminated without sampling.

## 7. Exact exclusion of the remaining boxes

The only parameters we subdivide are $(r,h,k)$. The interval for $w$ is handled by (11). The verifier [verify3.py](verify3.py) uses integers throughout. Here are the enclosure rules and how to read the output.

### Domain and rounding

The initial closed box is
$$
 [1/2,1]\times[1/64,2/3]\times[1/4,1].
$$
The lower endpoint for $h$ is below the necessary $1/54$ of §5. On each box impose $h\le r$ and $k\le r^2$. Raise the lower endpoint of $r$ to at least the lower endpoint of $h$. Clip the upper endpoints of $h$ and $k$ by those of $r$ and $r^2$ respectively. Empty ranges are rejected. The root box covers both power endpoints. Including boundary points in the enclosure does not require evaluating any of the earlier strict-domain quotients there.

In the code the scale is $S=3\cdot2^{25}=100663296$. The tuple of integer endpoints is $(l,r,m0,h,p,k)$ in code notation, in coordinate order. In particular the code variable named `p` is the *lower endpoint of the squared ratio* $k$, in units of $1/S$. Below, subscripts $-$ and $+$ denote lower and upper real endpoints. Bounds are rounded down and up respectively with integer floor division and `ceil_div`. The latter uses $\lceil a/b\rceil=-\lfloor -a/b\rfloor$ for $b>0$. The routine `root` returns $\lfloor\sqrt n\rfloor$. For $n>0$ it starts at a power of two above the root and iterates $x\mapsto\lfloor(x+\lfloor n/x\rfloor)/2\rfloor$. The arithmetic-geometric mean bound keeps $x$ at least the floor of the root, and a strict decrease is forced whenever $x^2>n$.

### Initial bounds and the scalar refinement

The quantities used in a box have the following bounds.

* The endpoints of $r^2$ give those of $A=r^2-k$ with the lower endpoint clipped at zero. Use $\kappa=(1-k)A/k$ and $R=9(1-h)^2$. The code pairs `a,A`, `b,B` and `y,Y` enclose these three quantities respectively.
* The integer `d` divided by $S^2$ bounds $D_*=\kappa(R-1)-(1-r)^2$ from above. Likewise `prod` divided by $S^4$ bounds $3h(1-h)(3-2h)^2-4r^3$ from above, taking each nonnegative factor at its own upper bound. A strictly negative value of either integer rules out the box.
* Use the better lower bound on $Q$ from $Q=(r-k)^2/k$ and $Q=\kappa+(1-r)^2$. For the first identity use $[r_- - k_+]_+^2/k_+$. An upper bound $W_*$ on $w$ comes from the product inequality in §5 upon division by $4r^3$ with the denominator at its lower bound. Reduce $W_*$ using $D_*/Q$ when the lower endpoint of $Q$ is positive.
* At fixed $h$, $M$ increases in $r$ on $h\le r$ since $M_r\ge 2(2-3h)\ge0$. At fixed $r$, $M_h\le2(h-1)<0$. For the lower value first minimize in $r$ at $\max(r_-,h)$. On the portion of the diagonal that occurs here, $h\ge1/2$ and $M(h,h)=2h(1-h)$ decreases. Thus a lower bound uses $(\max(r_-,h_+),h_+)$ and the upper one uses $(r_+,h_-)$. The code names the two bounds `z,Z`. Use that $E=2r(1-r)$ decreases for $r\ge1/2$, giving $x_0\ge[M_- - E_+]_+$.
* Choose $T_*$ by rounding $\sqrt{1+W_*}$ up, using one plus the integer square root at scale $S$. In the formula before (7), take the lower bound $P_-=Q_-+2r_-$, use lower endpoints in the other numerators and upper endpoints in their denominators. The difference $r_- - h_+^2$ is positive on the initial box. This chooses one admissible $m$ for every point in the box. When $Q_->0$ and $m>k_++(r^2)_+$, apply (8), using the upper bound $2r_+-k_- - r_+^2$ for $B-Q$ (the expression increases in $r$). The code's `num` bounds $(B-Q)D_*-Qx_0$ from above at scale $S^3$. A negative value excludes the box. Otherwise divide by a lower bound on $Q(m-k-r^2)$ for a possible reduction of $W_*$. At most three passes are used. A smaller upper bound on $w$ preserves the validity of the last $m$.

### Tangent tests

We try $b_0\in\{0,1/3,1/2,1/4,1/6,1\}$ in this order. Failure of a sufficient test skips that tangent. The test for $J_b>0$ in §6 uses $K=1-r^2+\kappa$ at its upper endpoint and multiplies the expression by $(\mathrm{den}+n)^2$ for $b_0=n/\mathrm{den}$. The alternative at $b_0=0$ requires $M+\kappa R\le2k$ at interval endpoints and a strictly positive lower bound on the endpoint radicand.

At $V=\kappa R$, use the bounds
$$
 T_0=M-1+r^2+\kappa(R-1),\qquad
 C_b=M+\kappa R+b_0 T_0,\qquad
 U_*=(1-k)(R-1)+1-r^2-M.
$$
The code uses `t,T` for lower and upper bounds on $T_0$, clipped at zero. The numerator in the rationalization of $[G_b]_+$ at this endpoint is $4A[U_*-b_0T_0]_+$. Its upper bound and the lower bound on $C_b$ give the code integers `rad` at scale $S^2$ and `low` at scale $S$. A lower bound on $F_b^2$ is consequently $(\mathrm{low}^2-\mathrm{rad})/S^2$. If positivity follows separately from $J_b>0$, we may clip a negative lower bound at zero. Divide the upper numerator by the lower bound on $C_b+F_b$ and round up. We choose the **fixed** upper bound $G_*=\mathrm{G}/S$ on the entire box, with `G` the resulting integer. The check requires $G_*\le M_-$.

The integer `boost` divided by $\mathrm{den}\,S$ bounds $M-G_*+b_0x_0$ from below. Check (9) with this lower bound, the upper bound on $r^2$ and the lower bound on $Q$. For $H_*$ use $g=P-2k\ge[P_- - 2k_+]_+$ and the lower bound on $T_0$. In the term $4r^2(E-\kappa R)$, use the upper endpoint of $r^2$ if the lower bound on the difference is negative, and the lower endpoint otherwise. The result is a lower bound on $H_*$ at scale $S^2$ in `offset`.

Bound $H,J_*$ from below and $\alpha_0,\beta_0$ from above and below respectively. For $2rE=4r^2(1-r)$ use its value at the point of $[r_-,r_+]$ closest to $2/3$. The two nonpositive terms in $J_*$ multiply lower bounds on their coefficients by upper bounds on $T_0,W_*$ respectively. In the second call `m2` to the minimum routine, the constant uses $-2G_*(T_0)_+$ and the slope uses $+G_*(P_- - m)$. The code variable `P` is the lower bound on $P$ at scale $S$. Both expressions use the same chosen $G_*$, as required by (11). In the third call the constant uses $4A_-(x_0)_-$ and the slope uses $2A_+\min(0,m-2r_+)$. These bound both terms from below.

For clarity, let $a,b$ in `minimum` be the lower bounds on $a_*,b_*$ at scale $S^2$, and $\alpha,\beta,w_c$ the bounds on $\alpha_0,\beta_0,W_*$ at scale $S$. After clearing positive denominators the three possible minimum tests are
$$
 \begin{array}{ll}
 a>0 & (b\ge0),\\
 a\beta^2+2\alpha\beta b-b^2>0 &
 (b<0,\ \beta>0,\ w_c\beta^2>S(\alpha\beta-b)),\\
 S^2a+2S b w_c+[\beta w_c-\alpha S]_+^2>0 & \text{otherwise}.
 \end{array}
$$
The test therefore excludes an entire $w$ interval. All three calls in (11) must succeed for the same tangent.

### Coverage and conclusion

Each remaining box is split into two closed boxes at the integer midpoint of one coordinate, sharing that midpoint. Among widths above one integer unit the code selects the largest weighted width, with weights $(3,3,1)$ in $(r,h,k)$ order. An unresolved box or exhaustion of the limit of 700,000 visits with a nonempty stack gives an incomplete result.

The [recorded output](out3.json) reports 18,937 visits and 9,469 leaves. The first four leaf counts are $(40,263,10,206)$, for empty order constraints, negative $D_*$ upper bound, negative product upper bound and the exclusion from (8). In the order of tangents above, the other counts are
$$
                      (3472,\ 5055,\ 102,\ 312,\ 9,\ 0).
$$
Every used class has strictly positive minimum integer margin. These signs are dimensionless tests after different denominator clearings, so their magnitudes cannot be compared across tests. The stack reached at most 22 entries and ended empty, with no unresolved box. The counts satisfy $2\cdot9469=18937+1$, as required for the complete binary tree.

Thus the necessary conditions for a gap at least $1/3$ are inconsistent on the whole domain. This proves the theorem.
