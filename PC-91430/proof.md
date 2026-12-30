# A further interval of corners for two rods driven by one force

Write $0<A<B$ for the two round trips, with $A/B$ irrational. Let $d=mA+nB$, $m,n\in\mathbb Z$, $T=A+B+d$ and
$$
\Delta=\min_{k\in\mathbb Z}|B-kA|>0.
$$
Use the cost and the normalized slope jump of [PC-91430](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91430),
$$
r_d=\frac{J'_-(d)-J'_+(d)}{J'_-(d)+J'_+(d)}.
$$

**Theorem.** If $3B<T<3B+\Delta$, then $(-1)^n r_d>0$. Thus every such time gives a corner. Both directions are dense throughout this interval, since even and odd $n$ separately give dense sets of $mA+nB$. At $T=3B$ the already known shared-row case gives $r_d<0$.

The [original note by Zhang and Cui](https://github.com/DelicateNorman/common-force-rods/blob/8bec70b80c0f3aaca8d736f57cf94e2498de1f4c/proof.md) proves a full signed-combination interval up to but excluding $3B$ in its §6. We use its §§4 and 8. Our chain variables will be the voltage increments between consecutive column vertices in §8.

## 1. Row voltages and column increments

Join $R_i$ to $C_j$ by a unit conductor exactly when $0\le iA+jB\le T$, with orientation from row to column. The extreme edges are $e=(0,0)$ and $f=(m+1,n+1)$. Write $P$ for orthogonal projection in edge $\ell^2$ onto the divergence-free currents. By (7) and §8 of the original note,
$$
r_d=P(f,e)/P(e,e),\qquad P(e,e)>0.
$$
For the strict window the two row vertices are distinct, since otherwise $T$ would be a multiple of $B$.

Every row meets a consecutive interval $[a,a+h-1]$ of columns, with $h=3$ or $4$. For column potentials $v_j$ use coordinates $u_j=v_j-v_{j+1}$. Take a separate coordinate $z_i$ for the difference between the row potential and the average $\bar v_i$ over its columns. The squared voltage norm is
$$
\sum_i h_i z_i^2+\langle u,Mu\rangle,\qquad
\langle u,Mu\rangle=\sum_i\sum_{j\text{ in row }i}(v_j-\bar v_i)^2.
$$
A row adds one of the following blocks beginning at gap $a$:
$$
H_3=\frac13\begin{pmatrix}2&1\\1&2\end{pmatrix},
\qquad H_4=\frac14\begin{pmatrix}3&2&1\\2&4&2\\1&2&3\end{pmatrix}.
$$
Indeed a row contributes the sum of all unordered squared pair differences divided by $h$. Each gap has a row starting there because $B>A$. The number is uniformly bounded by $1+B/A$. Hence $M$ is bounded and bounded below by a positive constant, using positive definiteness of both blocks.

These coordinates describe exactly the potential subspace $(I-P)\ell^2$. For $u,z$ square summable, integrate $u$ from any base point, then add $z_i$ to each row mean. The resulting finite-energy voltage has zero circulation around every finite cycle and is orthogonal to the divergence-free space by the four-edge spanning argument of §8 of the source. Conversely, any vector in $(I-P)\ell^2$ has zero circulation around all finite cycles. It integrates to vertex potentials on the connected graph. The energy identity and the local lower bound then give square-summable coordinates. No condition on the column potential at infinity is required.

For $h=4$, the first and last oriented edge voltages are respectively
$$
z_i-\tfrac14(3u_a+2u_{a+1}+u_{a+2}),\qquad
z_i+\tfrac14(u_a+2u_{a+1}+3u_{a+2}).
$$
The row of $e$ has length four starting at $0$. The row of $f$ has length four starting at $n-2$. Denote the positive coefficient vectors just displayed, placed at these two starts, by $s$ and $t$ respectively, omitting the minus sign at the first edge. The projected coordinate vectors $(I-P)\mathbf e_e,(I-P)\mathbf e_f$ represent edge evaluation in the voltage norm. Their inner product has no $z$ term because the rows are distinct. Consequently
$$
P(f,e)=\langle t,M^{-1}s\rangle . \tag{1}
$$

## 2. The width and the long rows

Let $\varepsilon=T-3B\in(0,\Delta)$. A row starts at $a$ just when
$$
x=iA+aB\in[0,B).
$$
It has four columns exactly for $0\le x\le\varepsilon$. Since $\Delta\le A/2$, at most one such row starts at a given $a$. Four-column starts cannot be neighbors. Otherwise two numbers in $[0,\varepsilon]$ would differ by $B$ modulo $A$. Write $w_a$ for the number of three-column rows starting at $a$.

For a four-column start $a$ both $w_a$ and $w_{a+1}$ are positive. Indeed $x+A<B$ since $\Delta\le B-A$ and $\varepsilon<\Delta$, so $x+A$ supplies a short row at $a$. At $a+1$ all rows starting there are short, and there is at least one. This strictness is needed for the link after elimination.

## 3. Removing the middle gaps

At every four-column start $a$ remove gap $a+1$. Its only neighbors are $a$ and $a+2$, both retained, since the starts are isolated. The diagonal and the two couplings are
$$
D=1+\tfrac23(w_a+w_{a+1}),\qquad
b=\tfrac12+w_a/3,\qquad c=\tfrac12+w_{a+1}/3 .
$$
The removed block is diagonal, so all eliminations are simultaneous bounded Schur operations. The new link between the two remaining ends is
$$
\tfrac14-bc/D=-\frac{w_a w_{a+1}}{9D}<0. \tag{2}
$$
All other links are between consecutive original gaps, and are positive. Thus, in order of the retained indices, the Schur complement $S$ is tridiagonal. Its lower bound follows by minimizing the original energy over the removed coordinates.

Conjugate $S$ by the signs $(-1)^j$ of the **original** indices, giving $K$. Every link is now strictly negative. For $\lambda>\|K\|$ the series
$$
K^{-1}=\lambda^{-1}\sum_{q\ge0}(I-K/\lambda)^q
$$
converges in norm. All entries in each summand are nonnegative and any two retained indices are joined by a finite path, so every entry of $K^{-1}$ is strictly positive.

## 4. The two endpoint voltages

At the first end the vector $(3,2,1)/4$ becomes, on gaps $a,a+2$,
$$
\left(\tfrac34-\tfrac{b}{2D},\tfrac14-\tfrac{c}{2D}\right)
=\left(\tfrac12+\tfrac{w_{a+1}}{6D},\tfrac{w_a}{6D}\right).
$$
At the last end the reverse vector becomes
$$
\left(\tfrac{w_{a+1}}{6D},\tfrac12+\tfrac{w_a}{6D}\right).
$$
All four weights are positive. The two middle gaps are different, as at most one four-column row has a given start and the two rows are distinct. Thus the direct cross term from the diagonal removed block is zero in (1). The reduced source lives on $0,2$ and the reduced receiver on $n-2,n$, even if a retained gap is shared. Conjugation leaves the former positive and gives the latter the common sign $(-1)^n$. Strict positivity of $K^{-1}$ proves the theorem.

The arithmetic width is a sufficient condition. At equality neighboring four-column starts can occur, so (2) alone does not give the sign for later times.
