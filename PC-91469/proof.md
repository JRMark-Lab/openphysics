# Infinitesimal rigidity of a hanging rope under reversal

## 1. Result

Consider [Physics Commons PC-91469](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91469). Use cumulative mass $s$ measured up from the free tip and let $q(s)=dx/ds$ be length per unit mass. Reversal replaces $q$ by $q^*(s)=q(1-s)$. At the uniform rope $q=1$ put
$$
 j_n=j_{0,n},\qquad c_n=J_1(j_n)^2,\qquad
 M_n(f)=\frac1{c_n}\int_0^1 f(s)J_1(j_n\sqrt{s})^2\,ds .
$$
Here $j_{0,n}$ are the positive zeros of $J_0$ in increasing order.

**Theorem.** Let $f$ be real analytic on a neighborhood of $[0,1]$. If
$$
 M_n(f)=M_n(f^*)=0\qquad(n\ge1),                              \tag{1}
$$
then $f=0$. No bound on the number of oscillations or a prescribed deformation family is needed.

In particular the differential at the uniform rope of the map to both full spectra is injective on all analytic variations. Indeed the mass-coordinate equation and its first variation are
$$
 -((s/q)u')'=\lambda u,\qquad
 \delta\lambda_n=-\lambda_n M_n(\delta q),\qquad \lambda_n=j_n^2/4 .
$$
These follow as in [Zhang and Cui, §1](https://github.com/DelicateNorman/two-hanging-spectra/blob/39e5c228cacd36ef7781bd2c934699d5c0bdab1d/proof.md). The uniform bounded mode is $J_0(j_n\sqrt{s})$, whose squared integral is $c_n$. Differentiate the energy form with coefficient $s/q$, using the same bounded condition at zero and Dirichlet condition at one. Equivalently differentiate the integrated equation, which is regular as a Volterra equation. For $q$ close to one the regular initial value $u(0)=1$ gives
$$
 u(s)=1-\lambda\int_0^s\frac{q(t)}t\int_0^t u(r)\,dr\,dt.
$$
The terms of its iteration are bounded by $(|\lambda|\|q\|_\infty)^k/(k!)^2$. Thus each simple eigenvalue is analytic in analytic parameters by the implicit function theorem.

**Consequences.** A jointly analytic one-parameter isospectral deformation through the uniform rope must be constant. Its first nonzero coefficient in the parameter would satisfy (1). Also the two lists distinguish all nearby points of *any* fixed finite-dimensional analytic family immersed at the uniform rope. In fact finitely many frequencies suffice in that family. Injectivity on its tangent space permits choosing a finite square nonsingular minor, and the inverse function theorem applies. The conclusions apply to analytic families of the original densities as integration and analytic inversion preserve this regularity. These statements do not give a common neighborhood for all families, nor exclude an isolated nonlinear counterexample.

The proof uses the squared Bessel functions and the deformation formula in [Zhang and Cui, §§3, 5](https://github.com/DelicateNorman/two-hanging-spectra/blob/39e5c228cacd36ef7781bd2c934699d5c0bdab1d/proof.md). We first turn the exact linear measurements into ordinary Fourier–Bessel coefficients of a double angular average. This allows continuation from a neighborhood of a half interval. The reflection in (1) then increases the domain in both directions.

## 2. A change of Taylor coefficients

For analytic $f$, form an even function $F$ near $[-1,1]$ by the rule at zero
$$
 F(x)=\sum_{k\ge1}\tau_k f_k x^{2k},\qquad
 f(s)=\sum_{k\ge0}f_k s^k,\qquad
 \tau_k=\left(\frac{k!}{(1/2)_k}\right)^2
                   \frac{k+1}{k(2k+1)} ,                       \tag{2}
$$
with rising factorials. We justify continuation and give the norms needed below. In particular we make no assumption that the Taylor series at zero converges up to one.

Let $d(t)$ be the density of the product of two independent variables on $(0,1)$ each of density $1/(2\sqrt{1-t})$. Let $b(t)$ correspond instead to two variables of density $1/(\pi\sqrt{t(1-t)})$. A change of variable in the product density gives
$$
 d(t)=\frac14\int_0^1\frac{dv}{\sqrt{v(1-v)[t+(1-t)v]}},
 \qquad b(t)=\frac{4d(t)}{\pi^2\sqrt{t}} .
$$
Both densities are decreasing, integrable, and have finite limits at one. Their moments of order $k$ are respectively
$$
 D_k=\left(\frac{k!}{(3/2)_k}\right)^2,\qquad
 B_k=\left(\frac{(1/2)_k}{k!}\right)^2 .
$$
For either density $p$, its moments multiplied by $k$ are the moments of the finite signed measure
$p(1)\delta_1-(tp(t))'\,dt$. Indeed $tp(t)\to0$ at zero and $\int_0^1 t|p'(t)|\,dt<\infty$ by monotonicity and integrability.

Now $\tau_k=(2k+3+1/k)D_k$ for $k\ge1$. Consequently $F(x)$ is the sum of a fixed finite signed measure applied to $f(tx^2)-f(0)$ and the term
$$
 \int_0^1 d(t)\int_0^1 [f(utx^2)-f(0)]\,\frac{du}{u}\,dt .       \tag{3}
$$
The measure has moments $(2k+3)D_k$. This formula is continuous from $C^1[0,1]$ to $C[-1,1]$. It defines a holomorphic function wherever $f$ is holomorphic around the full segment $[0,x^2]$ in the complex plane.

Conversely $\tau_k^{-1}=(2k-1+1/(k+1))B_k$ for $k\ge1$, the moments of a finite signed measure $\sigma$ on $[0,1]$. Here the last term uses the product with an independent uniform variable. The zeroth moment of this measure is zero. Thus
$$
 f(x^2)-f(0)=\int_0^1 F(\sqrt t\,x)\,d\sigma(t).                 \tag{4}
$$
This holds first by Taylor series, then by continuation. The right side kills constants and has operator norm at most $\|\sigma\|_{\rm TV}$ on every horizontal strip centered on the real axis. An even holomorphic function of $x$ on such a strip is a single-valued holomorphic function of $x^2$ there, including at zero.

## 3. The exact angular identity

Write $\mathbb E$ for averages over independent angles $\theta,\varphi$ uniform on $[0,2\pi]$. Set
$$
 H(r)=\mathbb E F((\cos\theta+r\cos\varphi)/2),\qquad
 M_\infty(f)=\int_0^1\frac{f(s)}{2\sqrt{s}}\,ds .
$$
For each $j=j_n$ we claim
$$
 M_n(f)=\frac{j}{J_1(j)}\int_0^1 rJ_0(jr)
       \left[M_\infty(f)+H(1)-H(r)\right]\,dr .                \tag{5}
$$

To prove it put $P_z(s)=J_1(z\sqrt{s})^2$ and $f_z=P_z+2sP_z'$. The Bessel series gives
$$
 P_z(s)=\sum_{k\ge1}(-1)^{k-1}
       \binom{2k}{k-1}\frac{(z^2s/4)^k}{(k!)^2}.
$$
Thus (2) sends $f_z$ to $1-\cos(2zx)$. In this case $H(r)=1-J_0(z)J_0(zr)$ by angular averaging, while $M_\infty(f_z)=J_1(z)^2$ by integration of $(\sqrt s\,P_z)'$.

We record a useful identity at arbitrary $z$,
$$
 M_n(f_z)=J_1(z)^2+\frac{z^2J_0(z)^2}{j^2-z^2}.               \tag{6}
$$
Indeed the Bessel equation gives
$$
 AP_z=-z^2 B P_z,\qquad
 A=s^2\partial_s^3+3s\partial_s^2,\qquad B=s\partial_s+1/2 .
$$
For $u=P_j,v=P_z$, integration of $uAv+vAu$ gives the boundary expression
$$
 [s^2(uv''-u'v'+u''v)+s(uv'+u'v)-uv]_0^1
    =c_n\,[v''(1)+2v'(1)-j^2 v(1)/2].
$$
Here $u(1)=c_n$, $u'(1)=-c_n$, $u''(1)=(2-j^2/2)c_n$. Alternatively the integral equals
$(j^2-z^2)\int_0^1uBv\,ds-j^2c_n v(1)$ by the two differential equations. Equating and using
$2v''(1)+4v'(1)=z^2(J_0(z)^2-J_1(z)^2)$ proves (6). Values at $z=\pm j$ are taken by continuity.

The usual radial Green identity
$$
 \int_0^1 rJ_0(jr)J_0(zr)\,dr
    =\frac{jJ_1(j)J_0(z)}{j^2-z^2}
$$
now gives (5) for $f_z$. Comparing powers of $z$ proves it on positive powers of $s$. For the constant one both sides equal one, since $\int_0^1P_j=c_n$ by the usual Bessel norm identity. Approximate the derivative of a $C^1$ function by polynomials and integrate. Continuity in §2 then proves (5) in particular for every analytic $f$ under consideration.

## 4. Continuation from the half interval

Suppose $M_n(f)=0$ for all $n$. The functions $J_0(j_n r)$ form a complete orthogonal system in $L^2([0,1],r\,dr)$, with norm $|J_1(j_n)|/\sqrt 2$. One can see completeness by restricting the Dirichlet Laplacian of the unit disk to radial functions. Its compact resolvent gives an eigenbasis, and the regular radial solutions are the stated functions. By (5) the bracket vanishes identically. Thus $M_\infty(f)=0$ and $H$ is constant. Its even derivatives at zero imply
$$
 \mathbb E_\theta F^{(2m)}(\cos\theta/2)=0\qquad (m\ge1),        \tag{7}
$$
since $\mathbb E_\varphi(\cos\varphi)^{2m}>0$.

Set
$$
 g(r)=\mathbb E_\theta F(r\cos\theta/2),\qquad
 \Delta_r=\partial_r^2+r^{-1}\partial_r .
$$
Averaging a function of the first Cartesian coordinate over rotations commutes with the planar Laplacian. Hence
$$
 \Delta_r^m g(r)=4^{-m}\mathbb E_\theta F^{(2m)}(r\cos\theta/2).
$$
In particular every iterated Laplacian of $g-g(1)$, including the function itself, vanishes at one. At zero it is regular and even.

Let $D_a$ be the closed complex $a$-neighborhood of $[-1/2,1/2]$, with $a>0$. If $F$ is holomorphic near $D_a$ and bounded there by $K$, expand
$$
 g(r)-g(1)=\sum_n A_n J_0(j_n r).
$$
By integration by parts $m\ge1$ times with the radial Laplacian and (7), followed by Cauchy's derivative bound,
$$
 |A_n|\le \frac{K}{|J_1(j_n)|}\frac{(2m)!}{(2aj_n)^{2m}}.
$$
For $m=0$ use $2K/|J_1(j_n)|$. Taking $2m$ within one of $2aj_n$ and using Stirling's estimate yields an absolute $C$ with
$$
 |A_n|\le C K\sqrt{j_n}\sqrt{1+a j_n}\,e^{-2a j_n}.             \tag{8}
$$
We use $j_n\asymp n$ and $|J_1(j_n)|\asymp j_n^{-1/2}$, immediate from [DLMF 10.21.19](https://dlmf.nist.gov/10.21.E19) and [10.17.3](https://dlmf.nist.gov/10.17.E3). The norm formula above also follows from [DLMF 10.22.37](https://dlmf.nist.gov/10.22.E37).

Consequently $F$ has the continuation
$$
 F(x)=g(1)+\sum_n A_n\cos(2j_n x),\qquad |\operatorname{Im}x|<a . \tag{9}
$$
In fact the series converges absolutely on each closed narrower strip, and averaging its values at $r\cos\theta/2$ gives $g(r)$ on $[0,1]$ by continuity and the expansion above. On even analytic germs at zero this averaging is injective, since each Taylor coefficient is multiplied by a nonzero number. This proves (9) by the identity theorem.

Write
$$
 \mathcal P_R=\{x^2: |\operatorname{Im}x|<R\}
             =\{u+iv:u>v^2/(4R^2)-R^2\}.
$$
By (4), (8) and (9), $f$ continues holomorphically to $\mathcal P_a$, and for $0<R<a$,
$$
 \sup_{\mathcal P_R}|f-f(0)|
 \le C K\sum_n\sqrt{j_n}\sqrt{1+a j_n}\,e^{-2(a-R)j_n}.         \tag{10}
$$
The absence of a constant term in this estimate uses the zero total mass in (4).

## 5. Reversal and a uniform gain in width

Now impose both lists of (1). The initial analytic neighborhoods give some $a>0$ for both versions of $F$ in §4. Hence for some $R>0$ both $f$ and $f^*$ extend boundedly to $\mathcal P_R$. Let
$$
 N_R=\max_{p=f,f^*}\ \sup_{\mathcal P_R}|p-p(0)|.
$$
Put $\mathcal U_R=\mathcal P_R\cup(1-\mathcal P_R)$. The two continuations give a single holomorphic $f$ there, since the two convex parabolic domains overlap in a convex set containing $[0,1]$. For either $p=f,f^*$ we have $|p-p(0)|\le2N_R$ on $\mathcal U_R$ by comparing the endpoint values.

Here is the geometric gain, with $a=1.02R$:
$$
              x\in D_a\quad\Longrightarrow\quad x^2\in\mathcal U_R . \tag{11}
$$
Write $x=u+iv$. Only $|v|\ge R$ needs checking. Then $|u|\le1/2+\sqrt{a^2-R^2}\le1/2+0.202R$. The condition $1-x^2\in\mathcal P_R$ reads
$$
             u^2<R^2+\frac{R^2}{R^2+v^2}.
$$
It follows from $(1/2+0.202R)^2<R^2+1/(1+1.02^2)$ for $R>0$. This proves (11). The whole segment $[0,x^2]$ lies there as well since $D_a$ is convex and contains zero.

Thus (2)–(3) give both rescaled functions holomorphic near $D_a$. For every fixed $R>0$ they are bounded on this compact set. For $R\ge1$ one can take
$$
                         K\le C N_R                               \tag{12}
$$
with an absolute $C$. Indeed $|x|\le1/2+1.02R<2R$. For (3) and $u\ge1/8$ use $2N_R$. For $u<1/8$ the argument satisfies $|utx^2|\le4uR^2$. The disk $|s|<R^2$ is contained in $\mathcal P_R$, so Schwarz's lemma gives $|p(utx^2)-p(0)|\le4uN_R$. This bounds the integral at zero. The finite measure term has the required bound immediately.

Applying (10) with output width $1.01R$ shows $N_{1.01R}<\infty$. The continuations agree at each enlargement by the identity theorem. Iteration therefore gives arbitrarily large $R$ with $N_R<\infty$. At such a width use (10) instead with output width $R$ itself, together with (12):
$$
 N_R \le C N_R\sum_n \sqrt{j_n}\sqrt{1+1.02 R j_n}\,e^{-0.04R j_n}.
$$
The multiplier tends to zero by $j_n\asymp n$. For sufficiently large $R$ we get $N_R=0$. Thus $f$ is constant, and $M_1(f)=0$ eliminates the constant. This proves the theorem.

## 6. Scope

The result allows an analytic variation of arbitrarily small radius of analytic continuation about the real segment. It uses both full linearized lists. One list alone admits the nonzero deformation directions in Zhang and Cui §3. Their finite-mode theorem and [Xie's crossing exclusions](https://github.com/OpenRSI-Foundation/physics-commons/issues/15367) treat different nonlinear restrictions. The differential proved injective here acts in infinite dimension, so the proof gives no inverse function theorem for the full nonlinear spectral map.
