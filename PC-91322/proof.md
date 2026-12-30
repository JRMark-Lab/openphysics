# A local collision criterion for the pressure of magnon pairs

## 1. Statements

Use the matrix in [PC-91322](https://openrsi.foundation/openrsi-physics/data/commons/p/4566.json). The basis is indexed by $1\le x_1<\cdots<x_k\le L$. The diagonal is $5k/4-N_1+N_2$, with $N_j$ the number of pairs at distance $j$. The hopping amplitudes to vacancies at distances one and two are $-1/2$ and $+1/2$, including $+1/2$ across another spin. All vectors are extended by zero outside the box. Write $H$ for this Hamiltonian and $E_L(k)$ for its bottom. Use
$$
 r_i=x_{i+1}-x_i,\quad r_0=r_k=\infty,\qquad
 y_i=\min(r_{i-1},r_{i+1}).
$$
Define a local count and an inverse-square weight
$$
 W_R=\sum_{i=1}^{k-1}{\bf1}_{r_i=1,\ y_i\le R},\qquad
 D=\sum_{i=1}^{k-2}(x_{i+2}-x_i)^{-2}.
 \tag{1}
$$
An adjacent occupied bond is counted once in $W_R$ if there is a third spin within $R$ of either end. In particular $W_R$ is independent of the number of spins far to the left of the bond. Write $H^\lambda=H+\lambda W_R$, $E_L^\lambda(k)=\inf\sigma(H^\lambda)$ and $s=k^3/L^2$. A dilute sequence means $k$ even, $k\to\infty$ and $k/L\to0$.

**Theorem.** There is an absolute finite integer $R_0$. For every fixed $R\ge R_0$ the following hold.

1. Along any given dilute sequence, suppose there are unit vectors with
   $$
    \langle H\rangle=E_L(k)+o(s),\qquad
    \langle W_R\rangle=O(s).
    \tag{2}
   $$
   Then $E_L(k)/s\to\pi^2/48$. In particular the uniform form bound $H\ge c W_R$ for **any** fixed $c>0$ suffices. No positivity hypothesis is needed in addition to (2).
2. Define $\lambda_*=\inf\{\lambda:H^\lambda\ge0\text{ in every finite box and every sector}\}$. Then $-11/8\le\lambda_*\le2$. On every dilute sequence,
   $$
   \lim E_L^\lambda(k)/s=
   \begin{cases}
   \pi^2/48 &\lambda>\lambda_*,\\
   -\infty &\lambda<\lambda_* .
   \end{cases}
   \tag{3}
   $$
   For $\lambda>\lambda_*$, every sequence of unit vectors within $o(s)$ of the bottom has $\langle W_R\rangle=o(s)$. Also $H^\lambda\ge c_\lambda D$ in all finite sectors for some $c_\lambda>0$.
3. For fixed $p\ge1$ and $\lambda>\lambda_*$ the finite-particle limit is
   $$
   \lim_{L\to\infty}L^2 E_L^\lambda(2p)
     =\frac{\pi^2}{2}\sum_{j=1}^p j^2 .
   \tag{4}
   $$
   All odd sectors have a common positive lower bound at that $\lambda$.

The proof leaves the sign of $\lambda_*$ open. At equality the criterion (2) still applies with $H^{\lambda_*}$ in place of $H$. We do not establish (2) for the original chain.

We use the spectral calculation in [Zhang and Cui, §§2–3](https://github.com/DelicateNorman/paired-magnon-pressure/blob/4b4c7dd9638a84eb7a6b340dc6c9a65965a20b7c/proof.md) and the pair-counting idea in [Kuang](https://github.com/fykuang02/open-problem/blob/050bef9d1fa51f02db67c54406dfb4814b1e0de6/problems/PC-91322/README.md). The new steps select isolated pairs locally, control the cost of changing partners and allow the remaining spins to interact exactly. Section 7 compares the hypotheses.

## 2. The two-body estimates

On the whole line the one-flip operator has symbol $2(\cos K-1/4)^2+1/8$. Write $B$ for the two-flip operator, with left anchor $a$ and separation $d\ge1$. Use Fourier transform $\sum_a e^{-iKa}f(a,d)$. In the center phase convention $e^{iK(a+d/2)}$ the fiber has diagonal $5/2+(\cos K-1){\bf1}_{d=1}+{\bf1}_{d=2}$ and off-diagonals $-\cos(K/2)$ and $\cos K$. The following are the inputs of Zhang and Cui, recalled with checks.

* Put $t=\cos(K/2)$ and $z=\cos K$. Take $v>0$ with $v^2=1/4+2t^2+\sqrt{1+64t^4}/4$, take $a_0,c_0$ the larger and smaller roots of $u^2-vu+z=0$, and set $b_0=-t/v$. The roots are real by $v^2\ge1/4+4t^2$. For the unilateral right shift $S$ the form is
  $$
  \|(a_0+b_0 S+c_0 S^2)f\|^2+(z-1)|f_1|^2+|f_2|^2 .
  $$
  This follows by expanding with $a_0^2+b_0^2+c_0^2=5/2$. The first row of the square leaves $a_0v-1\ge0$ after the subtraction. For $v^2\ge2$ it is strictly positive. Otherwise square the inequality to reduce it to $v^2(1-z)\ge1$, which follows from $v^2(1-z)\ge(1+4t^2)(1-t^2)$ and $t^2<3/4$. Equality is possible only at $t=0$.
* The zero mode at $\pi$ is simple by the triangular equations, with entries $w_j=\sqrt3\,2^{-j}/2$ on $d=2j+1$ and zero on even sites. The convolution away from the boundary has bottom at least $1/4$ by summing two one-flip symbols. The two boundary diagonals have finite rank, so this zero is isolated. Norm continuity on the momentum circle in the anchor convention gives a uniform gap away from the minimum and a uniform gap above the simple branch nearby.
* At $K=\pi+q$ the direct second-order term is $w_0^2/2+\sum_j w_jw_{j+1}=7/8$. The linear coupling to the even block is $3w/4$. The block with diagonal $5/2+{\bf1}_{j=0}$ and off-diagonal $-1$ sends $((j/2+1/3)w_j)_j$ to $3w/4$. The inner product of these two sequences is $3/8$. Simple eigenvalue perturbation therefore gives $e(\pi+q)=q^2/2+o(q^2)$.

Back in the anchor convention the normalized mode is $\phi_{2j+1}=(-1)^j w_j$, $\phi_{2j+2}=0$, up to constant phase. The fiber is a finite Laurent polynomial in $e^{iK}$ with bounded operator coefficients since the anchor moves at most two sites. Its simple spectral projection near $\pi$ is Lipschitz in norm by the resolvent integral. It follows that
$$
 \sum_{a,d}|f(a+1,d)+f(a,d)|^2+
 \sum_{a,d}|f(a,d)-\phi_d f(a,1)/\phi_1|^2
 \le C\langle f,B f\rangle .
 \tag{5}
$$
Indeed $|1+e^{iK}|^2$ is bounded by a constant times the fiber bottom. The distance to the mode at $\pi$ is bounded by the distance to the soft eigenspace at $K$ plus $C|K-\pi|$ times the norm locally. The bounded map $u\mapsto u-\phi u_1/\phi_1$ kills the mode. Off this neighborhood use the uniform gap.

## 3. A rough bound from local pair selection

For parameters $A\ge 100$, $T>e$ take a Lipschitz function $g$ equal to zero on $(-\infty,0]$, equal to $\pi/2$ on $[1,\infty)$ and linear between. Let $\chi$ be zero up to 3, one from 6 onwards and linear between. Use the angles
$$
 \theta_i=g\left(\frac{\log(y_i/A)}{\log T}\right)
                   \chi\left(\frac{y_i}{1+r_i}\right),
 \qquad g(+\infty)=\pi/2 .
 \tag{6}
$$
Adjacent indices cannot both have positive angle. For each matching $M$ of consecutive ranks let
$$
 \omega_M=\prod_{i\in M}\sin\theta_i
           \prod_{i\notin M}\cos\theta_i,\qquad
 \psi_M=\omega_M\psi .
$$
These weights have sum of squares one. The matched ranks are pairs and the other ranks are singles. A component embeds isometrically in the tensor product of the corresponding whole-line one- and two-flip spaces, extended by zero whenever the ranks do not strictly increase or leave the box. Denote by $Q_{A,T}(\psi)$ the sum over $M$ of the energies of $\psi_M$ under the **sum** of these separate operators. In particular it controls the mean number of singles, counting each component with its squared norm. All constants $C$ in this section are independent of $L,k,A,T$.

We first record two estimates valid for any such decomposition, even for arbitrary weights on matchings with sum of squares one. Write $Q$ for the separate energy. Then
$$
 \langle D\rangle_\psi\le C Q .
 \tag{7}
$$
For triples containing a single, charge the bound one to that single at most three times. Any other consecutive triple meets two successive matched pairs. Its span is the difference of their left anchors or the difference of their right endpoints. Freeze the other particles and the moving pair's internal separation. The zero extension vanishes when the two relevant endpoints coincide. Apply the discrete Hardy inequality
$$
 \sum_{n\ge1}|u_n|^2/n^2\le 4\sum_{n\ge1}|u_n-u_{n-1}|^2,\qquad u_0=0
$$
to the translated pair after multiplying by $(-1)^a$, with $n$ the endpoint difference. This is the classical Hardy inequality for the averages of the differences. Estimate (5) pays for the gradient, used only a bounded number of times per pair. The same proof gives, with the outside particles fixed and $y_i$ now measured from the two ends of pair $i$ to the nearest outside neighbors,
$$
 \sum_M\sum_{i\in M}\sum_X |\psi_M(X)|^2/y_i^2\le C Q .
 \tag{8}
$$
Use the sum of the two individual inverse squares in place of their maximum, omitting missing neighbors. No condition on how those neighbors were assigned is needed.

For any fixed $B_1\ge1$ one also has
$$
 \sum_M\sum_{i\in M}\sum_{X\,\mid\, y_i\le B_1(1+r_i)}
             |\psi_M(X)|^2\le C_{B_1} Q .
 \tag{9}
$$
Freeze the other particles and use the second estimate in (5). The error costs at most $C Q$. For the remaining term replace the pair $(a,a+d)$ by $(a,a+1)$. Its new outside distance $y'$ is at most $y_i+d-1\le(B_1+1)(1+d)$ on the event being estimated. Thus the sum over $d$ is bounded by
$$
 2(B_1+1)^2\sum_{d\ge1}(1+d)^2|\phi_d/\phi_1|^2
$$
times the sum of the squared amplitudes at separation one divided by $(y')^2$. Apply (8). This argument uses the amplitudes of the **same** component at separation one, including any zeros.

We will use a localization estimate with a freely chosen reference decomposition of $\psi$ of separate energy $Q$. The decomposition being localized is always (6). Then for any real $\lambda$,
$$
 \left|\langle H^\lambda\rangle_\psi-
   \sum_M\langle H^\lambda\rangle_{\psi_M}\right|
 \le C\left((\log T)^{-2}+A^{-2}\right) Q .
 \tag{10}
$$
Here expectations are unnormalized. To prove it, expand the forms. A hopping edge $X,X'$ gains a factor $1-\sum_M\omega_M(X)\omega_M(X')=\tfrac12\sum_M|\omega_M(X)-\omega_M(X')|^2$. The scalar product of the weights equals the product of cosines of angle differences. Thus the factor is bounded by half the sum of squared angle differences. Charge each edge by a constant times $|\psi(X)|^2+|\psi(X')|^2$ times this factor.

A hop displaces at most two consecutive sorted coordinates, each by at most two, and changes each finite gap by at most four. Each angle involves only four ranks and is affected by a bounded number of incident hops. If its value changes, one endpoint has $y_i>A$ and $y_i>3(1+r_i)$. At either endpoint $y_i\ge A-4$ and $y_i\ge 1+r_i$. The change in $g$ in (6) is at most $C/(y_i\log T)$. Its squared cost, summed over ranks, is at most $C D/(\log T)^2$ because $r_i+y_i$ is a consecutive triple span and each span occurs at most twice. The cutoff $\chi$ can change on such an edge only if $y_i\le 10(1+r_i)$ at both ends. Indeed at one end $y_i\le6(1+r_i)$, and the additive changes by at most four give the claimed slack for $A\ge100$. Its change is bounded by $C/A$.

For the latter cost use the reference decomposition. At a rank with $1+r_i\le y_i\le10(1+r_i)$ the two spins may be paired together, touch a single, or belong to two distinct pairs. In the first case (9) pays for their count, in the second use the single gap, and in the third use (9) for a neighboring assigned pair. Indeed that pair has internal separation at least $y_i$ and outside distance at most $r_i$. Each pair is charged at most a bounded number of times. Together with (7) this proves (10). Keeping the logarithm independent of $r_i$ avoids a spurious large derivative when $y_i\gg r_i$.

Take $A=A_0$ and $T=T_0$ large enough that the constant on the right of (10) is at most $1/2$, and fix $R_0=\lceil A_0 T_0\rceil$. Here the reference is this very decomposition, with energy $Q_0=Q_{A_0,T_0}$. In one component the separate Hamiltonians retain all physical hops except those crossing a spin in a different group. A jump of this kind changes the ordered coordinates in both groups, so is absent from the zero-extended tensor form. The difference in the diagonal is bounded below by minus the number of adjacent occupied bonds between groups. Each such bond admits at most two crossing hops of weight $1/2$ incident to a given configuration. Bounding their off-diagonal forms by the arithmetic-geometric mean costs at most one more per bond. A bond with $r_i=1$ and $y_i>R_0$ is selected with certainty by (6). Consequently for every $R\ge R_0$,
$$
       H+2W_R\ \ge\ \tfrac12 Q_0
       \qquad\text{in form order}.
 \tag{11}
$$
The entire argument also applies for $k=1,2$, when the matching is deterministic and $D=W_R=0$.

## 4. Stability and the sharp pressure

By (11) the nonnegativity set defining $\lambda_*$ is nonempty. It is closed and upward closed. Three consecutive spins in one basis state have diagonal $11/4$ and $W_R=2$, giving the asserted lower bound on $\lambda_*$. For $\lambda>\lambda_*$, interpolating the nonnegative form at $\lambda_*$ with (11), or using (11) directly for $\lambda\ge2$, gives
$$
 H^\lambda\ge c_\lambda Q_0\ge c'_\lambda D .
 \tag{12}
$$
An odd number of spins leaves at least one single in every matching. This proves the asserted uniform odd-sector gap.

If $\lambda<\lambda_*$, there is a fixed finite trial state with $k_0$ spins and negative energy. Place $\lfloor k/k_0\rfloor$ copies in disjoint intervals separated by at least $R+3$ empty sites and fill the remaining fewer than $k_0$ spins individually in separated sites. The product fits along every dilute sequence and has additive energy at most $-c k$ eventually for some $c>0$. Division by $s$ gives the second case of (3).

Now take **any** $\lambda\ge\lambda_*$ and normalized vectors on a dilute sequence such that $Q_0(\psi)=O(s)$. Apply (6) a second time with arbitrary fixed $A>\max(100,R+2)$ and $T>e$. The reference in (10) remains $Q_0$. Write $m=|M|$ for the number of selected pairs in a component. Then
$$
 \sum_M (k-2m)\|\psi_M\|^2\le C_{A,T} Q_0(\psi).
 \tag{13}
$$
To see this at each configuration compare with a reference matching. Every reference pair with $y_i>AT$ and $y_i>6(1+r_i)$ must be selected a second time. The remaining reference pairs have $y_i\le\max(AT,6)(1+r_i)$. Count them by (9), and charge the reference singles as before. Average over both matchings at the given configuration and then over configurations.

In a second-stage component, each selected pair is separated from all outside spins by more than $R+2$. For fixed $M$ embed the component by sending the selected pairs in order to the normalized wedge of their two-flip basis states and the remaining spins to the physical $(k-2m)$-spin basis. This is isometric. On the support the form equals the sum of $B$ on the $m$ wedge factors and $H^\lambda$ on the remaining spins, evaluated by zero extension. Indeed all cross interactions vanish, including contributions to $W_R$. No permitted two-site hop can exchange any selected pair with other spins or change its assignment between supported endpoints. A hop across its own partner keeps the prescribed positive sign. The order of the selected pairs is unchanged, so every contributing wedge permutation sign is positive. The remaining spins can hop across one another with the original amplitudes. The residual physical Hamiltonian is nonnegative by $\lambda\ge\lambda_*$. This use of the full residual Hamiltonian permits large interacting groups of unselected spins.

For completeness, the spectral count on the wedge is Kuang's cylinder argument. Periodize only $a$ modulo $L+2$, leaving $d$ unrestricted. This does not add any matrix elements on box states since the anchor shifts by at most two. On that cylinder there is exactly one low branch near $\pi$ as in §2. For $m$ between $k/4$ and $k/2$ the lowest $m$ spectral values tend uniformly to zero, because there are $m$ grid points within $O(k/L)$ of $\pi$. Their sum bounds the energy of $m$ antisymmetric factors from below by the one-occupation rule. The ordered distances to $\pi$ of the momentum grid are $\pi(j+O(1))/(L+2)$ for $1\le j\le m$. With the uniform curvature bound from §2 this gives at least
$$
 \left(\frac{\pi^2}{6}-o(1)\right)\frac{m^3}{L^2}.
$$
All other $m$ have nonnegative energy. Under the weights $\|\psi_M\|^2$, (13) and $s=o(k)$ give $2m/k\to1$ in probability. Hence (10) yields
$$
 \liminf\frac{\langle H^\lambda\rangle_\psi}{s}
 \ \ge\ \frac{\pi^2}{48}
   -C\big((\log T)^{-2}+A^{-2}\big)\limsup Q_0(\psi)/s .
 \tag{14}
$$
The last limsup is finite and independent of the second-stage parameters. Sending them to infinity proves the sharp lower bound.

The matching upper bound for all fixed real $\lambda$ follows from the separated trials of the next section. Thus for $\lambda>\lambda_*$ the ground states have $Q_0=O(s)$ by (12), proving (3). For any $\lambda_*<\lambda'<\lambda$ a unit state within $o(s)$ of this bottom satisfies
$$
 0\le(\lambda-\lambda')\langle W_R\rangle
 \le E_L^\lambda(k)+o(s)-E_L^{\lambda'}(k)=o(s).
$$
Finally, if (2) holds, (11) and the upper bound imply $E_L(k)\ge-O(s)$ and $Q_0=O(s)$. The negative-copy construction rules out $0<\lambda_*$. Apply (14) at $\lambda=0$. The same reasoning with (11) written as $H^\lambda+(2-\lambda)W_R\ge Q_0/2$ proves the statement at the endpoint. If $H\ge cW_R$, then $\lambda_*\le-c$ and (3) applies.

## 5. Separated test functions and the joint upper bound

Here is a version of the two-flip correction in Zhang and Cui, §3, useful also for a lower bound at fixed particle number. Fix $p$ and write
$$
 \Omega=\{0<x_1<\cdots<x_p<1\},\qquad \Phi=\phi^{\otimes p}.
$$
In this section the $p$ macroscopic coordinates label pair anchors. Write $B(q)$ for the anchor fiber at $\pi+q$, $P=\phi\phi^*$, and define
$$
 \eta=-(B(0)|_{\phi^\perp})^{-1}B'(0)\phi .
$$
The right-hand side is well defined because the branch derivative vanishes. The first two perturbation equations from §2 give
$$
 B(0)\eta+B'(0)\phi=0,\qquad
 \langle\phi,\tfrac12 B''(0)\phi+B'(0)\eta\rangle=\tfrac12 .
 \tag{15}
$$
Both $\phi$ and $\eta$ have exponential tails. For the latter conjugate $B(0)+P$ by the diagonal weight $\exp(\alpha\min(d,N))$. The norm change is $O(\alpha)$ uniformly in $N$ by the finite bandwidth of $B(0)$ and the explicit exponential decay of $\phi$ for $P$. The inverse therefore stays uniformly bounded for small $\alpha>0$, and $B'(0)\phi$ has bounded weighted norm. Let $N$ increase.

For $f\in C_c^\infty(\Omega)$ let $S_L f(a)=L^{-p/2}f(a/L)$, using the zero extension, and let $\Phi_i$ have $\eta$ in slot $i$ of $\Phi$ instead of $\phi$. On ordered pairs form the vector
$$
 v_L(f)(a,d)=(-1)^{\sum_i a_i}
 \left[S_L f(a)\Phi(d)+L^{-1}\sum_i S_L(-i\partial_i f)(a)\Phi_i(d)\right].
 \tag{16}
$$
In $-i\partial_i$, the prefactor is the imaginary unit with a minus sign. Truncate all separations to $d_i\le \delta L$ with $\delta>0$ less than one hundredth of the smallest anchor gap or boundary distance on the support of $f$. Each pair is then separated from the others and the boundary by order $L$. The vector, and every one-hop neighbor of its support, lie in the region where the reference matching selects all these pairs with certainty for $L$ sufficiently large. Indeed the ratio cutoff is saturated by this choice of $\delta$ and the outside distances exceed the fixed $A_0T_0$. In this region $W_R=0$ and $H^\lambda$ acts on (16) as the sum of the separate two-flip operators.

Let $J$ remove the sign in (16) and take the inner product against $\Phi$ in the internal variables, padding by zero in the labeled tensor space. Then
$$
 \|v_L(f)\|^2\to\|f\|^2,\quad
 \|H^\lambda v_L(f)\|=O_f(L^{-2}),\quad
 \left\|L^2 JH^\lambda v_L(f)-S_L(-\tfrac12\Delta f)\right\|\to0 .
 \tag{17}
$$
To see this, remove the truncation in the separate tensor calculation at exponentially small norm cost, even after applying the bounded sum for fixed $p$. After removing the sign, each anchor shift by $h$ acting as $u(a)\mapsto u(a+h)$ has multiplier $e^{iqh}$. Taylor expansion of the sampled smooth functions through second order thus replaces $q$ by $-i\partial/L$, with norm error $O_f(L^{-3})$ since there are finitely many shifts. The constant terms on $\Phi$ vanish. The linear terms cancel by (15). After projection the second-order terms in different slots vanish by orthogonality, and in the same slot give (15). These facts prove (17). In particular the energy multiplied by $L^2$ tends to $\tfrac12\int_\Omega|\nabla f|^2$.

The infimum of this last Dirichlet form at norm one is
$$
 C_p=\frac{\pi^2}{2}\sum_{j=1}^p j^2.
$$
Indeed antisymmetric reflection in the ordering walls gives the Dirichlet problem on the unit cube restricted to antisymmetric functions. The sine basis requires distinct positive indices, and the first $p$ indices attain the minimum. Equivalently restrict their determinant to the simplex and approximate in $H_0^1$ by compactly supported smooth functions. This proves the fixed-$p$ upper bound for **every** fixed $\lambda$.

For the joint upper bound write $k/2=np+r$, $0\le r<p$, first keeping $p$ fixed. Take $n$ intervals of length $\ell=\lfloor L/n\rfloor$ and use $p+1$ pairs in $r$ intervals and $p$ pairs in the others. The trial functions (16) have empty buffers tending to infinity at both ends. The product has additive energy with $W_R=0$. As $\ell,n\to\infty$ and $n\ell/L\to1$, choosing the smooth functions arbitrarily close to optimal gives
$$
 \limsup E_L^\lambda(k)/s\le C_p/(8p^3).
$$
Letting $p$ increase proves the upper bound used in §4.

## 6. The sharp lower bound for a fixed number of pairs

Let $\lambda>\lambda_*$ and let $\psi$ be ground states at $k=2p$ with $p$ fixed. By (12) and §5, $Q_0(\psi)=O_p(L^{-2})$. In the reference decomposition the total squared norm of components with singles is $O_p(L^{-2})$. There is only one perfect matching of consecutive ranks. Call its component $u$, embedded in the labeled pair tensor space. Put $b_L=Ju$. Equation (5) in each slot, with the orthogonal projection giving the least distance, implies
$$
 \left\|u-(-1)^{\sum_i a_i} b_L\Phi\right\|=O_p(L^{-1}),\qquad
 \sum_{a,i}|b_L(a+e_i)-b_L(a)|^2=O_p(L^{-2}).
 \tag{18}
$$
In the first estimate use $I-P^{\otimes p}\le\sum_i(I-P)_i$. In particular $\|b_L\|\to1$.

Form the step functions $U_L(x)=L^{p/2}b_L(\lfloor Lx\rfloor)$ on $\mathbb R^p$. They have bounded support and translations by $h$ change them in norm by at most $C_p'(|h|+L^{-1})$, by (18) and telescoping grid shifts. A fractional grid shift in a coordinate has squared norm difference at most that of a whole step. Thus a subsequence converges strongly in $L^2$ to $U$ of norm one. The bounded first difference quotients converge weakly along a further subsequence to the distributional derivatives, so $U\in H^1(\mathbb R^p)$. Support is in $\overline\Omega$ by rank ordering. Since the simplex is Lipschitz, $U|_\Omega\in H^1_0(\Omega)$.

For each fixed $f$ in §5, nonnegativity on $\psi-v_L(f)$ yields
$$
 \liminf L^2\langle H^\lambda\rangle_\psi
 \ge 2\operatorname{Re}\langle U,-\tfrac12\Delta f\rangle
             -\tfrac12\int_\Omega|\nabla f|^2 .
$$
Here take the subsequence realizing the liminf before extracting the compact limit. In the mixed term $H^\lambda v_L(f)$ is supported where $\psi=u$ in pair coordinates. Use (18) with the norm estimate in (17), then its projected estimate and strong convergence. Taking the supremum over $f$ gives $\tfrac12\int_\Omega|\nabla U|^2\ge C_p$. This proves (4) with the Dirichlet coefficient even for a single pair.

## 7. Comparison and scope

Kuang's fixed assignment uses $(x_1,x_2),(x_3,x_4),\ldots$ and charges each adjacency between consecutive assigned pairs by $(2-3d/2)_+$, where $d$ counts which of the two assigned pairs themselves have gap one. Denote that total by $C_{\rm ord}$. The corresponding sufficient condition uses $\langle C_{\rm ord}\rangle=o(s)$. Neither count controls the other uniformly.

* A group of four consecutive spins at the start of the list has zero ordered charge on its internal boundary, but contributes three to $W_R$.
* Put a single spin first, then a list of separated two-spin groups, then a last single spin. Keep the gaps between groups larger than $R+3$. Every adjacent two-spin group is charged two by $C_{\rm ord}$, while $W_R=0$. This discrepancy persists even at the predicted energy coefficient. Fix $p$ and use a normalized trial (16) in each of $m$ boxes of length $\ell=\lfloor m^{1/3}\rfloor$, with the two singles in separate fixed end buffers. Here $k=2pm+2$, $L=m\ell+O_R(1)$ and $s\sim8p^3m/\ell^2\to\infty$. Each pair has probability of adjacency tending to $|\phi_1|^2=3/4$ since (16) has limiting internal vector $\Phi$. The singles cost $5/2=o(s)$. With a norm-one test function of Dirichlet energy in $[C_p,C_p+1]$, the limiting ratio of trial energy to $s$ lies between $C_p/(8p^3)$ and $(C_p+1)/(8p^3)$. Let $p\to\infty$ along a diagonal sequence with $m$ sufficiently large at each step. This gives
  $$
  \langle H\rangle/s\to\pi^2/48,\qquad
  \langle C_{\rm ord}\rangle/k\to3/4,\qquad
  \langle W_R\rangle=0.
  $$
  Thus if the conjecture is true these vectors are within $o(s)$ of the bottom despite an extensive ordered charge.

These examples distinguish the estimates without asserting anything about the actual ground-state correlations. The remaining issue is microscopic stability at zero added interaction. If there is a negative finite cluster, its repetitions disprove the proposed limit. Otherwise a failure below the proposed value by a fixed margin on a subsequence would force $\langle W_R\rangle/s\to\infty$ for every sequence of $o(s)$-accurate minimizers there, by (2) applied to any further bounded subsequence.

## 8. Dependence of the stability threshold on range

Write $\lambda_*(R)$ to display the dependence on the chosen range. Exactly one of these three regimes holds for all $R\ge R_0$.

1. A negative finite cluster exists for $H$. Then $\lambda_*(R)$ stays between a fixed positive constant and 2. Indeed the fixed negative witness has $k_0$ spins and $W_R\le k_0$ for every range.
2. $H$ is nonnegative but fails to dominate any positive multiple of $W_{R_0}$. Then $\lambda_*(R)=0$ by monotonicity of the counts.
3. $H\ge c W_{R_0}$ for some $c>0$. Then $-\lambda_*(R)$ is of order $R^{-2}$. In fact
   $$
   0<\liminf_{R\to\infty} R^2(-\lambda_*(R))
   \le\limsup_{R\to\infty} R^2(-\lambda_*(R))
   \le 5\pi^2/3 .
   $$

For the last assertion, (12) at $\lambda=0$ and range $R_0$ gives $H\ge c' D$. Pointwise $W_R\le 2(R+1)^2D$ by charging each adjacency to a consecutive triple of span at most $R+1$. This proves the positive lower bound. For the other direction use (16) with $p=2$ and box length $L=R$. Every occupied adjacent bond sees a third spin, and the two assigned pairs stay separated. The normalized expectation of $W_R$ tends to $2|\phi_1|^2=3/2$. The scaled energy of $H$ can be made arbitrarily close to $C_2=5\pi^2/2$ in the limit. Evaluating the nonnegative form $H+\lambda_*(R)W_R$ on these trials proves the stated bound.
