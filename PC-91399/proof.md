# A local symmetry obstruction to the rank-five Bell endpoint

## 1. Result

Use the four-copy Alice versus Bob cut and let $f=5^{1/4}/2$. A local symmetry of a four-qubit subspace means a product of one-qubit unitaries preserving it. A symmetry is nontrivial if the product is not a scalar. A product parity on a nonempty set of sites is a tensor product of traceless Hermitian one-qubit unitaries there, with identities elsewhere. Its axes may be arbitrary. For a four-qubit orthogonal projector $P$ of rank five put

$$
A_j(P)=\sum_{\operatorname{wt} W=j}|\operatorname{Tr}(PW)|^2,\qquad
\Psi(P)=A_1(P)-b A_3(P)-c A_4(P),
\quad b=\frac{11}{10},\quad c=4 .
$$

Here $W$ runs through the Hermitian Pauli words without phases, including the identity at weight zero. Set

$$
U=37-3b-\frac{4c(1+b)}{1+b+c}=\frac{17197}{610}<28.192 .
$$

**Theorem.** If the range of $P$ has any nontrivial local symmetry, then $\Psi(P)\le U$. Arbitrary complex projectors are allowed.

The main new cases have two or three nonscalar factors. For example, commutation with $Z_1 Z_2$ permits coherent superpositions of $00$ with $11$, as well as $01$ with $10$, each coupled to two unrestricted qubits. No individual site needs to be classical. For three sites we use a reduction to a four-variable inequality with a finite integer certificate. Section 5 covers arbitrary product phases.

**Consequences for PC-91399.** In every hypothetical Schmidt-rank-at-most-five preparation at $f$, a fraction **greater than $1/140$ by probability** must come from projectors whose local symmetry group is trivial modulo scalars. Moreover, at any fidelity $F$, suppose each pure component has Schmidt rank at most five and its support on at least one party has a nontrivial local symmetry. The party and symmetry can be chosen separately for each component. Then

$$
F < f-10^{-10}.
$$

These assertions concern necessary conditions and a restricted upper bound. The unrestricted endpoint remains open in this work.

We use Wang's Bell-saturation reduction, odd-sector bounds, single-site estimate and principal-angle rounding idea. The sources and the distinction from earlier restrictions are in the [README](README.md). We give the required arguments below and in [the three-site proof](three.md).

## 2. Preliminary estimates

For an operator $L$ on $d$ qubits, $s_j(L)$ will denote its squared Pauli trace sum at weight $j$. Thus $\sum_j s_j(L)=2^d\|L\|_F^2$, with $\|\cdot\|_F$ the Frobenius norm. We use real Euclidean inner products for vectors of Pauli traces of Hermitian operators. The linear spin flip

$$
\widetilde L=Y^{\otimes d}L^T Y^{\otimes d}
$$

acts by $(-1)^j$ at weight $j$. On Hermitian operators it is conjugation by the antiunitary $\Theta=Y^{\otimes d}K$, where $K$ is complex conjugation. The sector lengths are invariant under independent single-qubit changes of basis and permutations, since the three traceless Pauli coordinates rotate orthogonally.

### The odd sectors on four qubits

We recall the sharp bound

$$
A_1-A_3\le32 . \tag{1}
$$

Let $m_i$ be the four lengths of the one-site vectors, align them with $Z$, and put $D=P-\widetilde P$. Its nonzero eigenvalues occur in opposite pairs by the spin flip. Write them as $\pm t_i$, padding to five pairs with zeros. Indeed the positive rank is at most five and $0\le t_i\le1$. Parseval gives $A_1+A_3=8\sum_i t_i^2$. The diagonal operator $\sum_i m_i Z_i$ has spectrum given by antipodal pairs of sign vectors. Rearranging its eigenvalues against those of $D$ gives

$$
|m|^2=\tfrac12\operatorname{Tr}\left(D\sum_i m_i Z_i\right)
 \le m\cdot \sum_{j=1}^5 t_j a_j ,
$$

