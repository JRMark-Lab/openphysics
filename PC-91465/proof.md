# Quadrupole noise on symmetric spin marginals

## 1. Statements

Write $\mathcal H_m=\operatorname{Sym}^m(\mathbb C^2)$ and let $J_1,J_2,J_3$ be its spin generators, with $\hbar=1$. Thus $[J_a,J_b]=i\sum_c\epsilon_{abc}J_c$ and $\sum_a J_a^2=c_m I$, where $c_m=m(m+2)/4$. Define the quadrupole operators and channel by

$$
 S_{ab}=\tfrac12(J_aJ_b+J_bJ_a)-\tfrac{c_m}{3}\delta_{ab}I,\qquad
 Q_m(X)=\frac{6}{c_m(4c_m-3)}\sum_{a,b=1}^3 S_{ab}X S_{ab}\qquad(m\ge2).
$$

Let $L_m(X)=\sum_a J_a X J_a/c_m$ be the Landau–Streater channel. Denote the identity **map** by $\mathcal I$. Fix $7\le t<N$, $d=t+1$, and write $R$ for reduction from $N$ to $t$ symmetric qubits. For a state $\rho$ put $\sigma=R\rho$. The quantity in [PC-91465](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91465) is

$$
 A_t(\rho)=\frac{(\operatorname{Tr}\sqrt{\sigma})^2-1}{t}.
$$

**Theorem.** Put $D=N(N+2)$, $E=t(t+2)$ and

$$
 p_0=\frac{(D-E)(D-2E-3)}{D(D-3)}.
$$

1. For a convex mixture $\Phi=u\mathcal I+vL_N+wQ_N$, there exists a positive linear map $T$ on the entire local operator space with $R\Phi=TR$ exactly when
   $$
      u+v(1-E/D)+w p_0\ge0. \tag{1}
   $$
   In this case $T$ is a unital quantum channel and $A_t(\Phi(\rho))\ge A_t(\rho)$ for every parent state.
2. For $\Phi_\eta=(1-\eta)\mathcal I+\eta Q_N$, $0\le\eta\le1$, condition (1) holds simultaneously at every $7\le t<N$ exactly for $\eta\le880/999$. For every $s\ge0$, the channel $\exp[s(Q_N-\mathcal I)]$ also increases $A_t$ weakly on every input.
3. For **every** $0\le\eta\le1$, including $Q_N$ itself, the fidelity inequality holds if
   $$
      \|d\sigma-I\|_{\rm op}\le\frac1{13}. \tag{2}
   $$
   It is strict for $\eta>0$ and $\sigma\ne I/d$. The weak inequality under (2) also holds for all the mixtures in part 1, without imposing (1).

The threshold in part 2 is sharp for positive linear realization on the full local cone. The fidelity threshold on physical inputs could be higher. No assertion of a fidelity reversal is made.

## 2. Exact local action

Let $C_m(X)=\sum_a J_aXJ_a$ and $\mathcal D_m(X)=\sum_a[J_a,[J_a,X]]$. Then $C_m=c_m\mathcal I-\mathcal D_m/2$. In the Kraus sum for $C_m^2$ decompose $J_aJ_b$ into its scalar, antisymmetric and traceless symmetric parts. The three coefficient arrays are orthogonal in the two Cartesian indices. The scalar part contributes $c_m^2\mathcal I/3$ and the antisymmetric part contributes $C_m/2$, since $\sum_{a,b}\epsilon_{abc}\epsilon_{abf}=2\delta_{cf}$. Thus

$$
 \sum_{a,b} S_{ab}X S_{ab}
 =C_m^2(X)-C_m(X)/2-c_m^2 X/3 .
$$

Taking $X=I$ gives $c_m(4c_m-3)I/6$. This proves the normalization, unitality and trace preservation of $Q_m$. Its Kraus form proves complete positivity. The two Cartesian indices rotate by orthogonal matrices, so it is covariant. The same properties of $L_m$ follow directly from its definition.

With $B=m(m+2)$, expansion yields

