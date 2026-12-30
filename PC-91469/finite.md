# Uniform local uniqueness with finitely many bounded derivatives

## 1. Statement

Consider [Physics Commons PC-91469](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91469). Keep the hypotheses of the problem and the notation of the [linearized proof](proof.md). Write $s$ for cumulative mass, $q=dx/ds$ for length per unit mass, and $f=q-1$.

**Theorem.** There is a finite positive integer $K$ such that for every finite $B>0$ there is $\delta(B)>0$ with the following property. If
$$
 \|f\|_{C^K[0,1]}\le B,\qquad \|f\|_{C[0,1]}<\delta(B)
$$
and both complete spectra agree with the uniform spectra, then $q=1$. Here the $C^K$ norm is the maximum of the derivative suprema from order zero through $K$.

In particular there is a $C^K$ neighborhood of the uniform rope on which the only rope with the two specified spectra is the uniform one. Neither an analytic radius nor a finite family of perturbations is specified. This does not rule out distant counterexamples or sequences tending uniformly to one with unbounded $C^K$ norms. The proof gives existence, without optimizing $K$ or the size of the neighborhood.

We use the exact identity (5) of proof.md and its analytic uniqueness theorem. The additional argument controls arbitrarily high derivatives by continuing a one-dimensional angular average from slightly more than half its interval. In the variable $x=\sqrt s$ the other orientation corresponds to $\psi(x)=\sqrt{1-x^2}$. Crucially $|\psi'|<1$ on this smaller interval. Throughout this proof $x$ denotes this square root, distinct from the physical distance in $q=dx/ds$.

## 2. Real continuation of the angular average

Put $I=(-1,1)$ and $J=(-3/5,3/5)$. Write
$$
 (\mathcal A w)(y)=\mathbb E_\theta w(y+\cos\theta/2),\qquad
                            |y|<1/2
$$
with the normalized angular measure. We need the following elementary continuation property.

**Lemma.** For either fixed parity of $w$ there are linear maps $\mathcal E$ and $\mathcal D$ with
$$
 w=\mathcal E(w|_J)+\mathcal D(\mathcal A w),\quad
 \mathcal E:H^j(J)\to H^j(I)\ (j=0,1),\qquad
 \mathcal D:H^1(-1/2,1/2)\to L^2(I)                           \tag{12}
$$
bounded as indicated, whenever $w\in L^2(I)$ has that parity and the indicated data regularity. Use $H^0=L^2$. The same maps work for all derivative orders with that parity.

**Proof.** Extend $w$ by zero in the following convolution and put
$$
 k(t)=\frac{\mathbf 1_{0<t<1}}{\pi\sqrt{t(1-t)}}.
$$
Then $(k*w)(x)=(\mathcal A w)(x-1/2)$ for $0<x<1$. Take an even smooth cutoff $\chi$ equal to one for $|x|\le0.55$ and supported in $J$. Let $w_0=\chi w$, and split $w-w_0$ into $w_+$ and $w_-$ on the positive and negative half-lines respectively. For $0.52<x<1$ the convolution with $w_-$ vanishes. In this range the convolution with $w_+$ uses only $0\le t\le0.45$. Replace its kernel by $k_+(t)$ equal to $k(t)$ there and smoothly cut to zero by $t=0.49$, with support in $t\ge0$.

Take a fixed smooth compactly supported $\alpha$ vanishing on $x\le0.52$ and equal to one on $[0.54,1]$. Let $d$ be an $H^1$ extension to the line of $(\mathcal A w)(x-1/2)$ on $(0,1)$, by a bounded linear extension, for instance reflection and cutoff. Then on $x<1$ we have
$$
             k_+*w_+=\alpha(d-k*w_0).                          \tag{13}
$$
In the transition interval the right side is zero because $w_+$ is supported in $[0.55,1]$.