for five sign vectors $a_j$ from distinct antipodal pairs. The trace rearrangement follows because the squared overlaps of the two eigenbases form a doubly stochastic matrix. Thus $A_1\le|\sum t_j a_j|^2$. Subtracting $4\sum t_j^2$ leaves a multi-affine expression, bounded by its largest corner value on $[-1,1]^5$. At a corner the squared norm of the sum of five distinct sign vectors is at most 36. To see this, flip and sort axes so that the sum has nonnegative decreasing coordinates. Their sums over the first $1,2,3,4$ positions are at most $5,8,9,10$ by counting the five largest scores on the cube. The coordinates are odd. If the first is five, the rest are at most $(3,1,1)$ coordinatewise. Otherwise all are at most three. This proves the bound 36, hence $A_1-4\sum t_j^2\le16$ and (1).

If a four-site parity commutes with $P$, its trace on the range of $P$ is odd. Its squared contribution to $A_4$ in aligned axes is at least one. Thus $\Psi\le32-c=28$. Also $\Psi\le32$ universally.

### The single-site estimate

We give the specialization of Wang's single-site argument used in the rounding step. Write a projector classical at one site as $R\oplus S$ with ranks $r\le s$, $r+s=5$, on three qubits. For either block $L$ put

$$
h_L=8\operatorname{rank}L-(\operatorname{rank}L)^2,\quad
o_L=s_1(L)+s_3(L),\quad d_L=s_3(L).
$$

Let $E$ be the inner product of the weight-two vectors of $R,S$, and $O$ the sum of their weight-one and weight-three inner products. Use $x_3$ for the latter weight-three inner product alone. Orthogonality of the two diagonal Pauli coordinates gives

$$
\begin{aligned}
\Psi={}&(s-r)^2-b(h_R+h_S)+(1+b)(o_R+o_S)+2bE+2O\\
 &-(1+b+c)(d_R+d_S)+2(c-1-b)x_3 .
\end{aligned} \tag{2}
$$

The second line is at most $-K_0 d_R$ and at most $-K_0 d_S$, with $K_0=4c(1+b)/(1+b+c)$, by $x_3\le\sqrt{d_R d_S}$ and a square completion.

On three qubits $\Theta^2=-I$. For orthonormal columns spanning a projector $L$, the overlap matrix with their spin flips is complex skew symmetric. Its nonzero singular values occur in pairs. Indeed, if $C^T=-C$, the antilinear map $v\mapsto C\bar v$ squares to $-CC^\dagger$ and preserves each eigenspace of $CC^\dagger$. Dividing by its singular value gives an antiunitary squaring to $-I$ there, so an orthonormal basis can be built in pairs. These singular values are the principal cosines between $L$ and $\widetilde L$. In particular

$$
o_L=4(\operatorname{rank}L-\operatorname{Tr}(L\widetilde L)).
$$

For rank three let the cosines be $u,u,0$ and $t=\sqrt{1-u^2}$. Then $L-\widetilde L$ has positive eigenvalues $1,t,t$ with zeros allowed. This follows on each principal plane by subtracting the two rank-one projections at the given cosine, with zero differences on common directions. Align the three one-body lengths $m_1\ge m_2\ge m_3$ as above. The top three sign scores are their sum and the two sums with one of $m_2,m_3$ negated. Trace rearrangement gives

$$
s_1(L)\le (1+2t)^2+2,\qquad
d_L\ge(2t-1)^2\ge 1-2u^2 .
$$

Here $o_L=4+8t^2$. For rank one $o_L=4$ and $d_L\ge1$, since each one-qubit Bloch length is at most one.

If $r>0$, use

$$
 2bE+2O=8\operatorname{Tr}R[(b+1)S+(b-1)\widetilde S]-2brs .
$$

For a principal cosine $a$ of $S,\widetilde S$, the two eigenvalues on the principal plane are $b\pm\sqrt{1+(b^2-1)a^2}$, by trace and determinant. A common direction gives the upper eigenvalue $2b$, with a zero added from the unused space. If $z$ is the largest cosine, the cross term is at most $8r[b+\sqrt{1+(b^2-1)z^2}]-2brs$. This uses the rank-$r$ trace bound, or just the largest eigenvalue.

