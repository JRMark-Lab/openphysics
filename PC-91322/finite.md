# A finite-box test with an error bound for the stability threshold

This supplement uses the notation and equation numbers of the [main proof](proof.md). The sizes below are chosen to make the statement explicit. They can be very large.

Set
$$
 A_0=2^{30},\quad T_0=2^{2A_0},\quad R_0=A_0T_0 .
$$
Fix an integer $R\ge R_0$ and a rational $0<\delta\le1$. Define
$$
 A=\max(R+4,\lceil 2^{34}/\delta\rceil),\qquad
 T=2^{2A},\qquad G=AT,\qquad N=\lceil 2^{30}G^2/\delta\rceil .
$$
Let $\lambda_N$ be the least real parameter for which $H^\lambda\ge0$ in every particle sector of the **single box of length $N$**. This number is algebraic, for instance by the finite list of polynomial inequalities on principal minors.

**Proposition.** For the all-box threshold of the main proof,
$$
 \lambda_N\le\lambda_*\le\lambda_N+7\delta/8 .                  \tag{F1}
$$
More generally, if $|\lambda|\le3$ and $H^\lambda\ge\delta W_R$ in every sector at length $N$, then $H^\lambda\ge(\delta/8)W_R$ at all lengths. In particular a strict finite-box test at $\lambda=0$ suffices for the original dilute coefficient. We have not evaluated the finite test. The bound does not determine on which side of zero the threshold lies.

## 1. Constants in the localization estimates

