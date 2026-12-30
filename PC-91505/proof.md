# The product purification is a strict local minimum

## Statement

Let $W$ be the two-qubit Werner state with singlet weight $1/64$. Write $A=A_1A_2$, $B=B_1B_2$, $\rho=W^{\otimes 2}$ and $S=\sqrt W$. Let $\chi$ be the vectorization of $M=S^{\otimes 2}$ with column indices on $A'B'$, in the order corresponding to $AB$. It is a unit vector. Allow any finite local reference dimensions, padding each to at least four if needed. Let $\mathcal O$ be the set obtained from $\chi$ by independent linear isometries of the four-dimensional reference spaces into the chosen spaces. Define

$$
d(\psi)=\min_{\xi\in\mathcal O}\Vert\psi-\xi\Vert_2 .
$$

**Theorem.** There exist $c,r>0$, independent of the two reference dimensions, such that every purification $\psi$ of $\rho$ with $d(\psi)<r$ satisfies

$$
S_{\rm bits}(\psi_{AA'})\ \ge\ 2 E_P(W) + c\,d(\psi)^2 . \tag{1}
$$

Here we use [Baghali Khanian and Negari](https://arxiv.org/pdf/2610.03630v1) for one-copy canonical optimality. The estimate itself is relative to the entropy of $\chi$. It excludes every sufficiently small perturbation of every local embedding, including those that couple the copies or populate unused reference dimensions. It is silent about purifications farther away.

We work in nats until the final conversion. The only finite calculation is the sign of sixteen small symmetric matrices. The [integer verifier](verify.py) implements §3. Sections 4 and 5 address the change of rank at the embedded purification and uniformity in dimension.

## 1. Coordinates

Use the real Pauli basis $P_{x+2z}=X^x Z^z$ on one qubit, with $X$ the flip and $Z=\operatorname{diag}(1,-1)$. The fourth matrix is skew. With $a=(3\sqrt{21}+1)/16$ and $b=(\sqrt{21}-1)/16$,

$$
S=\tfrac12\sum_{i=0}^3 v_i P_i\otimes P_i,\qquad v=(a,b,b,-b).
$$

Indeed $S$ has eigenvalues $\sqrt{21}/8$ on the triplet and $1/8$ on the singlet. Expand its swap term using $\mathrm{SWAP}=\tfrac12\sum_i P_i\otimes P_i^T$.

On two qubits write $P_i=P_{i_1}\otimes P_{i_2}$ for $i=i_1+4i_2$. In either system of two qubits use the orthonormal operator basis $P_i/2$. Define $\mathcal R(N)$ by expanding the physical-to-reference array $N$ in the products $(P_i/2)\otimes(P_j/2)$, with $i$ the row index of the coefficient matrix. This amounts to reshaping the vector on the $AA':BB'$ cut and changing orthonormal bases. Thus $\mathcal R(N)\mathcal R(N)^\dagger$ has the left reduced spectrum. In particular

$$
D=\mathcal R(M)=\operatorname{diag}(s_i),\quad s_i=v_{i_1}v_{i_2},\quad
\lambda_i=s_i^2,\quad \log\lambda_i=4\log a-\ell w_i,
\qquad \ell=2\log(a/b),
$$

where $w_i$ is the number of nonzero digits. The signed diagonal entries are intentional.

## 2. The core tangent

First take both reference dimensions equal to four. Since $M$ is invertible, $NN^\dagger=\rho$ is equivalent to $N=MU$ with $U$ unitary. Use the curve $M\exp(itH)$. A real basis for Hermitian $H$ is

$$
H_{pq}=i^{e_{pq}}P_p\otimes P_q,\qquad 0\le p,q<16,
$$

where $e_{pq}=1$ for a skew product and zero otherwise. The $31$ generators with $p=0$ or $q=0$ span the local unitary tangent, including the global phase. Denote basis elements by $H_u,H_v$. Put

$$
Y_u=\mathcal R(iMH_u),\quad
Z_{uv}=-\tfrac12\mathcal R(M(H_uH_v+H_vH_u)),\quad
L_u=Y_uD+D Y_u^\dagger .
$$

Here $Z_{uu}$ is the second derivative, with no Taylor factor included. The linear entropy term vanishes. A diagonal entry in $Y_{pq}$ requires $p=q$ and is then imaginary. The real symmetric matrix for the coefficient of $t^2$, polarized in $H$, is

$$
Q_{uv}=\ell\sum_{ij}w_i\operatorname{Re}
  \left((Y_u)_{ij}\overline{(Y_v)_{ij}}+D_{ij}\overline{(Z_{uv})_{ij}}\right)
 -\tfrac12\sum_{ij} b_{ij}\operatorname{Re}\left((L_u)_{ij}\overline{(L_v)_{ij}}\right), \tag{2}
$$

where $b_{ij}=(\log\lambda_i-\log\lambda_j)/(\lambda_i-\lambda_j)$ at unequal values and $1/\lambda_i$ otherwise. To see this, expand the left density matrix to order two. Its second-order term has trace zero, so the constant in $-1-\log\lambda_i$ drops out. The differential of the log at $D^2$ multiplies entry $ij$ by $b_{ij}$, as follows by integrating $(D^2+tI)^{-1}L(D^2+tI)^{-1}$ from zero to infinity. The factor $1/2$ comes from Taylor expansion.

## 3. Finite positivity certificate

Use bitwise XOR $\oplus$ and $\sigma(k,p)=(-1)^{z(k)\cdot x(p)}$, where the two bits of each vector come from the two base-four digits. Then $P_kP_p=\sigma(k,p)P_{k\oplus p}$. In $Y_{pq}$ the only nonzero entries are

$$
(Y_{pq})_{k\oplus p,k\oplus q}
=i^{1+e_{pq}}s_k\sigma(k,p)\sigma(k,q).
$$

Every such index pair has XOR $p\oplus q$, also after transposition. The diagonal of $Z_{uv}$ vanishes unless $p\oplus q=r\oplus t$ for $u=(p,q)$ and $v=(r,t)$. Hence unequal XOR blocks decouple exactly.

For clarity, with $e=e_{pq}$ and $f=e_{rt}$, the first sum in (2) uses the real phase $\operatorname{Re} i^{e-f}$ for the two $Y$ terms. The diagonal contribution from a given $k$ in $D\overline{Z_{uv}}$ has real part

$$
-\tfrac12\operatorname{Re}(i^{e+f})\,
 [\sigma(p,r)\sigma(q,t)+\sigma(r,p)\sigma(t,q)]\,
 s_k s_{k\oplus p\oplus r}\sigma(k,p\oplus r)\sigma(k,q\oplus t)
$$

in row $k\oplus p\oplus r$. Factoring $i^{1+e}$ out of $L_u$ leaves the real entries $Y^0_{ij}s_j+(-1)^{1+e}Y^0_{ji}s_i$ where $Y^0=i^{-1-e}Y_u$. These are the formulas in the functions **tangent** and **coeff**.

The following checks suffice to reproduce the finite sign proof.

1. Represent each real by a closed interval with integer endpoints in units of $10^{-30}$. Enclose $\sqrt{21}$ by squaring consecutive grid points. For $y=(a-b)/(a+b)$ use $\ell=4\operatorname{arctanh} y$, summing through $y^{119}/119$. The positive remainder before multiplication by four is at most $y^{121}/[121(1-y^2)]$. Evaluate unequal log differences as $\ell(w_j-w_i)$. Every product and positive reciprocal rounds outward by integer division.
2. In each XOR block order the pairs by $p$ and remove the local generators. The remaining orders are $15$ for zero XOR and $14$ for each other XOR. Beginning with (2), check each pivot has positive lower endpoint, then replace the upper triangle of the remaining matrix by the Schur complement using that pivot. The exact matrix is symmetric, so only its upper triangle is needed. Each interval encloses the exact successive entry by induction. A failure of any pivot test stops verification.
3. The [output](out.json) gives the smallest lower endpoint per block, in grid units. All $225$ pivots have lower endpoints exceeding $0.68$ in ordinary units. This is a pivot bound, not an eigenvalue estimate. Additional diagnostics check the real multiplication table, trace preservation, symmetry and $496$ ordered pairs with a local first generator in the same block.

Consequently the quadratic form on the core tangent is positive definite modulo the tangent to $\mathcal O$. Local directions are exactly flat and have zero pairing with every tangent by invariance and stationarity. The sign proof concerns the whole real Hermitian basis, including purely imaginary generators.

## 4. Extra dimensions

For larger finite references, choose coordinates in which $\chi$ is supported on the original four-dimensional spaces, called the core. We need a lower bound on the entropy that is smooth at a zero Schmidt probability. Write $\Pi_{A,i}$ for the projector onto the normalized maximally entangled vector of $A_iA'_i$ within the core, with identities on other factors. Define $\Pi_{B,i}$ likewise. We only use these operators when the indicated reference is in its core. Put

$$
C_i=\tfrac a2 S_i^{-1},\qquad
T=(-1-4\log a+2\ell)I_{AB}-\ell(C_1+C_2),
$$

where $S_i$ acts on physical pair $i$. Then

$$
\Pi_{A,i}\chi=\Pi_{B,i}\chi=C_i\chi.
$$

In fact on that copy the projection leaves only the $aI\otimes I/2$ term of $S_i$ in §1, and $C_i S_i=a I/2$.

Take a constant $K>\Vert T\Vert+1$ so large that $e^{-K}<b^4$. Choose a smooth function $g$ equalling $Kx$ for $x\le e^{-K}/2$ and $-x\log x$ for $x\ge e^{-K}$, using a smooth convex combination on the intervening interval. Since $Kx\le -x\log x$ there and below down to zero, this minorizes the entropy summand, with equality at every eigenvalue at $\chi$. Consider the ambient function

$$
F(\psi)=\operatorname{Tr} g(\psi_{AA'})-\langle\psi,T\psi\rangle.
$$

The second term is constant on purifications. In the first term one can equivalently take $BB'$ since $g(0)=0$, also for unnormalized vectors with the reduced operators defined by partial trace. The differential of the first term acts through $g'(\chi_{AA'})\chi$. By the logarithm formula in §1, on the core $g'(\chi_{AA'})$ equals

$$
(-1-4\log a+2\ell)I-\ell(\Pi_{A,1}+\Pi_{A,2}).
$$

Thus $DF(\chi)=0$ in the full ambient space. In particular on core tangents the coefficient $\tfrac12 D^2 F(\chi)$ is exactly (2), since the core curve is feasible and the smooth lower bound agrees nearby on the core.

Write vectors as matrices with rows on $AB$ and columns on $A'B'$ when imposing the constraint. The linearized equation is $V\chi^\dagger+\chi V^\dagger=0$. The core part of $V$ equals $iMH$, with arbitrary Hermitian $H$, and all additional columns are free. Split these columns according to whether only $A'$, only $B'$, or both lie outside the core. The four sectors, including the original core, have zero mixed Hessian terms. Indeed the two independent sign changes on the unused subspaces preserve $F$ and fix $\chi$, with a different character in each sector.

**Only $A'$ outside.** Use the $BB'$ reduction. Its first-order change vanishes after tracing out $A'$, and the second-order coefficient on the straight line is the reduction of $|V\rangle\langle V|$. Thus the quadratic coefficient for $F$ is the expectation in $V$ of

$$
\ell\sum_{i=1}^2(C_i-\Pi_{B,i}). \tag{3}
$$

Each summand inside the sum is positive semidefinite. On one copy, suppressing indices, $\Pi_B C^{-1}\Pi_B=\Pi_B$ because $\operatorname{Tr}_B S=a I_A$. Therefore $C^{-1/2}\Pi_B C^{-1/2}$ is a projection. By congruence the kernel of $C-\Pi_B$ on $ABB'$ is $C^{-1}\operatorname{ran}\Pi_B$ of dimension two. The two slices of the one-copy canonical vector obtained by fixing the $A'$ index lie in this kernel by the projection identity. They are independent because $S$ is invertible. For two copies the summands act separately, so the kernel of the sum is exactly the span of the four product slices, with any unused $A'$ vector attached. Such variations are precisely the infinitesimal rotations from the core $A'$ into its unused space. Every rectangular off-diagonal block extends to a skew-Hermitian generator by placing its negative adjoint in the opposite block.

**Only $B'$ outside.** Exchange the parties. The kernel consists of the corresponding $B'$ rotations.

**Both outside.** Use $AA'$. The linear density variation vanishes on tracing out $B'$ and the second-order coefficient has support outside the original left support. The coefficient of $F$ is the expectation of $K I-T$, strictly positive for $V\ne0$.

Together these facts give a constant $\gamma>0$ such that on the linearized constraint space perpendicular to the orbit tangent,

$$
\tfrac12 D^2F(\chi)[V,V]\ge\gamma\Vert V\Vert_2^2. \tag{4}
$$

Orthogonality is for the real inner product. The uniformity is important. The core is fixed, and every new sector consists of orthogonal copies of one of three fixed finite-dimensional forms. Increasing the number of copies of a block does not decrease its smallest positive eigenvalue.

## 5. A dimension-independent neighborhood

Here are details on the uniform Taylor expansion, since compactness for a single reference dimension would give a weaker claim. In this paragraph $X$ denotes the amplitude array reshaped across the left-right cut and $V$ a variation in that reshaping. On the Hilbert-Schmidt unit ball the function $\operatorname{Tr} g(XX^\dagger)$ has uniformly bounded and uniformly continuous second differential in the norm of real bilinear forms, independently of both matrix sizes.

Indeed approximate $g''$ uniformly on $[0,1]$ by a polynomial to error $\varepsilon$ and integrate twice, matching $g(0),g'(0)$, to get a polynomial $p$. For $h=g-p$ the second differential on $(V,V)$ has terms

$$
2\operatorname{Tr} h'(XX^\dagger)VV^\dagger
+\sum_{ij} (h')^{[1]}(\mu_i,\mu_j)
  |(VX^\dagger+XV^\dagger)_{ij}|^2 ,
$$

in a left eigenbasis with eigenvalues $\mu_i$. Here the first divided difference at coincident arguments is $h''$. This formula follows by differentiating powers for polynomials and then by uniform approximation of the first two derivatives in each fixed dimension. In detail the polynomial functionals and their first and second derivatives converge uniformly on the ball for a fixed size, by this formula and its first derivative counterpart, giving the stated derivatives of the limit. The two terms together have absolute value at most $6\varepsilon\Vert V\Vert_2^2$, since $\Vert X\Vert_{\rm op}\le1$. For a fixed polynomial the second differential is uniformly Lipschitz on the ball with size-independent constant. Expand each differentiated trace monomial and telescope the change in its factors. Bound the two variation factors in Hilbert-Schmidt norm and all remaining factors in operator norm, using $\Vert X-Y\Vert_{\rm op}\le\Vert X-Y\Vert_2$. Polarization gives the asserted uniform continuity. The subtracted quadratic term of $F$ has constant bounded second derivative.

Choose a closest point of the compact orbit, and rotate locally to make it $\chi$. Set $h=\psi-\chi$ and $\delta=\Vert h\Vert_2$. This time matrices again have rows on $AB$. We have $h$ perpendicular to the orbit tangent by minimality, and

$$
h\chi^\dagger+\chi h^\dagger=-hh^\dagger .
$$

Therefore $h_0=h+\tfrac12 hh^\dagger\rho^{-1}\chi$ satisfies the linearized equation and $\Vert h_0-h\Vert_2=O(\delta^2)$ uniformly. Projecting $h_0$ off the orbit tangent yields $V$ still satisfying that equation with the same order of error. Use the uniform Taylor expansion along the chord in the unit ball and the bounded second differential to obtain

$$
F(\psi)-F(\chi)=\tfrac12 D^2F(\chi)[V,V]+o(\delta^2)
\ge \gamma\delta^2+o(\delta^2).
$$

All errors here are uniform in the reference dimensions. Reduce the radius so that the right side is at least $\gamma\delta^2/2$. The smooth function bounds the entropy from below, touches it at $\chi$, and the multiplier term cancels. Division by $\log 2$ proves (1).