* For $(r,s)=(1,4)$ use $o_S\le16-8z^2$ and $d_R\ge1$. With $\sqrt{1+x}\le1+x/2$, (2) is at most $U+[-8(1+b)+4(b^2-1)]z^2\le U$.
* For $(2,3)$ use $o_R\le8$, $o_S=12-8z^2$, $d_S\ge1-2z^2$. The bound is $U+[-8(1+b)+2K_0+8(b^2-1)]z^2\le U$.
* For $(0,5)$ the complement of $S$ has rank three and the same nonidentity lengths. The bound from (2) is $25-15b+(1+b)(4+8t^2)-(1+b+c)(2t-1)^2$. This quadratic increases on $[0,1]$, with maximum $36-4b-c=27.6$.

This proves the one-site assertion.

## 3. Rounding coherent parity blocks

We now treat $[P,Z_1 Z_2]=0$. Split into the two parity sectors of the first two qubits, each with a logical bit for its two basis labels, and the remaining two qubits $C,D$. In one sector the projection has the form

$$
\begin{pmatrix} A&B\\ B^\dagger&D_0\end{pmatrix}.
$$

The off-diagonal block $B$ is a complex $4\times4$ matrix. We first handle the case in which **both** sectors have singular $B$.

Write $B=\sum_i \sigma_i u_i v_i^\dagger$ over its nonzero singular values. Choose the singular vectors so that the principal-angle decomposition consists of orthonormal columns

$$
\sqrt{\lambda_i}\,|0\rangle u_i+\sqrt{1-\lambda_i}\,|1\rangle v_i,
\qquad \sigma_i^2=\lambda_i(1-\lambda_i),
$$

and additional columns wholly on one logical label. Indeed diagonalize the compression of the first-label projection to the range. The two projected parts of distinct columns are then separately orthogonal. The displayed decomposition is for each parity sector independently.

Round each such column independently to its normalized first or second part, with probabilities $\lambda_i,1-\lambda_i$. Every resulting rank-five projector $P'$ is diagonal on the first two physical qubits and has $\Psi(P')\le U$. Its expectation $\bar P$ is $P$ with the two off-diagonal blocks removed. For a summand within a sector let

$$
\Delta_i=|0\rangle\langle0|\otimes u_i u_i^\dagger
         -|1\rangle\langle1|\otimes v_i v_i^\dagger
$$

in the two logical labels, extended by zero elsewhere. Extend the squared trace sums to arbitrary Hermitian matrices. Independence gives