$$
 L_m=\mathcal I-\frac{2}{B}\mathcal D_m,\qquad
 Q_m=\mathcal I-\frac{6}{B(B-3)}
      \mathcal D_m\big((B-1)\mathcal I-\mathcal D_m\big). \tag{3}
$$

Reduction commutes with spin rotations at the two sizes. Differentiating twice about each axis gives $R\mathcal D_N=\mathcal D_tR$. Comparing coefficients in (3) gives

$$
\begin{aligned}
 R L_N&=\big[(1-E/D)\mathcal I+(E/D)L_t\big]R,\\
 R Q_N&=T_Q R,\qquad T_Q=p_0\mathcal I+p_1L_t+p_2Q_t,\\
 p_1&=\frac{3E(D-E)}{D(D-3)},\qquad p_2=\frac{E(E-3)}{D(D-3)}.
\end{aligned} \tag{4}
$$

Here $p_1,p_2>0$ and $p_0+p_1+p_2=1$. If (1) holds, the resulting $T$ is a convex mixture of unital channels. In input and output eigenbases a positive unital trace-preserving map sends eigenvalues through a doubly stochastic matrix. Its entries are expectations of images of the input rank-one projectors in the output basis. Scalar concavity of the square root proves the desired inequality.

Also $T_Q-\mathcal I=p_1(L_t-\mathcal I)+p_2(Q_t-\mathcal I)$. Its exponential at time $s$ is a Poisson mixture of powers of $(p_1L_t+p_2Q_t)/(p_1+p_2)$ with mean $s(p_1+p_2)$. Likewise the parent exponential is a Poisson mixture of powers of $Q_N$. Equation (4) intertwines the exponentials, proving the continuous-time assertion.

## 3. Necessity of the sign and the uniform constant

The linear realization in (4) is unique. Every coherent projector on $\mathcal H_t$ is the reduction of a coherent projector on $\mathcal H_N$. These local projectors span the operator space. Indeed, a matrix orthogonal to all of them has zero expectation on $(|0\rangle+z|1\rangle)^{\otimes t}$ for every complex $z$. The coefficients of $\bar z^i z^j$ are its Dicke-basis entries times nonzero binomial factors, so it vanishes.

For every $t\ge7$ there is a unit vector $\psi$ for which $\langle J_a\rangle_\psi=0$ and $\langle S_{ab}\rangle_\psi=0$ for all $a,b$. Here is a construction. Choose a probability distribution on

$$
 \{0,3,6,\ldots,M\},\qquad M=3\lfloor t/3\rfloor,
$$

with mean $t/2$ and variance $t(t+2)/12$. Indeed the distribution on the two nearest grid points bracketing $t/2$ has variance at most $9/4$ (use a point mass if possible). The distribution on the two endpoints with the same mean has variance

$$
 \frac t2(M-t/2)\ \ge\ \frac{t(t-4)}4\ \ge\ \frac{t(t+2)}{12}.
$$

Mix the two distributions at that fixed mean. Use the square roots of the probabilities as amplitudes in the normalized Dicke basis, where $J_z$ has eigenvalues $t/2-j$. The spacing kills expectations of terms shifting the Dicke index by one or two. Thus the mean spin vanishes and the symmetric second moments are diagonal, with equal $x,y$ entries. The $z$ entry is $c_t/3$ by the variance, so the Casimir identity fixes the other two at the same value.

For $P=|\psi\rangle\langle\psi|$, it follows that $\operatorname{Tr}P L_t(P)=\operatorname{Tr}P Q_t(P)=0$. The expectation $\operatorname{Tr}P T(P)$ equals the left side of (1). A negative sign therefore excludes **every** positive linear realization. The witness tests the full local cone. It need not be a reduction of a physical parent.

To minimize $p_0$, for $D\ge120$ use

$$
 -p_0=\frac{(D-E)(2E+3-D)}{D(D-3)}
 \le\frac{(D+3)^2}{8D(D-3)}
 \le\frac{123^2}{8\cdot120\cdot117}<\frac{119}{880}.
$$