Here are details ensuring that the choices above suffice. In (5) the first term can be bounded by $128\langle B\rangle$ and the second by $2048\langle B\rangle$. To see this, use the alternate factorization in [Kuang's two-body calculation](https://github.com/fykuang02/open-problem/blob/050bef9d1fa51f02db67c54406dfb4814b1e0de6/problems/PC-91322/README.md). Put $u=t^2$, $t=\cos(K/2)$, $z=2u-1$. In the center convention let $S$ be the right shift on the separation half-line, $\Pi$ the projection deleting the first coordinate, $f$ a fiber vector and $b_f$ its energy. For $u\le3/4$ set
$$
 P=I-\frac{t}{1+2u}S+\frac z2 S^2 .
$$
Expansion gives
$$
 b_f=2\|\Pi P f\|^2+2u|f_1|^2+|f_2|^2
       +2u[1-u-(1+2u)^{-2}]\|f\|^2 .
$$
The bracket is nonnegative since multiplying it by $(1+2u)^2$ gives $u(3-4u^2)$. We have $\|P-I\|\le1/(2\sqrt2)+1/2<7/8$, so
$u\|f\|^2\le64u\|P f\|^2\le32 b_f$. For $u\ge3/4$ the odd extension in the same reference gives $b_f\ge\|f\|^2/4$. Indeed the odd compression of the free convolution adds $-z$ at separation one. The remaining diagonal is $(2z-1,1,0,\ldots)\ge0$. Since $|1+e^{iK}|^2=4u$, this proves the first bound.

Let $\psi_{2j+1}=2^{-j}$ and $\psi_{2j+2}=0$. For $u\le3/4$ apply $(I-S^2/2)^{-1}$, of norm at most two, to get
$$
 \|f-\psi f_1\|\le2\big(\|\Pi P f\|+(|t|+u)\|f\|\big)
 \le25\sqrt{b_f}.
$$
Changing back to the anchor convention introduces relative phases $e^{ijK}$ on odd separations. Replacing these by $(-1)^j$ costs at most $2|t|\|f\|$ by $\sum_{j\ge0} j^2 4^{-j}\le1$. Thus the error is at most $37\sqrt{b_f}$. For $u\ge3/4$ the bound follows from $\|\psi\|<2$ and the gap. Squaring proves the claimed second bound.

In (7), (8), (9) one can consequently take $2048$, $1024$ and $2^{15}(B_1+1)^2$ respectively. For (7) singles cost at most $24Q$ and the two endpoint comparisons per pair cost at most $2\cdot4\cdot128 Q$. For (8) only the two side comparisons are needed. For (9) the error costs $4096 Q$ and the other term costs at most
$2\cdot12(B_1+1)^2\cdot1024 Q$ by $\sum_{d\ge1}(1+d)^2|\phi_d/\phi_1|^2<12$.

For the main localization (10) one may use the bound
$$
 2^{52}\big((\log T)^{-2}+A^{-2}\big)Q .                        \tag{F2}
$$
The same bound applies to the following second kind of localization. Cut the configuration at any subset of its gaps, using the products of sines for cut gaps and cosines for uncut gaps. Use the angles
$$
 \vartheta_i=g\!\left(\frac{\log(r_i/A)}{\log T}\right)
                    h(r_i/y_i),
$$
where $h$ rises linearly from zero at $1/3$ to one at $1/2$ and is constant outside this interval, and $r_i/\infty=0$. The function $g$ is as in (6). Use every subset of gaps for this second localization.

For clarity, we check the cost for both rules. At an endpoint of a hop changing the angle, write $l=y_i$ in (6) and $l=r_i$ for the cut rule. Then $l\ge A-4$, and $l$ plus the other gap is at most $5l$. For (6) this follows from $y_i\ge1+r_i$. For the cut rule one endpoint has $y_i<3r_i$, so at the other $y_i\le3r_i+16\le4r_i$. The change of $g$ is at most $8/(l\log T)$. When the other factor changes, at both endpoints
$$
             1+r_i\le y_i\le10(1+r_i).
$$
For the cut rule this uses $y_i\ge2r_i-12$ at both ends. For (6) use an endpoint with $y_i\le6(1+r_i)$ and the gap changes of at most four. The change of the other factor times $\pi/2$ is then at most $256/A$. For (6) use
$|\Delta[y_i/(1+r_i)]|\le44/(1+r_i)\le440/(A-4)$
and the slope $1/3$. For the cut rule use
$|\Delta[r_i/y_i]|\le8/(A-4)$ and the slope six.
Therefore the squared angle difference costs at most $128/(l^2\log^2 T)$ plus $2^{17}/A^2$ on the indicated event, with just the first term when the other factor does not change.

For each configuration and rank index at most 24 incident hops can affect its angle, since only the four relevant ranks or their immediate neighbors can move across one of them. Each triple span pays for at most two indices, so the sum of $1/l^2$ over affected indices, counted once each, is at most $50D$. By the charging argument of (10), the mean number of indices on the indicated event is at most
$(16+3\cdot2^{15}\cdot11^2)Q$. Here a single can be used twice, and a pair can be used at its own gap and its two neighboring gaps. The cosine identity and arithmetic-geometric mean bound of (10) now give (F2), even using a factor one before the sum of squared angle differences per incident hop.

In particular (F2) at $A_0,T_0$ is less than $Q/2$, so (11) holds with the $R_0$ above.

## 2. Excluding very long components

Take the cut rule of §1 with parameters $A,T$. In a fixed component every cut is at a gap larger than $A$. Every uncut gap $r_i\ge G$ has $y_i>2r_i$, since otherwise its angle would be $\pi/2$. Each existing neighboring gap is therefore cut with certainty, because its size exceeds $G$ and one of its neighbors has less than half its size. Such an uncut gap forms an isolated pair of particles. Thus each consecutive group of ranks between cuts is either a single spin, a pair, or has every internal gap less than $G$.

On each component the physical form agrees by zero extension with the sum of group forms, as the cuts exceed $R+2$. All interactions including $W_R$ are internal to groups, and no hop between supported configurations crosses a cut. Singles and pairs have nonnegative energy and no $W_R$. For a group of $m\ge3$ ranks, after freezing the outside groups, the vector is supported on configurations with
$$
                D\ge (m-2)/(4G^2)\ge m/(12G^2).                \tag{F3}
$$
The following estimates apply to this conditional vector, normalized when nonzero. We keep $D$ and $W_R$ internal to the group.

Partition the physical line into intervals of length $N$ with uniformly random integer offset modulo $N$. For each partition compress to sectors with fixed particle counts in each interval and use the length-$N$ hypothesis separately in each interval. This estimates the sum of the internal Hamiltonians. In comparing to the full group Hamiltonian, a nearest-neighbor attraction crosses an interval boundary with probability $1/N$. The missing distance-two diagonal is nonnegative. Each hop crosses with probability at most $2/N$, and among the at most $4m$ incident hops per configuration each has magnitude $1/2$. The arithmetic-geometric mean bound charges at most $4m/N$ in expectation for these hops. Thus the original $H$ is bounded below by the averaged internal sum of the corresponding $H$ forms minus $5m/N$.

Write $W_{\rm in}$ for the count using only triples in one interval at a time. Each counted bond has a witnessing triple with span at most $R+1$, so
$$
 (1-(R+1)/N)W_R\le\mathbb E W_{\rm in}\le W_R .
$$
Consequently the assumed $H^\lambda\ge\delta W_R$ in the single box gives
$$
 \langle H^\lambda\rangle
 \ge [\delta-(\delta+|\lambda|)(R+1)/N]\langle W_R\rangle-5m/N
 \ge(\delta/2)\langle W_R\rangle-5m/N.
$$
Independently, (7) and (11) imply
$$
 H^\lambda\ge D/4096-5W_R
$$
since $|\lambda|\le3$. Take a convex combination with weight $\delta/32$ on this last inequality. By (F3) and the choice of $N$, the positive $D$ term absorbs the error $5m/N$, and the coefficient left on $W_R$ is at least $\delta/4$. Summation over the groups therefore gives $H^\lambda\ge(\delta/4) W_R$ on each component of the cut localization.

## 3. Returning to the full state

Take as reference in (F2) the main proof's first decomposition, with separate energy $Q_0$. Let $\beta=2^{52}((\log T)^{-2}+A^{-2})\le2^{-15}\delta$. Adding the component estimates, and using (11), gives as inequalities of forms
$$
 H^\lambda\ge(\delta/4)W_R-\beta Q_0,\qquad
 Q_0\le2H^\lambda+10 W_R .
$$
Eliminating $Q_0$ proves $H^\lambda\ge(\delta/8)W_R$ without restrictions on length or sector.

Finally $-11/8\le\lambda_N\le2$ by the three-spin test and (11). Apply the proposition with $\lambda=\lambda_N+\delta$ to get nonnegativity at $\lambda_N+7\delta/8$ in all boxes. This proves (F1).