Let $l(t)$ be $t_+^{-1/2}$ with a smooth cutoff equal to one on $[0,1]$ and zero for $t\ge2$, using zero on $t<0$. In distributions $(l*k_+)'=\delta_0+h$, with $h$ supported on $[0,\infty)$ and smooth from the right on $[0,1]$. Indeed the substitution $t=xu$ in the convolution for $x>0$ reduces it to the integral of smooth factors against $du/(\pi\sqrt{u(1-u)})$, giving right limit one and bounded derivatives. Differentiate after convolving (13) with $l$. On $(0,1)$ the result is
$$
 w_+(x)+\int_0^x h(x-t) w_+(t)\,dt
                =\partial_x[l*(\alpha(d-k*w_0))](x).
$$
The Volterra inverse is bounded on $L^2$ by the iterated kernel bound $\|h\|_\infty^j/j!$ in operator norm on the unit interval. It is bounded on $H^1$ as well, since the integral term sends $L^2$ to $H^1$ by differentiation. It is causal, so the reconstructed positive part vanishes near zero even on arbitrary input data.

For the required bounds observe $|\widehat l(\xi)|+|\widehat k(\xi)|\le C(1+|\xi|)^{-1/2}$. At each singular endpoint split at distance $1/|\xi|$ and integrate by parts once on the remaining part. Smooth cutoff multiplication is bounded on fixed Sobolev spaces, also directly by convolution with a rapidly decreasing Fourier transform. Thus $w_0\mapsto\partial_x[l*(\alpha(k*w_0))]$ is bounded on $H^j(\mathbb R)$ for $j=0,1$. The term from $d$ belongs to $L^2$ with norm controlled by the data $H^1$ norm. Reconstruct $w_-$ by parity and add $w_0$. This proves (12).

## 3. Derivatives in the two orientations

Write
$$
 u(x)=f(x^2),\qquad v(x)=f(1-x^2),\qquad x\in I .
$$
For either orientation denote the corresponding even transform (2) of proof.md by $F$, and use $u$ as the generic input, with $v$ denoting the other one. For any integer $m\ge1$,
$$
                  F^{(m)}=T_m u^{(m)},\qquad
                  u^{(m)}=S_m F^{(m)} .                        \tag{14}
$$
The operators are bounded uniformly in $m$ on $H^j(I)$ and $H^j(J)$ for $j=0,1$. To see this, differentiate (2)–(4) in their integral form. Every contraction $u(\sqrt t x)$ acquires a multiplier $t^{m/2}$, while the $L^2$ norm costs at most $t^{-1/4}$. The same bound holds for $H^1$ since one more derivative improves the factor. In the double integral (3) the extra integration variable contributes at worst $\int_0^1 t^{1/2-1/4}dt/t<\infty$. All constant terms disappear. The identities extend to weak derivatives by approximation. In particular (14) also holds for even Sobolev inputs of order at least three, by smooth even approximation and the integral formulas. The zero-order transform is continuous on $C^1$ even inputs by (3) with the argument $\sqrt t x$, since even a first-order difference suffices for convergence there.

By differentiating the average and applying (12) to $F^{(m)}$,
$$
 u^{(m)}
  =S_m\mathcal E T_m(u^{(m)}|_J)
      +S_m\mathcal D\big((\mathcal A F)^{(m)}\big) .             \tag{15}
$$
For weak derivatives, the commutation with the average on the open interval follows first on compact subintervals by differentiation of translations and then on the whole interval by convolution boundedness. The map $L_m=S_m\mathcal E T_m$ from $J$ to $I$ has norm bounded by a fixed constant on both $H^0$ and $H^1$.