The first inequality maximizes a quadratic in $D-E$, and the middle expression decreases with $D$ by dividing numerator and denominator by $D^2$. For $N=9$, $t=7,8$ give $-p_0=1080/9504,1216/9504$, respectively. For $N=8,t=7$ one gets $-p_0=833/6160=119/880$. The witness then has probabilities $(2/9,7/18,7/18)$ at $0,3,6$. The least possible identity coefficient for $\Phi_\eta$ is consequently $1-999\eta/880$.

## 4. A direct fidelity estimate beyond positivity

Write $T_\eta=(1-\eta)\mathcal I+\eta T_Q$ and $X=d\sigma$, $Y=T_\eta X$. The signed identity coefficient is at least $-119/880$. The other coefficients are nonnegative and all three sum to one. Since a unital positive map contracts the operator norm on Hermitian inputs, (2) gives

$$
 \|Y-I\|_{\rm op}\le (1+2\cdot119/880)/13<1/10 .
$$

The superoperator $T_\eta$ is self-adjoint for the Hilbert–Schmidt inner product. Its eigenvalues are at most one by (4), since $L_t,Q_t$ are self-adjoint unital trace-preserving channels and their eigenvalues are at most one. For a lower bound, use (3) with $\mathcal D_t$ and the parent parameter $D$. Completing the square in this self-adjoint operator shows that every eigenvalue of $T_Q$ is at least

$$
 1-\frac{3(D-1)^2}{2D(D-3)}
 \ \ge\ 1-\frac{3\cdot79^2}{2\cdot80\cdot77}>-\frac{13}{25}.
$$

The fraction decreases for $D\ge80$ since $(D-1)^2/[D(D-3)]=1+(D+1)/[D(D-3)]$. The same lower bound holds for $T_\eta$. Consequently

$$
 \|Y-X\|_2^2\le\frac{38}{25}\mathcal E,\qquad
 \mathcal E=\operatorname{Tr} X(X-Y)\ge0, \tag{5}
$$

where $\|\cdot\|_2$ is the Hilbert–Schmidt norm. This follows on each eigenspace by $(1-\lambda)^2\le(38/25)(1-\lambda)$.

For $f(x)=\sqrt x$, put

$$
 a=\frac1{4(14/13)^{3/2}},\qquad b=\frac1{4(9/10)^{3/2}}.
$$

On the input spectral interval $-f''\ge a$. On the interval containing both spectra $-f''\le b$. In an eigenbasis of $X$, write $X=\sum_i x_iP_i$ with rank-one $P_i$ and $b_{ij}=\operatorname{Tr}P_i T_\eta(P_j)$. This matrix is symmetric with row sums one. Its **off-diagonal** entries are nonnegative by (4), even if the diagonal entries have either sign. Therefore

$$
\begin{aligned}
 \operatorname{Tr} f'(X)(Y-X)
 &=-\tfrac12\sum_{i,j} b_{ij}(f'(x_i)-f'(x_j))(x_i-x_j)\\
 &\ge\tfrac a2\sum_{i,j} b_{ij}(x_i-x_j)^2=a\mathcal E.
\end{aligned}
$$

The scalar inequality $f(y)\ge f(x)+f'(x)(y-x)-b(y-x)^2/2$, summed with the squared overlaps of the two eigenbases, now gives

$$
 \operatorname{Tr}\sqrt Y-\operatorname{Tr}\sqrt X
 \ \ge\ a\mathcal E-\tfrac b2\|Y-X\|_2^2
 \ \ge\ (a-19b/25)\mathcal E .
$$

Here $a/b=(117/140)^{3/2}>19/25$ by squaring. If $\eta>0$, the $L_t$ term in (4) has positive weight. Vanishing of $\mathcal E$ then forces $\operatorname{Tr}X(X-L_t X)=0$, which equals $\sum_a\|[J_a,X]\|_2^2/(2c_t)$. Irreducibility makes $X$ scalar. This proves strictness. Finally, concavity of $\operatorname{Tr}\sqrt{\cdot}$ transfers the weak inequality to mixtures of the identity, $L_N$ and $Q_N$. This concavity follows from scalar Jensen in an eigenbasis of the mixture.
