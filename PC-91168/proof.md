# A spin- and momentum-resolved variational bound for the ferromagnetic ring

## 1. Result

On an even ring of $L$ spins one half, put $S_j=\boldsymbol\sigma_j/2$ and
$$
 H=\sum_j P_j,\qquad
 P_j=\tfrac14 I-S_j\cdot S_{j+1}=\tfrac12(I-\Pi_j),\qquad
 \mathbf J=\sum_j S_j .
$$
Here $\Pi_j$ interchanges neighbors, and $P_j$ is their singlet projection. Let $\mathsf T$ translate operators by one site to the right. Write $E_S$ for the minimum at **total spin** $S$, so that $\mathbf J^2=S(S+1)$. Write $E_{S,k}$ for the minimum with the additional requirement that $\mathsf T$ have eigenvalue $-\exp(2\pi i k/L)$.

**Theorem.** There are absolute constants $A>1$ and $c>0$ such that for all sufficiently large even $L$, all integers $1\le S\le c\log L$ and $-S\le k\le S$, the indicated sectors occur and
$$
 L^3(E_{S,k}-E_0)
 \ \le\ 2\pi^2\{2S(S+1)-3k^2\}+O(A^S L^{-1/6}).                  \tag{1}
$$
The error is $o(1)$ uniformly on this range for a sufficiently small choice of $c$.

In particular
$$
 E_1-E_0\le(2\pi^2+O(L^{-1/6}))L^{-3}.