On $J$, $u=v\circ\psi$ with $\psi(x)=\sqrt{1-x^2}$, so
$$
 u^{(m)}|_J=P_m v^{(m)}+b_m(v),\qquad
 P_m h=(\psi')^m h\circ\psi ,
$$
where $b_m$ uses derivatives through order $m-1$. The maximum of $|\psi'|$ on $\bar J$ is $3/4$. For $m\ge2$,
$$
 \|P_m\|_{L^2\to L^2}\le\sqrt2(3/4)^{m-1/2},\qquad
 \|P_m\|_{H^1\to H^1}\le C (m+1)(3/4)^{m-3/2}.
$$
Change variables on the two halves of $J$ for the first inequality, using one power of $|\psi'|$ in the Jacobian. For the second, differentiate and apply the first estimate with powers $m-1$ and $m+1$. Also for each fixed $m$, $b_m$ maps $H^m(I)$ boundedly to $H^1(J)$. Indeed $h\mapsto h\circ\psi$ is bounded on $H^1$, using the one-dimensional sup bound and one factor of $\psi'$ after differentiation. These estimates justify the composition formula by smooth approximation even at the zero of $\psi'$.

Choose a fixed integer $m_0\ge4$ so large that $\|L_mP_m\|\le1/2$ on both indicated spaces for every $m\ge m_0$. Applying (15) in both orientations therefore gives a system with a contraction in its highest derivatives.

## 4. The joint linear kernel becomes analytic

Suppose $u,v\in H^{m_0}(I)$ arise from a common $f$ and satisfy (1) of proof.md, in the sense that $M_n(f)=M_n(f^*)=0$ for all $n$. Such $f$ is at least $C^1$ on $[0,1]$. Near zero recover it from $v(\sqrt{1-s})$, and elsewhere use $u(\sqrt s)$. The angular identity (5) and completeness give constant $H$ in both orientations. Thus $\mathcal A F$ is constant. Indeed if $P(r)=H(r)$ and $G(y)=(\mathcal A F)(y)$, the inverse of the second average is
$$
            G(y)=(1+y\partial_y)
              \int_0^1 P(2y\sqrt t)\,\frac{dt}{2\sqrt{1-t}} .   \tag{16}
$$
For even polynomials $G$ this follows since on degree $2k$ the two integral moments multiply to
$(1/2)_k/(3/2)_k=1/(2k+1)$. It extends by $C^1$ approximation by even polynomials.

Consequently the last term in (15) vanishes. If $u,v\in H^m(I)$ for $m\ge m_0$, their two derivatives of order $m$ solve the coupled fixed point equations with off-diagonal maps $L_mP_m$ and inhomogeneous terms $L_m b_m(v)$ and $L_m b_m(u)$. The latter lie in $H^1$. The Neumann series converges in $H^1$ and gives the unique $L^2$ solution by contraction on both spaces. Hence $u,v\in H^{m+1}(I)$, and iteration proves smoothness.

To prove analyticity put $B_m=\max(\|u^{(m)}\|_{H^1},\|v^{(m)}\|_{H^1})/m!$. Fix $3/4<\gamma<1$. For sufficiently small $d>0$, $\psi$ is holomorphic and $|\psi'|\le\gamma$ throughout a complex $3d$-neighborhood of $\bar J$. The composition formula is
$$
 \frac{u^{(m)}(x)}{m!}
  =\sum_{j=1}^m
      \left([z^m](\psi(x+z)-\psi(x))^j\right)
         \frac{v^{(j)}(\psi(x))}{j!},\qquad x\in J .
$$
Only finite Taylor polynomials of $v$ are needed for this identity. The coefficient function has $C^1(\bar J)$ norm at most $C_d d^{-m}(\gamma d)^j$ by Cauchy's estimates with $|z|=d$ and a second circle of radius $d$ for the $x$ derivative. Since composition by $\psi$ is bounded on $H^1$, (15) gives
$$
                   d^m B_m\le C_d\sum_{j=1}^m \gamma^j d^j B_j .
$$
Absorb the last term for sufficiently large $m$. The sequence $d^m B_m$ is bounded, for example by iterating the resulting estimate on the partial sums with factors $1+2C_d\gamma^m$ whose product converges. The Sobolev sup bound therefore gives uniform factorial derivative bounds. Taylor's formula gives real analyticity up to and across both endpoints. Recover $f$ by the two nonsingular formulas at the start of this section. The analytic theorem of proof.md now yields $f=0$.

## 5. Exact spectra give a small angular error

Let $m=m_0$ as chosen in §3. We may take $K=22(m+3)$. Constants below can depend on $B,m$. Put $\epsilon=\|f\|_\infty$ with $0<\epsilon<1/2$. For either $p=f,f^*$, consider the integral operator with kernel
$$
            K_a(s,t)=\int_{\max(s,t)}^1 a(y)\,\frac{dy}{y}.
$$
For $a=1+p$ this is the compact inverse of the displacement operator, by integrating the flux from zero and the displacement from one. Its kernel is bounded in absolute value by a multiple of the square-integrable uniform kernel. Conversely its eigenfunctions at nonzero eigenvalues are bounded at zero by the integral formula and satisfy the differential equation and the supported boundary condition. Thus $K_{1+p}=K_1+K_p$ has the same eigenvalues $\mu_n=4/j_n^2$ as $K_1$. Moreover $\|K_p\|\le C\epsilon$. For $e_n(s)=J_0(j_n\sqrt s)/\sqrt{c_n}$,
$$
                  (e_n,K_p e_n)=\mu_n M_n(p),
$$
by $\int_0^y J_0(j_n\sqrt{s})\,ds=2\sqrt y J_1(j_n\sqrt y)/j_n$.

The gap from $\mu_n$ to the rest of the spectrum of $K_1$ is at least $c n^{-3}$ by the zero asymptotics in proof.md. Project a normalized eigenvector of $K_{1+p}$ at $\mu_n$ onto $e_n^\perp$. Its perpendicular norm is at most $C n^3\epsilon$. If this bound is at most $1/2$, projecting onto $e_n$ gives $|(e_n,K_p e_n)|\le C' n^3\epsilon^2$. Otherwise the same bound follows directly from $\|K_p\|\le C\epsilon$ on increasing the constant. Since $|M_n(p)|\le\epsilon$, we obtain
$$
                  |M_n(p)|\le C\min(\epsilon,n^5\epsilon^2).
$$
Write $W(r)=M_\infty(p)+H(1)-H(r)$ with the appropriate angular transform of $p$. Parseval and (5) in proof.md now give
$$
 \int_0^1 r|W(r)|^2\,dr
   =2\sum_{n\ge1}|M_n(p)|^2/j_n^2\le C\epsilon^{11/5},           \tag{17}
$$
splitting at $n=\lceil\epsilon^{-1/5}\rceil$.

The input $C^K$ bound gives a uniform $C^K$ bound for $W$ on $[-1,1]$ by (2)–(3) and the angular integral. On each interval of length $l\le1$ in $[0,1]$, rescale to $[0,1]$ and subtract a Taylor polynomial of degree $K-1$. The rescaled weighted norm of $W$ is at most $C l^{-1}\epsilon^{11/10}$ since the original coordinate is at least $l$ times the rescaled coordinate. The rescaled Taylor remainder and its derivatives through order $m+2$ are $O(l^K)$. Finite-dimensional equivalence of norms on the polynomials, followed by undoing the scaling, gives
$$
       \|W\|_{C^{m+2}[-1,1]}
       \le C\left(l^{-m-3}\epsilon^{11/10}+l^{K-m-2}\right)
       =o(\epsilon)
$$
on choosing $l=\epsilon^{1/(20(m+3))}$ and using evenness. Applying (16) to $W$ instead of $H$ only changes sign and adds a constant to the output. It follows that
$$
               \|(\mathcal A F)^{(m)}\|_{H^1(-1/2,1/2)}
                              =o(\epsilon) .                    \tag{18}
$$

## 6. Compactness at finite order

If the theorem fails for this $K$ and some $B$, take nonconstant counterexamples with $\epsilon\to0$. Divide $u,v$ by
$$
                   N=\max(\|u\|_{H^m(I)},\|v\|_{H^m(I)}) .
$$
Then $\epsilon\le C N$. A subsequence of the normalized pair converges weakly in $H^m$ and strongly in $H^{m-1}$. In particular it converges uniformly, giving a common limiting profile in the two coordinates. The measurement bound for each fixed $n$ implies the limit satisfies both linear lists (1). By §4 it vanishes.

In (15) for the normalized pair, the data term tends to zero in $L^2$ by (18). The terms $b_m$ also tend to zero in $L^2$. To justify the highest derivative occurring in them, the normalized derivatives of order $m-1$ converge uniformly to zero by the compact embedding of $H^1(I)$ in $C(\bar I)$ and the strong lower-norm convergence. The two terms with the derivatives of order $m$ have combined operator norm at most $1/2$ in the maximum of the two $L^2$ norms. Absorption therefore forces these derivatives to tend to zero strongly as well, contradicting the normalization. This proves the theorem.
