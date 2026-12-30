# Analytic force law and a common terminal interval for the split-circle film

## 1. Results

Use the equilibrium graph and the half-height $H>0$ of [PC-91463](https://github.com/OpenRSI-Foundation/physics-commons/issues/14279). In the unit disk the graph has heights $H$ and $-H$ on the open upper and lower semicircles. With tension one put
$$
 F(H)=\int_{-1}^1\frac{u_y(x,0)}{\sqrt{1+|\nabla u(x,0)|^2}}\,dx,\qquad
 D=2-F,\qquad R_s(H)=D(H+s)/D(H).
$$
The following results build on [Zhang and Cui, §§1–6](https://github.com/DelicateNorman/split-circle-film/blob/97bdae05e9227d4c3df16a3caca5068554296b7a/proof.md).

**Theorem.** $F$ is real analytic on $(0,\infty)$. The parameter $p=\exp(-2\pi H/F(H))$ is a real analytic coordinate on this interval, decreasing from one to zero. As a function of $p$ the force extends real analytically across $p=0$. In particular for some $C>0$,
$$
 (\log D)''(H)=-\tfrac12\pi^3 C H e^{-\pi H}+O(e^{-\pi H})
                  \qquad (H\to\infty).                             \tag{1}
$$
There is a single finite $H_0$ such that $R_s'(H)<0$ for **every** $s>0$ and $H\ge H_0$. For each fixed $s>0$ the ratio has only finitely many critical points, all isolated.

The previous terminal estimate allowed the starting height to depend on $s$ as $s\downarrow0$. Its control of the first logarithmic derivative alone does not justify differentiating the error term. We obtain analyticity by solving for the parametrization of the upper semicircle. The original uniqueness of the peak at intermediate heights remains open here.

## 2. Coordinates and a uniform boundary estimate

We use the following conclusions of Zhang and Cui, §§1–4. Write $P=\nabla u/\sqrt{1+|\nabla u|^2}$. The stream function with $dv=P_y\,dx-P_x\,dy$ and $v(-1,0)=0$ gives conformal coordinates $(v,z)=(v,u)$ in the rectangle $(0,F)\times(-H,H)$. The horizontal coordinates $X,Y$ of the surface are harmonic there. The vertical sides have values $(-1,0),(1,0)$, and on $z=0$ one has $X_z=Y=0$, $X_v=\sqrt{1+Y_z^2}$. On the upper arc write
$$
 \gamma(\alpha)=(-\cos\alpha,\sin\alpha),\qquad
 V_H(\alpha)=v(\gamma(\alpha)),\qquad 0\le\alpha\le\pi .
$$
The measure $dV_H$ is the outward normal flux of $P$, has total mass $F(H)$, increases with $H$ and is bounded above by $d\alpha$. The force is strictly increasing, locally Lipschitz, tends to two at infinity and satisfies $F(H)\sim(4/\pi)H\log(1/H)$ at zero.

We need also the reverse measure bound
$$
          dV_H\ \ge a\,d\alpha\qquad(H\ge H_*>0),                  \tag{2}
$$
for some $a>0$ depending on $H_*$. In the upper half-disk $w_H=H-u_H$ is positive and increases with $H$. On the closed upper semicircle of radius $1/2$ its lower bound at $H_*$ is strictly positive, including the two points of the diameter. The radial minimal graph
$$
 g(r)=a\{\operatorname{arcosh}(1/a)-\operatorname{arcosh}(r/a)\},
 \qquad 1/2\le r\le1,
$$
tends uniformly to zero with $a\downarrow0$. Choose $a<1/2$ small enough that $g$ is below the indicated lower bound and below $H_*$. Comparison in the half-annulus gives $w_H\ge g$, with both zero on the open outer arc. Their outward normal fluxes are ordered there, with the flux of $w_H$ at most that of $g$, which is $-a$. To see the order weakly put $Z=T(\nabla w_H)-T(\nabla g)$, $T(\xi)=\xi/\sqrt{1+|\xi|^2}$. Test $\operatorname{div}Z=0$ with $\phi\min(1,(w_H-g-\epsilon)_+/\epsilon)$ for any nonnegative smooth $\phi$ supported near the open outer arc away from other boundary pieces. The term differentiating the cutoff is nonnegative by monotonicity. Strict interior comparison and bounded convergence give $\int Z\cdot\nabla\phi\le0$, the asserted flux inequality by §3 of Zhang and Cui. Since $P=-T(\nabla w_H)$ this proves (2). No endpoint atoms occur.

It follows that $t=V_H(\alpha)/F(H)$ has a bi-Lipschitz inverse $\alpha=\alpha_H(t)$ on $[0,1]$, uniformly for $H\ge H_*$. This gives the actual top trace $\gamma(\alpha_H)$, by continuity of $v$ and uniqueness on the arc. The symmetry is $\alpha_H(1-t)=\pi-\alpha_H(t)$. The flux ordering implies
$$
                  \|V_K-V_H\|_\infty\le |F(K)-F(H)|.
$$
Consequently $\alpha_H$ is continuous in uniform norm at each positive $H$ and has a uniform limit $\alpha_\infty$ at infinity. The limit has the same endpoint values, symmetry and bi-Lipschitz bounds.

## 3. An equation on the upper edge

Normalize $t=v/F$ and $\tau=(H-z)/F$. The upper half becomes $(0,1)\times(0,l)$ with $l=H/F$, $p=e^{-2\pi l}$. The top has $\tau=0$. Put $b(t)=2t-1$. The function $X-b$ has zero sides and bottom Neumann data, and $Y$ has zero sides and zero bottom data. The two top Dirichlet-to-Neumann operators (outward derivative $-\partial_\tau$) act on $\sin(j\pi t)$ by
$$
 T_p^-:\ j\pi\frac{1-p^j}{1+p^j},\qquad
 T_p^+:\ j\pi\frac{1+p^j}{1-p^j},\qquad j\ge1.                    \tag{3}
$$
Indeed the harmonic extensions have respective factors $\cosh(j\pi(l-\tau))/\cosh(j\pi l)$ and $\sinh(j\pi(l-\tau))/\sinh(j\pi l)$. At $p=0$ use the half-strip and the decaying factors $e^{-j\pi\tau}$. Write $T_p=\operatorname{diag}(T_p^-,T_p^+)$ and $T_0^-=T_0^+=T$. These operators are analytic from $H^1_0(0,1)$ to $L^2(0,1)$ as functions of $p$ on $|p|<1$, with the vector version understood componentwise. The differences from the $p=0$ operators are compact there, since their multipliers decay exponentially on compact parameter disks.

Conformality gives the scalar equation
$$
 \mathcal E(\alpha,p)
  :=\gamma'(\alpha)\cdot
          T_p\{\gamma(\alpha)-(b,0)\}=0 .                          \tag{4}
$$
In fact the top tangential and normal derivatives of the horizontal coordinates have zero dot product because the height is constant along the top. Both derivatives converge to their traces in $L^2$ by the sine expansions with $H^1$ boundary data. The tangential trace is $\alpha_H'\gamma'(\alpha_H)$ and $\alpha_H'\ge F>0$ almost everywhere. This proves (4) at every finite $H$. Uniform convergence and boundedness in $H^1$ imply weak $H^1$ convergence at infinity. Passing weakly in (4) gives it also at $(\alpha_\infty,0)$.

Let $\mathcal V$ consist of real $H^1_0$ functions antisymmetric under $t\mapsto1-t$, and $\mathcal W$ of antisymmetric $L^2$ functions. On $\alpha\in \pi t+\mathcal V$ equation (4) takes values in $\mathcal W$ and is real analytic by (3) and the Banach algebra property of $H^1(0,1)$.

## 4. Invertibility, including at infinite height

Fix one of the solutions just obtained, finite or infinite. Write $\gamma=\gamma(\alpha)$, $e=\gamma'(\alpha)$,
$$
           T_p(\gamma-(b,0))=\rho\gamma,\qquad \rho\in L^2 .
$$
This is possible by (4) and $|\gamma|=1$. The angle derivative of (4) is
$$
                  \mathcal L h=e\cdot T_p(eh)-\rho h.              \tag{5}
$$
It is a compact perturbation of $T\colon \mathcal V\to\mathcal W$, an isomorphism by the sine basis. Indeed multiplication by $\rho$ is compact from $H^1$ to $L^2$ by compact embedding in continuous functions. For any coefficient $a\in H^1$ the commutator $[T,a]$ is compact from $H^1_0$ to $L^2$. Approximate $a$ in $H^1$ by finite cosine sums using the even periodic extension. Each such commutator is bounded on $L^2$ by the finite frequency shifts and the bounded differences of the symbol $j\pi$ under these shifts. The approximation converges in operator norm from $H^1_0$ to $L^2$ by multiplication estimates. Using $|e|^2=1$ and (3) proves the compact perturbation assertion. Thus it suffices to rule out a kernel.

For $h\in\mathcal V$ extend $e_1h$ and $e_2h$ harmonically with the side and bottom conditions of $X-b$ and $Y$, respectively. Denote these extensions by $U_1,U_2$. On the half-strip take the decaying extensions. The quadratic form of (5) is
$$
 \langle h,\mathcal Lh\rangle
       =\sum_{i=1}^2\left(\int |\nabla U_i|^2
                        -\int_{\tau=0}\rho U_i^2\right).           \tag{6}
$$
We prove both terms nonnegative and the first strictly positive for nonzero $h$.

For the second term use the positive harmonic function $g=Y$ on the rectangle. It has $\partial_\nu g=\rho g$ on the top. For the first term use only the left half $0<t<1/2$. There $U_1$ vanishes at both sides by antisymmetry. Use $g=-X$ on that half, again positive harmonic with $\partial_\nu g=\rho g$ on the top. Positivity follows in both cases from the boundary values and the maximum principle, reflecting across a Neumann bottom if needed. At infinity $Y$ decays to zero and $X$ tends uniformly to $b$. The top values of $g$ are positive almost everywhere on the respective intervals. The integral for $U_1$ on the entire rectangle is twice its value on the left by symmetry, including symmetry of $\rho$.

Here is the ground-state inequality used in each case. With $U=U_i$ test harmonicity of $g$ against $U^2/(g+\epsilon)$, $\epsilon>0$. The side terms vanish, and the bottom has either $U=0$ or $\partial_\nu g=0$. This gives
$$
 \int|\nabla U|^2-\int_{\tau=0}\rho\frac{g}{g+\epsilon}U^2
                  =\int\left|\nabla U-\frac{U\nabla g}{g+\epsilon}\right|^2 .
$$
The test is bounded and of finite energy on bounded rectangles, by the bounded harmonic extensions and their $H^1$ data. The top identity holds weakly by the $L^2$ normal traces. On the infinite strip truncate first and send the bottom to infinity, using exponential decay of $U$ and bounded derivatives of $g$ there. Dominated convergence on top and Fatou's lemma inside give nonnegativity and force $\nabla(U/g)=0$ in the interior in case of equality. On the left half $-X$ is one at $t=0$ while $U_1$ vanishes there. Equality thus requires $U_1=0$, hence $h=0$ since $e_1=\sin\alpha>0$ in the open interval. This proves invertibility.

## 5. Selecting the analytic branch

The analytic implicit function theorem gives a local analytic angle as a function of $p$, including near zero. To identify it with the physical solution we must verify strong $H^1$ continuity. For any sequence of heights tending to the chosen height (including infinity) put $h_k=\alpha_{H_k}-\alpha$. Then $\|h_k\|_\infty\to0$ and $\|h_k\|_{H^1}$ stays bounded by §2. Taylor expansion gives
$$
 \|\gamma(\alpha+h_k)-\gamma(\alpha)-e h_k\|_{H^1}\to0 ,
$$
since the derivative of the remainder is bounded by a constant times $|h_k|^2|\alpha'|+|h_k||h_k'|$. In the difference of (4) at the two angles the operator change tends to zero in norm, and the change in the leading factor tends to zero uniformly against a bounded $L^2$ vector. Thus $e\cdot T_p(e h_k)\to0$ in $L^2$. Also $\rho h_k\to0$, giving $\mathcal L h_k\to0$. Invertibility proves strong continuity. The physical solutions therefore use the implicit branch.

For this branch let $b_j(p)$ be the sine coefficients of $\sin\alpha(t,p)$, with convention $2\int_0^1\sin\alpha(t,p)\sin(j\pi t)\,dt$. Only odd indices occur. Set
$$
 Z(t,p)=2\pi\sum_{k\ge0}\frac{(2k+1)b_{2k+1}(p)p^k}{1-p^{2k+1}}
                          \sin((2k+1)\pi t).
$$
This is analytic in $p$ with values in continuous functions near every parameter under consideration, by locally uniform convergence. The middle derivative from (3) gives $F Y_z=\sqrt p\,Z$ at $z=0$. Integrating $X_v=\sqrt{1+Y_z^2}$ on the diameter gives
$$
                        \int_0^1\sqrt{F^2+p Z(t,p)^2}\,dt=2 .      \tag{7}
$$
The left side has strictly positive $F$ derivative for fixed $p\ge0$ and $F>0$. This proves real analyticity of $F=\mathcal F(p)$ locally at all the indicated parameters. At zero $\mathcal F(0)=2$ and
$$
          2-\mathcal F(p)=Cp+O(p^2),\qquad
          C=\pi^2 b_1(0)^2/2>0 .                                 \tag{8}
$$

For finite height set $\mathcal H(p)=-\mathcal F(p)\log p/(2\pi)$. Then $\mathcal H(p(H))=H$ locally. The function $p(H)$ is locally Lipschitz by the prior force bound in §2. If $\mathcal H'$ vanished at a physical parameter, the preceding identity would give $\Delta H=o(|\Delta H|)$, impossible. Thus $p(H)$ is analytic with nonzero derivative, as is the local inverse. The limits at zero and infinity in §2 give its direction and range. Consequently $F(H)$ is real analytic throughout $(0,\infty)$.

## 6. Consequences for the deficit

Use $x=e^{-\pi H}$ and $y=H x$. By (8), $d_0(p)=(2-\mathcal F(p))/p$ is analytic near zero with $d_0(0)=C$. The actual $u=p/x$ tends to one since $p\le x$ and $D=O(p)$. It satisfies
$$
             u=\exp\!\left(-\pi y\,
                    \frac{u\,d_0(xu)}{2-xu\,d_0(xu)}\right).
$$
The implicit function theorem at $(x,y,u)=(0,0,1)$ gives $u$ analytic in $(x,y)$. Therefore
$$
     \log D=\log C-\pi H-\frac{\pi C}{2}y+O(x)+O((|x|+|y|)^2).
$$
Here the $O(x)$ term can be taken linear in $x$, and the remaining error is a convergent power series of total degree at least two. Two $H$ derivatives preserve the order of the latter along the given curve, since $x'=-\pi x$, $y'=x-\pi y$. This proves (1). In particular $(\log D)'$ is strictly decreasing on a common terminal interval, so $(\log R_s)'(H)=(\log D)'(H+s)-(\log D)'(H)<0$ there for all $s>0$.

For fixed $s$, the small-height bound $F'(H)\to+\infty$ at differentiability points from Zhang and Cui §2, now valid at every positive height tending to zero, gives $R_s'>0$ near zero. All critical points lie in a compact subinterval of $(0,\infty)$. Analyticity and the strict tail sign prove finiteness and isolation. Neither monotonicity of the logarithmic rate throughout the intermediate interval nor a unique maximum is asserted.