$$
This improves the coefficient $8\pi^2$ of [Zhang and Cui, §§10–11](https://github.com/DelicateNorman/ferromagnetic-ring-order/blob/9dea370788675a20923bc86a5a16dfb33c418483/proof.md). It gives **no sign for the triplet splitting**. The all-length ordering question of [PC-91168](https://github.com/OpenRSI-Foundation/physics-commons/issues/10307) remains open here.

For $|k|=S$ the coefficient in (1) is $2\pi^2 S(2-S)$. Consequently each fixed $S\ge3$ has states strictly below the lowest singlet at both indicated momenta for all sufficiently large even rings. In the growing range, $|k|\ge 9S/10$ gives a negative coefficient bounded away from zero for $S\ge5$. Thus at least a constant times $(\log L)^2$ distinct spin and momentum pairs in this low-spin range have a level below $E_0$. We make no claim of distinct energies or of sharpness of (1).

The proof evaluates the energy of polynomials of the first two real Fourier components on the lowest singlet. The limiting quadratic form includes a negative contribution from a bond commutator. A polynomial agreeing to first order with polar orthonormalization removes a separate nonnegative term. Rotation matrix elements then give the variational family.

## 2. Input and notation

Let $\Theta$ be a normalized lowest singlet and denote its expectation by brackets. We use its simplicity and $\mathsf T\Theta=-\Theta$ from [Heson, Starr and Thornton, Lemma 2.3 and the discussion following it](https://arxiv.org/pdf/2307.12773v5). The inverse translation convention gives the same eigenvalue. Set
$$
 \theta_j=2\pi j/L,\quad c_j=\cos\theta_j,\quad s_j=\sin\theta_j,\qquad
 X=2\operatorname{av}_j c_j\boldsymbol\sigma_j,\quad
 Y=2\operatorname{av}_j s_j\boldsymbol\sigma_j ,
$$
where $\operatorname{av}$ denotes the normalized sum. Let $N_j=c_j X+s_j Y$ and $T'_j=-s_j X+c_j Y$. We use exactly two asymptotic inputs from [Zhang and Cui, original proposal, §10](https://github.com/DelicateNorman/ferromagnetic-ring-order/blob/9dea370788675a20923bc86a5a16dfb33c418483/proof.md):
$$
 LE_0=\pi^2/2+O(L^{-1/3}),\qquad
 \operatorname{av}_j\langle N_j^2\rangle=1+O(L^{-1/3}).            \tag{2}
$$
The second is $8c_1$ in their notation, since $\operatorname{av}_j e^{i\theta_j}S_j=(X+iY)/4$ and like components commute. Vector squares sum over Cartesian components.

Write $\epsilon=L^{-1/6}$. For commuting scalar variables $x,y\in\mathbb R^3$ and a polynomial $f$, let $\widehat f$ denote evaluation at $X,Y$ with complete symmetrization of each monomial. A real polynomial gives a Hermitian operator. Frame polynomials may also have trigonometric coefficients in $\theta_j$. The bounds below first apply to each fixed polynomial. We keep track of their growth in §7.

The components of $X,Y$ are bounded in norm by two. Commutators between components or with one local spin are $O(1/L)$, those with $P_j$ are $O(1/L^2)$ by the difference of neighboring Fourier weights. These estimates extend to polynomials by the product rule. In particular
$$
 \widehat f\,\widehat g=\widehat{fg}+O(1/L)
$$
in operator norm. The root mean square of $\|P_j\Theta\|$ is $O(1/L)$ by (2) and the projection property.

## 3. Window averages and the limiting frame

We adapt the window and pair estimates of [Kuang, §§2–3](https://github.com/fykuang02/open-problem/blob/ac05a8d559e6f9c7b391fd7fb28d243156bd1a0b/problems/PC-91168/README.md) to the singlet using (2). Take $m=\lfloor\sqrt L\rfloor$ and let
$$
 B_j=m^{-1}\sum_{a=0}^{m-1}\boldsymbol\sigma_{j+a}.
$$
The maximal spin of this window is $m/2$, hence $0\le B_j^2\le 1+2/m$. The projection of the site array $\boldsymbol\sigma_j$ onto the two first harmonics is $N_j$. Projection commutes with the window average and the average of $N$ over the window differs from $N_j$ by $O(m/L)$ in operator norm. By (2), the projected array of $B_j\Theta$ therefore has mean square $1+O(L^{-1/3})$. Orthogonality and the bound on $B_j^2$ give
$$
 \operatorname{av}_j\|(B_j-N_j)\Theta\|^2=O(\epsilon^2),
 \qquad
 \operatorname{av}_j\|(B_j^2-1)\Theta\|^2=O(\epsilon^2).
$$
The second follows by applying $0\le D^2\le(1+2/m)D$ to $D=1+2/m-B_j^2$. Like components of $B_j,N_j$ commute, so $N_j^2-1$ has the same mean-square bound. Taking its Fourier coefficients at frequencies zero and two yields
$$
 \|(X^2-1)\Theta\|+\|(Y^2-1)\Theta\|+
       \|(X\cdot Y)\Theta\|=O(\epsilon).                        \tag{3}
$$
All these norm estimates extend to a bounded frame polynomial inserted before $\Theta$, by the commutator estimates in §2.

**Frame law.** For every polynomial $f$,
$$
 \langle\widehat f\rangle
  =\int_{SO(3)} f(Re_1,Re_2)\,dR+O_f(\epsilon),                 \tag{4}
$$
where $dR$ is probability Haar measure and $e_i$ are the standard basis vectors. To see this, first average $f$ over simultaneous rotations, which leaves the quantum expectation unchanged by singlet invariance. The average is a polynomial $p$ invariant under rotations. Restricted to $x=(a,0,0),y=(b,c,0)$ it contains only even powers of $c$ and only even total powers of $a,b$, by half-turns about the first and second axes. It is thus polynomial in $a^2,ab,b^2,c^2$. For $x\ne0$ these are $x^2,x\cdot y,(x\cdot y)^2/x^2,y^2-(x\cdot y)^2/x^2$. Clearing denominators expresses $(x^2)^d p$ as a polynomial of the three Gram entries, where $d=\deg f$. This identity holds everywhere by continuity. After symmetrization, (3) and the product estimate give its value at the orthonormal pair up to $O_f(\epsilon)$. Removing $(X^2)^d$ from the expectation costs $O_f(\epsilon)$ by (3). This proves (4).

**Local tests.** Inside averaged matrix elements between frame polynomials applied to $\Theta$, a single $\sigma_j^a$ or the neighboring product $\sigma_j^a\sigma_{j+1}^b$ may be replaced by $B_j^a$ or $B_j^a B_j^b$ with error $O(L^{-1/2})$. Indeed, move the site or the ordered pair to any site or any ordered distinct pair in the window. This takes $O(m)$ neighboring exchanges. Telescoping a product of unitaries against the identity costs the sum of the individual differences on the original test vector. Each exchange has mean norm cost $O(1/L)$ because $\Pi_h-I=-2P_h$, where $h$ is a fixed shift of $j$, and commuting $P_h$ through a frame polynomial costs $O(1/L^2)$. Average over the choices, adding diagonal pairs at cost $O(1/m)$. This proves the assertion. Replacing the windows further by $N_j$ costs $O(\epsilon)$ by Cauchy–Schwarz and the norm estimates, commuting bounded factors as needed. The same statement holds for either site of the bond.

For later use, a Fourier average of $\boldsymbol\sigma_j$ with any of the weights $1,c_j^2,s_j^2,c_js_j$ has norm $O(\epsilon)$ on $\Theta$. Replacing $\boldsymbol\sigma_j$ by $B_j$ in this **average** costs $O(m/L)$ even in operator norm by shifting the weights. The corresponding average of $N_j$ is zero. This also works on polynomial tests.

## 4. A saturated bond square

We give the singlet estimate needed below, adapting the gradient square of [Kuang](https://github.com/fykuang02/open-problem/blob/ac05a8d559e6f9c7b391fd7fb28d243156bd1a0b/problems/PC-91168/README.md) and [Zhang and Cui, §§2 and 6](https://github.com/DelicateNorman/ferromagnetic-ring-splitting/blob/67af927f63eb8403b2d16b3b5a9397b617707ac9/submission/proof.md). Put
$$
 D_j=S_j-S_{j+1},\qquad b_j=\frac{L}{2}(N_j-N_{j+1})=-\pi T'_j+O(1/L).
$$
Then
$$
 \left(\operatorname{av}_j\|(LP_j-P_j D_j\cdot b_j)\Theta\|^2\right)^{1/2}
          = O(\epsilon).                                         \tag{5}
$$

For verification, $b_j/L$ projects $D_j$ onto the first harmonics. Hence
$$
 B_*=\operatorname{av}\langle b_j^2\rangle
 =L\operatorname{av}\langle D_j\cdot b_j\rangle
 =L^2\sin^2(\pi/L)\operatorname{av}\langle N_j^2\rangle
 =\pi^2+O(L^{-1/3}).
$$
As exchange reverses $D_j$, we have $P_jD_j+D_jP_j=D_j$. In the square in (5) the subtracted cross term is therefore $B_*+O(1/L)$ after commuting $b_j$ through $P_j$ in the adjoint term. The remaining quadratic term uses the two-site identity, with site indices suppressed on $P,D$,
$$
 D^a P D^b=\delta_{ab}(1/2-P)
 -S_j^a S_{j+1}^b-S_j^b S_{j+1}^a
 +\frac{i}{2}\sum_c\varepsilon_{abc}(S_j^c+S_{j+1}^c).            \tag{6}
$$
Indeed $D$ switches exchange parity and $PD^aD^bP=\delta_{ab}P$. Subtract this last term from $D^aD^b$ and expand by the Pauli relations.

Sandwich (6) between $b_j^a,b_j^b$ and sum. The antisymmetric part is $O(1/L)$ by commuting the frame factors through the local spin and each other. The $-P$ term is nonpositive. Replacing the neighboring products by the windows as in §3 gives
$$
 \operatorname{av}\|P_j D_j\cdot b_j\Theta\|^2
 \le B_*/2-\tfrac12\operatorname{av}\|(B_j\cdot b_j)\Theta\|^2
          +O(L^{-1/2}).
$$
Here the two orders of the window components differ by $O(1/m)$ in norm. Thus the square in (5) is bounded above by $LE_0-B_*/2+O(L^{-1/2})=O(L^{-1/3})$, proving (5).

By the local tests and (6), in averaged polynomial matrix elements $D^a P D^b$ can be replaced up to $O(\epsilon)$ by the $ab$ entry of
$$
 M(N_j)=\tfrac12(I-N_j N_j^\top-i[N_j]_\times),\qquad
                    [n]_\times v=n\times v .                     \tag{7}
$$
The same holds for $D^aD^b$, since the extra $\delta_{ab}P$ is negligible. Ordering the frame factors in the replacement affects only the $O(1/L)$ error.

## 5. The limiting energy form

Take a real polynomial $f(x,y)$, $F=\widehat f$, and define
$$
 \alpha=\nabla_x f,\quad \beta=\nabla_y f,\quad
 u_j=c_j\alpha+s_j\beta,\quad v_j=-s_j\alpha+c_j\beta,
 \quad w=\alpha\times\beta.
$$
In expressions using commuting variables put $x=Re_1,y=Re_2,z=Re_3=x\times y$, $n_\theta=x\cos\theta+y\sin\theta$, and $v_\theta=-\alpha\sin\theta+\beta\cos\theta$. We claim
$$
\begin{split}
 L^3\langle F\Theta,(H-E_0)F\Theta\rangle
   &=8\pi^2\int_{SO(3)} Q_f(R)\,dR+O_f(\epsilon),\\
 Q_f(R)&=\operatorname{av}_\theta
       (|v_\theta|^2-(v_\theta\cdot n_\theta)^2)-w\cdot z ,
\end{split}                                                      \tag{8}
$$
where $\operatorname{av}_\theta$ is normalized angular integration.

### The two parts of the double commutator

Let $\delta_j=\Pi_j F\Pi_j-F$. Since $\Theta$ is an eigenvector, the energy on the left before scaling is half the expectation of $[F,[H,F]]$. Substitution gives exactly
$$
 \langle F\Theta,(H-E_0)F\Theta\rangle
 =\tfrac14\sum_j\langle(\delta_j^2-[F,\delta_j])\Pi_j\rangle.       \tag{9}
$$
Conjugation by $\Pi_j$ negates $\delta_j$ and also $C_j=[F,\delta_j]$. Since $C_j$ is anti-Hermitian,
$$
 C_j\Pi_j=P_j C_j-C_jP_j,\qquad
 \langle C_j\Pi_j\rangle=2\Re\langle P_j\Theta,C_j\Theta\rangle .   \tag{10}
$$
This identity gains the factor $1/L$ from the small bond singlet amplitude.

The two expansions we need are
$$
 \delta_j=\frac{8\pi}{L^2}D_j\cdot\widehat v_j+O_f(L^{-3}),
 \qquad
 C_j\Theta=\frac{32i\pi}{L^3}D_j\cdot\widehat w\,\Theta
                       +O_f(\epsilon L^{-3}).                    \tag{11}
$$
The first error is in operator norm and its commutator with $F$ is $O_f(L^{-4})$. We justify both assertions. Swapping the two sites changes $X$ by $-4(c_j-c_{j+1})D_j/L$ and $Y$ by $-4(s_j-s_{j+1})D_j/L$. Expand the monomials and move each single insertion of $D_j$ to the left. In the swapped differences the leading coefficients are $-8\pi s_j/L^2$ and $8\pi c_j/L^2$. Terms with at least two insertions are $O_f(L^{-4})$. The first-order coefficient remainders are $O(L^{-3})$ times products of frame and local spin entries. Each movement of $D_j$ through a frame factor creates $1/L$ times a bounded linear combination of local spins. These observations give the stated commutator error as well, since every frame or local factor commutes with $F$ up to $O_f(1/L)$.

Direct use of $[S_j^a,S_j^b]=i\sum_c\varepsilon_{abc}S_j^c$ gives
$$
 [F,D_j^a]=-\frac{4i}{L}\sum_{b,c}
       \varepsilon_{abc} D_j^c\,\widehat u_j^b+O_f(L^{-2}).
$$
Here replacing the second site's weights by the first costs an extra $1/L$. Contracting against $\widehat v_j^a$ gives $+4iD_j\cdot\widehat w/L$ up to $O_f(L^{-2})$, since $u_j\times v_j=w$. To commute $F$ with $\widehat v_j$, expand into elementary commutators of the frame. For example
$$
 [X^a,Y^b]=\frac{8i}{L}\sum_c\varepsilon_{abc}
                 \operatorname{av}_h c_h s_h\,\sigma_h^c
$$
and the other two types have weights $c_h^2$ and $s_h^2$. By the last estimate in §3 these have norm $O(\epsilon/L)$ on polynomial tests. This proves the second part of (11).

### Taking the expectation

For the square term of (9), replacing $\Pi_j\Theta$ by $\Theta$ costs $O_f(1/L)$ after summation and scaling. By (11), (7) and (4),
$$
 L^4\operatorname{av}_j\langle\delta_j^2\Pi_j\rangle
 =32\pi^2\int\operatorname{av}_\theta
     (|v_\theta|^2-(v_\theta\cdot n_\theta)^2)\,dR+O_f(\epsilon).
$$
Indeed the real vector $v_\theta$ annihilates the antisymmetric part of (7). The angular expressions have fixed Fourier degree, so their site averages agree with angular averages for all sufficiently large $L$.

In (10) we may replace $LP_j\Theta$ by $P_jD_j\cdot b_j\Theta$ by (5). The resulting mean error after scaling is $O_f(\epsilon)$ by Cauchy–Schwarz and (11). Let $b_\theta=-\pi(-x\sin\theta+y\cos\theta)$. Equations (7) and (4) give
$$
 \begin{aligned}
 L^4\operatorname{av}_j\langle C_j\Pi_j\rangle
 &=64\pi\int\operatorname{av}_\theta
       \Re\{i b_\theta^\top M(n_\theta)w\}\,dR+O_f(\epsilon)\\
 &=32\pi^2\int z\cdot w\,dR+O_f(\epsilon).
 \end{aligned}
$$
The sign uses $b_\theta\times n_\theta=\pi z$. Substitution in (9) proves (8).

### Complex tests

Let $\mathcal A$ be time reversal followed by translation through $L/2$ sites. This antiunitary commutes with $H$ and fixes each $X^a,Y^a$, since both operations reverse their signs. Simplicity of the lowest singlet lets us choose its phase so that $\mathcal A\Theta=\Theta$. Thus for real polynomials $f,g$, both the Gram and energy matrix elements between $\widehat f\Theta,\widehat g\Theta$ are real. For complex $f$ the two quadratic forms split as the sum for its real and imaginary parts. We use this convention for $Q_f$ below. Also (4) gives
$$
 \|\widehat f\Theta\|^2
    =\int |f(Re_1,Re_2)|^2\,dR+O_f(\epsilon).                    \tag{12}
$$

## 6. Removing the symmetric variations

At an orthonormal pair let $\alpha_i,\beta_i$ denote the components of the two gradients in the basis $(x,y,z)$. Write $\mathcal R_i$ for the derivative on $SO(3)$ along $R\mapsto R R_i(t)$, with $R_i(t)$ the rotation of angle $t$ about $e_i$. For the restriction $f_0(R)=f(Re_1,Re_2)$ these derivatives are $\beta_3,-\alpha_3,\alpha_2-\beta_1$. Expanding (8) gives
$$
 Q_f=\tfrac12\left(|\mathcal R_1 f_0|^2+|\mathcal R_2 f_0|^2\right)
 -\tfrac14|\mathcal R_3 f_0|^2
 +\tfrac38\left(|\alpha_1-\beta_2|^2+|\alpha_2+\beta_1|^2\right). \tag{13}
$$
For example, in the real case $v_\theta\cdot n_\theta$ has constant, cosine and sine coefficients $(\beta_1-\alpha_2)/2,(\beta_1+\alpha_2)/2,(\beta_2-\alpha_1)/2$ at frequencies zero and two. The cross product in (8) contributes $-\alpha_1\beta_2+\alpha_2\beta_1$. This also verifies the negative sign of the third rotation term.

We can remove the last two squares **for any polynomial on the frame**. Put $A_0=[x\ y]$ and use the polynomial extension
$$
 [u\ v]=A_0\{I-(A_0^\top A_0-I)/2\},\qquad
 \mathcal P(x,y)=[u\ v\ u\times v].
$$
On an orthonormal pair this gives the original frame. Its differential in a variation $A_0 B$ with $B$ real symmetric is zero there, because the Gram matrix varies by $2B$. Consequently $f(x,y)=p(\mathcal P(x,y))$, for any polynomial $p$ in the matrix entries, has $\alpha_1=\beta_2=0$ and $\alpha_2+\beta_1=0$. The remaining terms in (13) depend only on the restriction. Moreover
$$
 \mathcal P(G A_0 R_2)=G\,\mathcal P(A_0)\operatorname{diag}(R_2,1),
 \qquad G\in SO(3),\quad R_2\in SO(2).
$$
Thus this correction preserves the required spin and translation symmetries.

Take $p$ to be one matrix element of the integer-spin $S$ representation of $SO(3)$, with right weight $k$, so $p(RR_3(t))=e^{ikt}p(R)$. Concretely use the symmetric traceless tensors of rank $S$ on $\mathbb C^3$ with orthonormal weight basis. A matrix entry $\langle v_m,R^{\otimes S}v_k\rangle$ in this basis extends polynomially to arbitrary matrices. Schur orthogonality gives $\int |p|^2\,dR=1/(2S+1)$, and the rotation Casimir gives
$$
 \sum_i\int |\mathcal R_i p|^2\,dR=S(S+1)\int |p|^2\,dR,
 \qquad \int |\mathcal R_3 p|^2\,dR=k^2\int |p|^2\,dR .
$$
These are the usual spin representation identities, with $k$ labeled by the sign of the right rotation phase.

Symmetrization commutes exactly with real linear substitutions. Under simultaneous spin rotation the left matrix index therefore gives an intertwining map from a spin-$S$ representation into the physical space by application to the singlet. This puts every nonzero image in total spin $S$. Translation acts on $[X\ Y]$ by right multiplication by the planar rotation of angle $2\pi/L$. The state $\widehat f\Theta$ has the claimed translation phase since $\mathsf T\Theta=-\Theta$. Equivariance for the right planar rotations holds even for nonorthogonal input to $\mathcal P$, so the phase here is exact at finite $L$.

The norm limit in (12) is positive for fixed $S$. Dividing (8) by (12), with (13) and the preceding Casimir identities, gives a Rayleigh quotient with the coefficient in (1). The variational principle now proves the fixed-spin assertion.

## 7. Uniformity for a growing range of spins

Here we track dependence on the trial polynomial. For a scalar polynomial $f$ let $|f|_1$ be its sum of absolute coefficients. With trigonometric factors use the Laurent coefficients in $e^{i\theta}$. For degree at most $d\ge1$, the errors in (8) and (12) are bounded by
$$
                C^d |f|_1^2\epsilon                                  \tag{14}
$$
for an absolute $C$. In these applications $f$ has no independent site dependence. The angular averages in (8) involve degree at most four in the trigonometric functions. Here are details for the constants in (14).

1. A word of length $n$ in bounded frame, window and local components has norm at most $2^n$. Changing its order by adjacent transpositions costs at most $n^2$ elementary commutator estimates times $2^n$ when the transposed pairs have the stated small commutators. Symmetrization averages these estimates with total weight one. A derivative costs at most $n$ in coefficient sum. In (11), expanding the swapped word uses at most $2^n$ terms. Every subsequent commutator with a word of length $n'$ expands into at most $nn'$ elementary commutators before neighboring factors are reordered. A first commutator with a local spin produces a bounded number of components times $O(1/L)$, and the same estimate applies again to the local components in its remainder. The finite Fourier averages produced by two frame components satisfy the last bound in §3 on a word of length $n$ with multiplier at most $C_1^n$, by commuting the average across that word. Products and the local tests in §§3–5 use a bounded number of these estimates on words of length at most $2d+6$. Their constants are therefore bounded by $C_2^d$ per pair of monomials. The sums over the window transports were already accounted for in their $O(m/L)$ error.
2. The only polynomial identity requiring a degree-dependent substitution is the rotation average in (4). A rotation of each coordinate multiplies its coefficient sum by at most three. Restricting the averaged polynomial to $(a,0,0),(b,c,0)$ does not enlarge the sum. Clearing the denominators as in §3 uses, for each surviving monomial of degree at most $n$, at most $n$ products of the fixed polynomials $x^2,x\cdot y,(x\cdot y)^2,x^2y^2-(x\cdot y)^2$ and factors of one, up to a constant multiple of $n$ if counted separately. Thus both the coefficient sum relative to the input and the norm cost of all its terms are at most exponential in $n$. Removing the Gram factors by (3) takes only a linear number of telescoping steps per product after reordering. This gives a bound $C_3^n\epsilon$ per monomial for (4). In (8) and (12) it is used on polynomials of degree at most $2d+6$.
3. All quadratic comparisons can be expanded against pairs of monomials, or estimated by the triangle inequality on their two linear factors. Summation gives the factor $|f|_1^2$. The decomposition into real and imaginary parts changes only an absolute factor. This proves (14).

Each entry of $\mathcal P$ is a fixed polynomial of degree at most six and bounded coefficient sum. The matrix element in §6 has $d\le 6S$, with $|f|_1\le C_4^S$ since each of the two unit tensor vectors has coefficient sum at most $3^{S/2}$ in the ambient product basis. The absolute errors in (8) and (12) are therefore at most $C_5^S\epsilon$. For sufficiently small $c>0$ and $S\le c\log L$, the squared norm is at least $1/[2(2S+1)]$. Taking the quotient costs at most a polynomial in $S$, absorbed by enlarging the exponential base to $A$. Decreasing $c$ again gives $A^S L^{-1/6}=o(1)$ uniformly, as claimed.