$$
\mathbb E\Psi(P')=\Psi(\bar P)+\sum_{\text{both sectors},i}\sigma_i^2\Psi(\Delta_i). \tag{3}
$$

We compare the possible loss in (3) with the actual cost of $B$. For unit vectors $u,v$ on $CD$, let $m_u,C_u$ be the weight-one and weight-two vectors of $uu^\dagger$, and likewise for $v$. Set

$$
o=|\langle u,v\rangle|^2,\qquad \tau=|\langle u,\Theta v\rangle|^2,\qquad
d=|m_u-m_v|^2 .
$$

The two physical labels differ on both bits. The one-site $Z$ traces therefore contribute eight to $A_1(\Delta)$, and the $Z_1 Z_2$ trace paired with a one-body Pauli on $CD$ contributes $d$ to $A_3(\Delta)$. In all,

$$
-\Psi(\Delta)=-8+(b-1)d+2b|C_u+C_v|^2+c|C_u-C_v|^2 .
$$

The two squared lengths are $4+8\tau-d$ and $8(1-o)-d$, respectively. The second follows by Parseval on the difference. For the first, use $\|C_u\|^2=3-\|m_u\|^2$ and $1-m_u\cdot m_v+C_u\cdot C_v=4\tau$. Consequently

$$
-\Psi(\Delta)\le8[(b+c-1)-c o+2b\tau] . \tag{4}
$$

The actual amount subtracted from $\Psi(\bar P)$ by $B$ is

$$
8[b\,s_1(B)+c\,s_2(B)] . \tag{5}
$$

Indeed only Pauli words flipping both physical bits see $B$, so there is no one-body contribution. For a fixed word on $CD$, summing over $XX,XY,YX,YY$ gives eight times the squared modulus of its trace against $B$ in each sector, with cross terms between sectors canceling. Equivalently these four words form an orthogonal basis of the four entries flipping both bits, with squared Frobenius norm four.

### A singular-matrix estimate

In one sector put

$$
 h=\|B\|_F^2,\quad t=|\operatorname{Tr}B|^2,\quad
 O=\sum_i\sigma_i^2 o_i,\qquad T=\sum_i\sigma_i^2\tau_i .
$$

We prove for $\operatorname{rank}B\le3$ that

$$
 b\,s_1(B)+c\,s_2(B)\ \ge\ (b+c-1)h-c O+2bT. \tag{6}
$$

On two qubits $\Theta$ is an antiunitary involution. Choose an orthonormal basis fixed by $\Theta$, for example by orthonormalizing a real basis of its fixed space. Then the linear spin flip is transpose. With $E=(B+B^T)/2$ one has

$$
s_2(B)=4\|E\|_F^2-t,\qquad s_1(B)=4h-t-s_2(B).
$$

Since $t\le3O$ by Cauchy–Schwarz on the singular expansion, it suffices to prove

$$
 \frac{2c}{3}\,t\le (1+3b-c)h+4(c-b)\|E\|_F^2-2bT . \tag{7}
$$

Let $V$ be a unitary matrix of right singular vectors with a kernel vector last. Put $L=V^T B V$, $F=(L+L^T)/2$ and $W=V^T V$. The last column of $L$ vanishes, so $F_{44}=0$ and

$$
 h\ge\|F\|_F^2+2\sum_{i<4}|F_{i4}|^2,\qquad
 T=\sum_{i<4}|F_{ii}|^2,\qquad
 t=|\operatorname{Tr}(W^\dagger F)|^2 .
$$

The first inequality uses the equal magnitudes of the symmetric and skew parts on the last row and column. The second identity follows from $v_i^T B v_i=\sigma_i v_i^T u_i$. The third uses that $W$ is symmetric and unitary.

The right side of (7) is at least the entrywise squared norm of $F$ with weights $97/10$ on the first three diagonal entries, $119/10$ on the other entries of the leading three-by-three block, and $122/10$ on the last row and column excluding the corner. Indeed $1+3b-c=3/10$. Put $x=|W_{44}|^2$. The squared norm of the leading block of $W$ is $2+x$ and the last row and column outside the corner contribute $2(1-x)$. Weighted Cauchy–Schwarz now proves (7), since

$$
\frac{8}{3}\left(\frac{2+x}{97/10}+\frac{2(1-x)}{122/10}\right)
\le\frac{17520}{17751}<1 .
$$

Thus (6) holds for any principal-angle basis, including repeated singular values. Equations (3)–(6) give $\Psi(P)\le\mathbb E\Psi(P')\le U$ whenever both blocks are singular. A full-rank $B$ would require at least four columns in that sector. We next cover the remaining rank splits without the singular-matrix estimate.

## 4. One large parity sector

Write $R,S$ for the two projections on a logical bit and $CD$. For $L=R,S$ write $z_L$ for its logical $Z$ trace, $m_L$ for its six one-body traces on $CD$ and $C_L$ for its nine weight-two traces there. Let $V_L$ collect the three-body traces in this logical system. Split them as $V_{L,z}$ and $V_{L,\perp}$ according to whether the first Pauli is $Z$ or one of $X,Y$. Let $U_{L,\perp}$ collect traces with logical $X,Y$ and one nonidentity Pauli on $CD$. Then

$$
\begin{aligned}
A_1 &=2(z_R^2+z_S^2)+|m_R+m_S|^2,\\
A_3 &=|m_R-m_S|^2+2\sum_L(|V_{L,z}|^2+|U_{L,\perp}|^2),\\
A_4 &=|C_R-C_S|^2+2\sum_L|V_{L,\perp}|^2 .
\end{aligned} \tag{8}
$$

Indeed the physical identity and $Z_1Z_2$ take the sum and difference of the logical identities. The two single $Z$ operators take the sum and difference of the logical $Z$ operators, up to signs. The four double flips give the same pairing on the two transverse axes.

For ranks zero and five, $|z_S|\le3$ by complementation, so (8) gives $\Psi\le18$. Take the remaining ranks one and four, in that order. Set

$$
 z=|z_S|,\quad a=|m_R|,\quad M=|m_S|.
$$

We have $a\le\sqrt2$ and $M\le\min(4,\sqrt2(4-z))$. For the first bound on $M$, align the two Bloch vectors. Their lengths sum to at most four, the sum of the four largest eigenvalues of $I\otimes(Z_C+Z_D)$. For the second, interchange the logical labels of $S$ if needed so $z_S=z$. The two diagonal blocks are $I-L$ and $J$ with $L,J\ge0$ of equal trace $\ell=(4-z)/2$. Each one-body length is at most $2\ell$ by the triangle inequality.

By (8), $\Psi\le 2+2z^2+4aM$. If $0\le z\le6/5$ this is at most $2+72/25+16\sqrt2<U$. For $6/5\le z\le14/5$ it is at most $26+2(z-2)^2<U$.

### Comparison near a fully occupied logical label

Suppose $z>14/5$, so $0\le\ell<3/5$. Let $S_0$ fill just the first logical label and denote by $\Psi_0$ the value for $R,S_0$. Write $r$ for the length of the logical Bloch vector of the pure state $R$, and $h=a^2$. Its two-qubit reduction $\rho$ on $CD$ has largest eigenvalue $(1+r)/2$. If $x,y$ are its individual Bloch lengths, its expectation in the product of the two top local eigenvectors is at least $(x+y)/2$, by the inequality for two commuting projections. Thus $x+y\le1+r$, giving $h\le1+r^2$ since $x,y\le1$. Parseval on $\rho$ yields $|C_R|^2=1+2r^2-h$, while the pure three-qubit odd sum gives $|V_R|^2=4-r^2-h$. In (8) use $z_R^2\le r^2$ and $c\ge b$. We get

$$
\Psi_0\le32-c-8b+(2-2c+2b)r^2+(1+b+c)h . \tag{9}
$$

Let $K$ on $CD$ have Pauli expansion with one-body coefficients $(1+b)m_R$, two-body coefficients $c C_R$ and no constant. Expansion of (8) bounds the change by

$$
\Psi-\Psi_0\le -8\ell(4-\ell)+2\operatorname{Tr}[K(J-L)]
\le -8\ell(4-\ell)+2\ell\,\operatorname{width}(K). \tag{10}
$$

Here width is largest minus smallest eigenvalue. The omitted terms are nonpositive, including $(1-b)M^2$ and $-c|C_S|^2$.

For $p=1+b$ one has $K+cI=2(c+p)\rho+2(c-p)\widetilde\rho$, which is positive. We claim

$$
\operatorname{width}(K)\le4c-\frac{c^2-p^2}{2c}\,h .
$$

For pure $\rho=|u\rangle\langle u|$ the squared overlap with its spin flip is $1-h/2$ by Parseval. The larger eigenvalue of the sum of the two scaled projections is $2c+2\sqrt{c^2-(c^2-p^2)h/2}$ by trace and determinant on their span, with the coincident case by continuity. The tangent line for the square root gives the claimed inequality. For a mixture apply convexity of the largest eigenvalue and of $h$, a squared length of linear traces.

With $(c^2-p^2)/(2c)=1159/800$, equations (9)–(10) now give

$$
\Psi\le32-c-8b+(2-2c+2b)r^2+(1+b+c-\tfrac{1159}{400}\ell)h+8\ell^2 .
$$

The coefficient of $h$ is positive. At $h=1+r^2$ the coefficient of $r^2$ is $3+3b-c-(1159/400)\ell>0$ for $\ell\le3/5$. Substituting $r=1$ therefore gives

$$
 \Psi\le 36-4b-c-\tfrac{1159}{200}\ell+8\ell^2
\le 36-4b-c=27.6<U.
$$

This proves the two-site parity bound.

## 5. From product parities to arbitrary local symmetries

Diagonalize the factors of a nontrivial product unitary preserving the range of $P$. Since the unitary also preserves its orthogonal complement, it commutes with $P$. Call the nonscalar factors active. Strings differing on exactly one active bit have unequal eigenvalues, regardless of the inactive bits. Thus the corresponding matrix elements vanish. For one or two active sites this already gives the corresponding parity symmetry, covered by §§2–4.

### Three active sites

For a commuting parity on three sites, the [three-site proof](three.md) gives $\Psi\le28.19<U$. It remains to handle general diagonal phases on those sites. Consider the eigenvalue classes of the eight active strings. If a string and its bitwise complement have equal eigenvalues, they form an isolated class. Indeed every third string differs in one bit from one of that pair. Every other class contains strings of only one parity, since opposite-parity strings in three bits differ in one or three positions.

In every isolated complementary pair, use the rounding from §3 with the two active strings as labels and a single qubit left over. Each such pair gives its own projection on a four-dimensional space. The off-diagonal block $B$ connects strings at distance three, so all its Pauli contributions have weight at least three. Across all these blocks the loss relative to the pinched witness is at least $32b\sum\|B\|_F^2$ by Parseval, counting both orientations. There are no cross terms with the pinched part because the flip patterns differ.

For one rounded column let $\Delta$ be the difference between its two normalized label projectors as in §3. Write $o$ for the squared inner product of the two unit vectors on the last qubit. Directly,

$$
 A_1(\Delta)=16-4o,\qquad A_3(\Delta)=16-12o,\qquad A_4(\Delta)=4o.
$$

The active singles and the triple contribute twelve and four respectively. A Bloch difference on the last qubit has squared length $4(1-o)$ and occurs at weight one and for each of the three active pairs at weight three. The Bloch sum contributes $4o$ at weight four. Thus $-\Psi(\Delta)=1.6+6.8o\le8.4<32b$. By the variance formula (3) the expected rounded witness is at least $\Psi(P)$. Every rounded projector now commutes with the three-site parity. This proves the desired bound.

### Four active sites

In fact it suffices that $P_{xy}=0$ whenever two computational strings differ at exactly one position. Put $E_j=\sum_{\{x,y\}:\operatorname{dist}(x,y)=j}|P_{xy}|^2$ over unordered distinct pairs. Here $E_1=0$. Sample five computational labels with probabilities $|\det V_I|^2$ for five-element sets $I$, where $V$ is a matrix of orthonormal columns spanning the range of $P$ and $V_I$ denotes its five selected rows. Let $P_I$ be the diagonal projector on those labels.

For a real diagonal function $h$ on the labels,

$$
 \mathbb E\sum_{x\in I}h_x=\sum_x P_{xx}h_x,\qquad
 \operatorname{Var}\sum_{x\in I}h_x
  =\sum_{\{x,y\}}|P_{xy}|^2(h_x-h_y)^2 .
$$

Indeed Cauchy–Binet gives the generating polynomial $\det(V^\dagger \operatorname{diag}(z_x)V)$. Setting all $z_x=1$ proves normalization. Differentiating in one or two distinct coordinates there gives inclusion probabilities $P_{xx}$ and $P_{xx}P_{yy}-|P_{xy}|^2$. The variance formula follows using $P^2=P$.

Each $P_I$ has $A_1\le36$ as in §2, $A_3\ge4$ and $A_4\ge1$ since all four diagonal triple traces and the diagonal four-body trace are odd. Thus $\Psi(P_I)\le27.6$. Apply the variance formula to diagonal Pauli words. For distance $j$ the numbers of sign changes among the singles, triples, and the full parity are $j$, then $j$ if $j$ is even or $4-j$ if $j$ is odd, then $j\bmod 2$. Each change gives squared difference four. All off-diagonal contributions to $A_1$ vanish. Those at distances three and four contribute at least $32b(E_3+E_4)$ to the witness penalty by Parseval, as each flip pattern has its own Pauli subspace. Therefore

$$
\begin{aligned}
A_1+8E_2&\le36,\qquad A_4\ge1-4E_3,\\
\Psi(P)&\le27.6+0.8 E_2+8.4 E_3+1.6 E_4-32b(E_3+E_4)\\
 &\le31.2-0.1 A_1-26.8 E_3 .
\end{aligned}
$$

But also $\Psi(P)\le A_1-4+16E_3$. Adding one tenth of this last inequality yields $1.1\Psi(P)\le30.8$, proving $\Psi(P)\le28$. This completes the theorem.

## 6. Preparations and a quantitative gap

Let $\Phi$ be the two-qubit Bell projector on $(|00\rangle+|11\rangle)/\sqrt2$ and $\rho(F)=F\Phi+(1-F)(I-\Phi)/3$. Vectorize a matrix $X$ as $\sum_{ij}X_{ij}|i\rangle_A|j\rangle_B$. A pure component of unit norm and Schmidt rank at most five has $\|X\|_F=1$ and $\operatorname{rank}X\le5$. Its probabilities in the product Bell basis, grouped by the number of nonidentity factors, are

$$
p_j(X)=\frac1{16}\sum_{\operatorname{wt}W=j}|\operatorname{Tr}(WX)|^2.
$$

These are measurement probabilities because the $W/4$ are orthonormal. In an ensemble for $\rho(F)^{\otimes4}$ the averages are $\binom4j F^{4-j}(1-F)^j$. For a rank-five projector $P$ containing the range of $X$,

$$
|\langle P/\sqrt5,X\rangle_F|^2=|\operatorname{Tr}X|^2/5\le1 .
$$

Averaging gives $16F^4/5\le1$. At $F=f$ every component must saturate, hence $X$ is $P/\sqrt5$ up to a phase. Thus $\mathbb E A_j=80\binom4j f^{4-j}(1-f)^j$. Write $x=1/f-1$. The required mean is

$$
\mathbb E\Psi=100x-110x^3-100x^4>28.22.
$$

For instance $0.337480<x<0.337481$ by raising $1+x$ to the fourth power and comparing with $16/5$. Use the lower endpoint in the positive term and the upper endpoint in the negative terms. Since (1) gives $\Psi\le32$ for every component, the probability outside the entire stated symmetry class exceeds

$$
 (28.22-U)/(32-U)>1/140 .
$$

For the restricted upper bound assume a component has invariant support on Alice. Extend that support to a rank-five invariant subspace by adding eigenvectors of the product unitary in its orthogonal complement. Let $P$ project onto this extension. If the support is on Bob instead, work with $X^\dagger$ and conjugate the product unitary, since Bob's reduction is $(X^\dagger X)^T$. This does not change the $p_j$.

The statistic $80(p_1-bp_3-cp_4)$ has range of length $400$ on the measurement outcomes. Its value on $P/\sqrt5$ is $\Psi(P)\le U$. Its expectation on $X$ therefore differs by at most $400\sqrt{1-|\operatorname{Tr}X|^2/5}$. Indeed the difference of the two pure-state density matrices has nonzero eigenvalues $\pm\sqrt{1-|\langle P/\sqrt5,X\rangle_F|^2}$ when distinct, by a two-dimensional calculation. Averaging and applying concavity bounds the ensemble statistic by

$$
 U+400\sqrt{1-16F^4/5}.
$$

For $f-10^{-10}\le F\le f$ this is below $U+0.012$ since $1-(F/f)^4\le4(f-F)/f$ and $f>1/2$. Yet the required statistic is above $28.22-1600\cdot10^{-10}$. To see the latter, couple four independent Bernoulli trials at the two fidelities using shared uniform random numbers. The probability of any change is at most $4|f-F|$. These two bounds contradict each other, proving the restricted gap.
