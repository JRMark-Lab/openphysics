# Four static traps on an odd quantum ring

## The answer

Take unit hopping on the odd cycle of length $N$, with time evolution $i\dot\psi=H\psi$ and
$$
 H=A-i\Gamma,\qquad (A\psi)_x=\psi_{x-1}+\psi_{x+1}.
$$
The real diagonal $\Gamma$ has four strictly positive entries at distinct sites and vanishes elsewhere. Optimize the smallest amplitude width $-\Im\lambda$ over positions and strengths, with no budget. For the resulting supremum $G_4(N)$,
$$
 \boxed{\displaystyle \lim_{\substack{N\to\infty\\N\ {\rm odd}}}N^{15/7}G_4(N)
       =2\pi^2\left(\frac{16384}{35}\right)^{1/7}.}
$$

Write $n=N^{1/7}$, $\delta=2\pi^2 n^{-15}$, and measure widths in units of $\delta$. Throughout, constants in estimates may depend on a fixed positive lower bound for the scaled minimum width. Subsequences may be taken in all limiting arguments.

The [proposal by Zhang and Cui](https://github.com/DelicateNorman/slowest-quantum-ring-mode/blob/ea26cbd25eb1378fb8d082e5305556edfc1796bb/proof.md) proves the order law. [Xie's constrained result](https://github.com/zqxie77/physics-commons/blob/9e74f9cb451c251d2895cc50944304d6cf7751cb/solutions/zqxie77/PC-91479/submission/proof.md) identifies a half-ring doublet and gives two arithmetic tests for a lower bound. We use their trial-wave, localization and propagation ideas. All estimates needed here are proved below.

The point of the calculation is that an exceptionally short lattice vector is allowed. It is the same low harmonic in three different tests. A nearly equal pair of long arcs can share its spectral weight between two modes. All growing harmonics obey the sharper, single-mode cost bound, even when a short arc can carry substantial mass. For the converse construction we retain the common exceptional vector while moving the other directions of two lattices independently in the limit.

## 1. Real trial waves and spectral packets

We may change the sign of one closing bond of $A$. Indeed conjugation of the eigenvalue equation, multiplication by $(-1)^x$, and negation of the eigenvalue after conjugation exchange the two boundary signs on an odd cycle. This sends $\lambda$ to $-\bar\lambda$ and preserves widths. We can move the sign to any bond by a diagonal sign change.

For $E$ real, a real unit vector $f$ with $(E-A)f$ supported on traps has cost
$$
 c(f)=\langle f,\Gamma f\rangle+\sum_{j\ {\rm trap}}\frac{|((E-A)f)_j|^2}{\gamma_j}.
$$
Write $R(z)=(z-H)^{-1}$. For $s>0$,
$$
 -\Im\langle f,R(E+is)f\rangle\ \ge\ \frac1{s+c(f)}. \tag{1}
$$
In fact $-\Im R=R^*(\Gamma+sI)R$. In $1=\langle(E+is-H)^*f,Rf\rangle$ use the inverse weight on the first factor. Its squared norm is at most $s+c(f)$ since the real and imaginary parts separate. The same bound applies with extra cost $\Delta E^2/s$ if the energy is changed by $\Delta E$ and the original residual is supported at zeros of $f$.

For fixed $L\ge1$,
$$
 -\delta\Im\operatorname{tr} R(E+iL\delta)\le C/L \tag{2}
$$
for all sufficiently large $N$, uniformly in $E$, with $C$ independent of fixed $L$. The free and trapped resolvents have norm at most $1/(L\delta)$ and differ by rank at most four. On either free frequency grid at most $C(1+N\sqrt r)$ eigenvalues are in any interval of length $r$ by the quadratic edge behavior of cosine. Summing the free Poisson kernel on dyadic shells starting at $L\delta$ gives the bound since $N\sqrt{L\delta}=o(1)$.

Call the eigenvalues within $L\delta$ of $E$ a packet, counted with algebraic multiplicity. By (2) the count is bounded independently of fixed $L$. At height $\tau\delta$ with $0<\tau\le L$, the contribution from outside this packet to $-\delta\Im\operatorname{tr} R$ is at most $4C/L$. Indeed outside the packet the squared distance from $E+iL\delta$ is at most four times that from $E+i\tau\delta$. Each eigenvalue inside contributes at most $1/(T+\tau)$ when all widths are at least $T\delta$. Thus if every fixed packet has eventually at most $k$ eigenvalues,
$$
 \liminf c(f)/\delta\ge T/k \tag{3}
$$
by (1), first sending $L$ to infinity and then $\tau$ to zero. With just the absolute packet count we can already exclude any trial of cost $o(\delta)$.

### A limiting scalar pole

We will also use the following fact. If for fixed $\Im\zeta>0$ we have
$$
 \delta\langle f,R(E+\delta\zeta)f\rangle\ \longrightarrow
 \frac1{\zeta+i c},\qquad 0\le c<\infty, \tag{4}
$$
throughout the upper half-plane, there must be eigenvalues with $(\lambda-E)/\delta\to-i c$. Here $E$ and $f$ can vary with $N$.

To see this, work on any subsequence and extract the finitely many scaled eigenvalues in a large fixed disk, using (2). Choose a radius $D>c+1$ inside this disk, separated from all their limits. On $|\zeta|=D$ the scalar function on the left of (4) is bounded by $C_D/|\Im\zeta|$ off the real axis. Only the lower half needs proof. Put $z=E+\delta\zeta$, $h=-\Im z>0$, $S=(z-H^*)^{-1}$ and $U=I+2i\Gamma^{1/2}S\Gamma^{1/2}$. Then
$$
 R(z)=S-2iS\Gamma^{1/2}U^{-1}\Gamma^{1/2}S.
$$
The identity $\Im S=S^*(hI+\Gamma)S=S(hI+\Gamma)S^*$ gives $\|S\|\le1/h$, both one-sided weighted norms at most $1/\sqrt h$, and $U^*U\le I$. Hence
$$
 \|U^{-1}\|^2\le |\det U|^{-2}
 =\prod_{j}\left(1+\frac{4|\Im\zeta| y_j}{|\zeta-x_j+i y_j|^2}\right),
 \qquad x_j-i y_j=(\lambda_j-E)/\delta .
$$
The log of the product is bounded by a constant times $\sum_j (1+y_j)/(x_j^2+(1+y_j)^2)$ by the separation on the circle and the triangle inequality far away. This sum is bounded by (2).

Multiply the scalar function by $(\zeta^2-D^2)$ and by the monic polynomial of all scaled eigenvalues inside the circle, counting multiplicities. This removes all poles inside and supplies a uniform boundary bound, including the two real points by continuity. A subsequential holomorphic limit exists in the disk by the maximum principle and normal families. On the upper half it equals the limiting polynomial times $(\zeta^2-D^2)/(\zeta+i c)$. Holomorphy forces the limiting polynomial to vanish at $-ic$. This proves the fact on every subsequence. In particular $c\ge T$ under the width lower bound.

## 2. Geometry forced by a positive scaled width

Suppose the minimum width is at least $T\delta$ for some fixed $T>0$. Order the strengths decreasingly as
$$
 g_0,\quad g_1,\quad y n^{-4},\quad b n^{-6}.
$$
Then $g_1,y,b$ are bounded above and away from zero. There is no such upper assumption on $g_0$. Here are the localization details, following §1 of Xie's argument.

Index the four strengths from 0 and put $(w_1,w_2,w_3)=(4,2,1)$ and $(g_2,g_3)=(y,b)$. On a macroscopic gap of length $L\asymp N$ between consecutive members of the first $j+1$ sites use the normalized sine $\sqrt{2/L}\sin(\pi q x/L)$ from one endpoint, zero off the gap, with $E=2\cos(\pi q/L)$. The residual at the endpoints has absolute value $\sqrt{2/L}|\sin(\pi q/L)|$. Thus its cost divided by $\delta$ is at most a constant times
$$
 (q/n^{w_j-1})^2/g_j+
 \sum_{l>j\ {\rm inside}}g_l n^{2w_l}\|q\alpha_l\|_{\mathbb Z}^2, \tag{5}
$$
where $\alpha_l$ is the fractional position and $\|\cdot\|_{\mathbb Z}$ denotes distance to an integer. The harmonics here are $o(N)$. Subdivision into $K_l$ boxes per coordinate gives $1\le q\le\prod K_l$ with each distance at most $1/K_l$ by differencing multiples. Starting at $j=3$ and descending, use a longest gap and $K_l=\lceil M n^{w_l}\rceil$ for fixed large $M$. If $g_j\to\infty$, the first term vanishes since $\sum_{l>j}w_l=w_j-1$ and later $g_l$ are bounded. The rest is $O(M^{-2})$, contradicting (3) with the absolute packet bound.

Conversely take the full periodic sine $\sqrt{2/N}\sin(2\pi qx/N)$ starting at the strongest site. Only the sum in (5) remains, with all three other sites and phases $2x_l/N$. If any $g_l\to0$, use counts asymptotic to $n^{w_l}/(2M^2)$ there and $M n^{w_i}$ elsewhere. Their product is below $N$ and oddness ensures normalization. This again contradicts (3) by making $M$ large. Finally any macroscopic gap missing one weaker site in (5) is impossible since the box product then has smaller order than $n^{w_j-1}$.

Consequently the strongest pair has a short empty arc of length $u=o(N)$, and the third site and weakest site are on the complementary arc. For the first three sites there is only one macroscopic gap, containing the weakest site. After reflection and translation name the sites in order
$$
 0,\quad u,\quad v,\quad w,\qquad
 v=o(N),\qquad \gamma_v=y n^{-4},\quad\gamma_w=b n^{-6}. \tag{6}
$$
Either order of the two largest strengths is possible. In fact the first sine on the two empty short arcs gives
$$
 u=O(n^5),\qquad v-u=O(n^{19/3}).
$$
Their costs are $O(u^{-3})$ and $O(n^4(v-u)^{-3})$ respectively when length is at least two. Put $g=(g_0^{-1}+g_1^{-1})^{-1}$. Pass to positive finite limits for $g,y,b$, using the same letters for limits when taking inequalities.

## 3. How many modes can use a trial wave?

Write $E=2\cos t$ with $t>0$ and $m=Nt/\pi$, in the applications $m$ bounded below and $t\le\pi/2$. For any fixed packet, Schur triangularization with this packet first gives orthonormal columns $p$ in its invariant subspace with
$$
 \langle p,\Gamma p\rangle=O(\delta),\qquad
 \|(E-H)p\|=O(\delta).
$$
Indeed the diagonal dissipations are the widths, and every off-diagonal entry above the diagonal within the packet is bounded by twice the geometric mean of the two widths by positivity of the dissipation and triangularity. The packet size is bounded. These same estimates hold for $p=\delta R(E+\delta\zeta)f$ at any fixed $\Im\zeta>0$, by the resolvent identity in §1. Here $\|p\|=O(1)$.

Scale the wave as $\chi=\sqrt{N/2}\,p$. The bounds at the strong sites, $v$ and $w$ are respectively $O(n^{-4}),O(n^{-2}),O(n^{-1})$. On an arc, measured from its initial vertex, the free recurrence gives
$$
 \chi_j=\chi_0\cos(jt)+d\sin(jt)
 +\sum_{0<l<j\ {\rm trap}}\frac{i\gamma_l\chi_l}{\sin t}\sin((j-l)t)
 +O(1/(nm)). \tag{7}
$$
Use a sign lift if the arc crosses the chosen closing bond. The error follows by convolution with the sine solution since the scaled residual has $\ell^1$ norm $O(N\delta)$ and $\sin t\gg m/N$ (here and below $\gg$ means a constant lower bound on the ratio). The jumps at $w,v$ and the smaller of the two largest strengths are respectively $O(1/m),O(n/m),O(n^3/m)$. Propagation of the pair of cosine and sine coefficients is a rotation between jumps, with the same aggregate error bound for its second component by cosine convolution.

When $m$ stays bounded, a short gap has uniformly small amplitudes by (7) and its endpoint bounds. Indeed the ratio of every intermediate sine to the full-gap sine is bounded when the total angle tends to zero. On a macroscopic gap the sine coefficient is bounded by normalization, since the mean square of the sine has a positive limit along convergent lengths and frequencies. Thus the packet has at most two eigenvalues for large $N$. Each column is, up to $o(1)$ in the original norm, in the span of one sine on each macroscopic gap. Orthonormality prevents more columns. An arc whose end sine stays away from zero can also be discarded.

This gives the edge bound
$$
 T\le 8/b . \tag{8}
$$
Use a first Dirichlet sine on the longer arc incident to $w$. Its length fraction tends to $\ell\ge1/2$ and its cost divided by $\delta$ tends to $1/(b\ell^3)$. For $\ell>1/2$ the other arc vanishes in fraction or has end sine bounded away from zero, so (3) applies with $k=1$. For $\ell=1/2$ consider the first Dirichlet energies $E_1,E_2$ on both arcs. If $|E_1-E_2|/\delta\to\infty$, the end sine of the second arc at the first energy has modulus much larger than $1/n$ by the mean value theorem at frequency of order $1/N$. By (7) its coefficient is $o(1)$, giving the same conclusion. Otherwise take $|E_1-E_2|\le C_0\delta$ along a subsequence. The two trial waves are orthonormal. Sum their bounds (1) at common energy $E_1$ and height $\tau\delta$. Use packet count two, let $L\to\infty$ as in (3), and obtain
$$
 \frac1{\tau+8/b}+\frac1{\tau+8/b+C_0^2/\tau}
 \ \le\ \frac{2}{T+\tau}.
$$
Comparing the terms of order $\tau^{-2}$ as $\tau\to\infty$ proves (8).

When $m\asymp n$ or $m/n^3$ is bounded below by a positive constant, the packet has at most **one** eigenvalue. For $m\to\infty$ each macroscopic free arc has mean squared sine $1/2+o(1)$, since the oscillatory sum is $O(1/\sin t)$. Starting on such an arc, propagation past $w$ costs $o(1)$, so the entire long path from $v$ through $w$ to $N$ is described by a single sine to uniform error $o(1)$, its initial cosine coefficient being small. Crossing $v$ costs $O(1)$ in the stated ranges. Amplitudes on $[u,v]$ are therefore bounded. On $[0,u]$, if $m\asymp n$ use $tu=o(1)$ and interpolation. In the other range enter this arc through the site of strength $g_1$ with a bounded jump. Thus both short arcs have negligible mass. The same orthonormality argument proves the assertion.

### Intermediate growing frequencies

Two ranges remain where a short arc might carry mass. In each use a normalized Dirichlet sine $f$ of harmonic $q$ on a path of length $L\sim N$, with $t=\pi q/L$, cost $O(\delta)$, and a strong site as the starting endpoint.

* For $q\to\infty$, $q/n\to0$ use the path from $N$ through $w$ to $v$.
* For $q/n\to\infty$, $q/n^3\to0$ use the path from $N$ to $u$ through $w,v$.

The endpoint residual cost is $o(\delta)$ in either range. At each internal trap the sine is $O(n^{-1})$ at $w$ and $O(n^{-2})$ at $v$ when included, by the trial cost. For $p=\delta R(E+\delta\zeta)f$, (7) gives
$$
 \chi_j=d\sin(jt)+o(1)
$$
uniformly on the path, with $d=O(1)$ by normalization. At $w$ the error is $o(n^{-1})$. At $v$ in the second range it is $o(n^{-2})$ since the jump from $w$ is $O(1/q)$ multiplied by a sine of size $O(n^{-1})$ by subtraction of the two near-node phases. The initial cosine term and recurrence error obey these bounds as well.

It follows that $\langle f,p\rangle=d+o(1)$ and
$$
 \langle f,\Gamma p\rangle/\delta
 =\langle f,p\rangle\,\langle f,\Gamma f\rangle/\delta+o(1).
$$
Here the normalization factor $\sqrt{L/N}$ in both overlap comparisons tends to one. The term $\langle(E-A)f,p\rangle/\delta=o(1)$ by weighted Cauchy–Schwarz at the endpoints. Projecting $(E+\delta\zeta-H)p=\delta f$ onto $f$ gives
$$
 1=\left(\zeta+i\frac{\langle f,\Gamma f\rangle}{\delta}\right)\langle f,p\rangle+o(1).
$$
This gives (4) with $c=\lim c(f)/\delta$ on every convergent subsequence. Thus the trial cost divided by $\delta$ has lower limit at least $T$ in both ranges, even in the presence of other modes on the short arcs.

## 4. Three necessary lattice inequalities

Put
$$
 \alpha=\frac{w-v}{N-v},\quad
 \beta=\frac{v-u}{N-u},\quad \xi=\frac{w-u}{N-u}.
$$
Use the following lattices. All displayed integer variables run over $\mathbb Z$.
$$
\begin{aligned}
 A_n&=\left\{\left(\frac{q}{n\sqrt y},\sqrt b\,n(q\alpha-l)\right)\right\},\\
 B_n&=\left\{\left(\frac{q}{n^3\sqrt g},\sqrt y\,n^2(q\beta-k),\sqrt b\,n(q\xi-l)\right)\right\},\\
 C_n&=\left\{\left(\sqrt g\,n^4(qu/N-j),\sqrt y\,n^2(qv/N-k),\sqrt b\,n(qw/N-l)\right)\right\}.
\end{aligned} \tag{9}
$$
Their covolumes are $\sqrt{b/y},\sqrt{yb/g},\sqrt{gyb}$. For the last formula the vector $(u,v,w)$ must have order $N$ modulo $N$. Otherwise a full-ring sine based at 0 vanishes at all traps for some integer $1\le q<N$ with $qu,qv,qw$ all divisible by $N$, giving a dark mode with one of the two boundary signs. In $C_n$ take representatives $|q|\le (N-1)/2$. For bounded nonzero vectors the corresponding $q$ is nonzero in each test, and we may reverse sign.

**Cost rule.** For every bounded sequence of nonzero lattice vectors the lower limit of the squared norms is at least $T/2$. If $|q|\to\infty$, the lower limit is at least $T$.

For $A_n$ use the first path of §3, and for $B_n$ the second path. Their costs divided by $\delta$ equal the squared norms plus $o(1)$, by the endpoint residual calculation, $L/N\to1$, and the small-angle sine expansion at the internal nodes. For $C_n$ use the full wave $\sqrt{2/N}\sin(\pi q x/N+\varphi)$ on the periodic or antiperiodic ring as appropriate. Write $\rho=\pi(qu/N-j)$ and choose
$$
 \varphi=-\frac{\gamma_u}{\gamma_0+\gamma_u}\rho .
$$
The weighted quadratic costs at the two strong traps then sum to $g\rho^2$ before the normalization, and the sine expansion has relative error $O(n^{-8})$ there even for unbounded $g_0$. The shift $O(n^{-4})$ is negligible at $v,w$. This gives the third cost. For bounded $q$ apply (3) with $k=2$ to any of the three trials. In the growing ranges with packet count one apply (3) directly.

For the other growing ranges one may reduce tests without increasing squared norm by more than $o(1)$. From $C_n$ with $q=o(n^3)$ use $q'=q-j$ in $B_n$. It equals $q(1-u/N)+O(n^{-4})$, so $q'\sim q$. The two phases change modulo integers by $O(n^{-4})$ since $qu/N=j+O(n^{-4})$. The first coordinate of $B_n$ tends to zero. From $B_n$ with $q=o(n)$ use $q'=q-k$ in $A_n$. It equals $q(1-\beta)+O(n^{-2})$ and $q'\alpha=q\xi-k+O(n^{-2})$. Again the new first coordinate vanishes. The two intermediate-frequency estimates of §3 now give the rule after taking subsequences.

**Only one exceptional direction.** Two independent bounded vectors with bounded $q$ in the same lattice are impossible for large $n$. Take their integer combination cancelling $q$. All coordinates are bounded but each remaining coordinate is an integer multiple of a factor tending to infinity, or zero. Hence the combination is zero. Thus at any fixed cutoff strictly below $\sqrt T$ all nonzero vectors lie on one line eventually, by the cost rule and subselection.

### A packing estimate

In units where all nonzero lengths are at least $1$ except possibly along one line and the shortest length is at least $1/\sqrt2$, squared covolume is at least $7/16$ in dimension two and $5/16$ in dimension three.

Indeed take a shortest vector of length $t\le1$ (rescale down to shortest length one if necessary). This vector is primitive. Orthogonal projection along it yields a lattice with covolume equal to the original covolume divided by $t$. In dimension two the projected generator lifts with height at most $t/2$, giving squared covolume at least $t^2(1-t^2/4)\ge7/16$.

In dimension three take a reduced basis $a,d$ of the projected plane lattice with $|a|\le|d|$ and $0\le a\cdot d\le|a|^2/2$. This follows by taking a shortest primitive vector and reducing the complementary generator by multiples of it, then choosing sign. The triangle with vertices $0,a,d$ is nonobtuse. The three lift distances in height modulo $t$ are $h_i\in[0,t/2]$, with sum at most $t$ by following the three points around the circle. Thus $s=\sum h_i^2\le t^2/2$. The projected squared sides are at least $1-h_i^2$. Four times squared parallelogram area at squared sides $X_i$ equals
$$
 2\sum_{i<j} X_i X_j-\sum_i X_i^2 .
$$
It is coordinatewise nondecreasing along the straight segment from $1-h_i^2$ to the actual squared sides, since both endpoint triples satisfy the linear nonobtuse inequalities $X_i\le X_j+X_k$. At the lower triple the expression is
$$
 3-2s+s^2-2\sum h_i^4
 \ \ge\ 3-(2+t^2/2)s+s^2\ \ge\ 3-t^2 .
$$
The squared covolume is at least $t^2(3-t^2)/4\ge5/16$.

Apply this estimate with unit length $\sqrt{T-\varepsilon}$ in (9), then let $\varepsilon\downarrow0$. Together with (8) this gives
$$
 b/y\ge7T^2/16,\qquad yb/g\ge5T^3/16,\qquad gyb\ge5T^3/16,\qquad b\le8/T.
$$
Hence $yb\ge5T^3/16$, and
$$
 T^7\le16384/35. \tag{10}
$$
This bounds the limsup of suprema, since any strict violation would supply an infinite sequence of actual designs above a fixed larger $T$.

## 5. Matching designs and the low-frequency test

For the rest of the proof fix
$$
 T=(16384/35)^{1/7},\qquad
 b=8/T,\qquad y=16b/(7T^2),\qquad g_0=g_1=2,\qquad g=1 .
$$
Thus $yb=5T^3/16$. Choose $u$ a power of two in $[n^{7/4},2n^{7/4}]$. This makes $u$ invertible modulo every odd $N$. Take $v$ odd in $[n^{9/2},2n^{9/2}]$. Choose an even integer $K$ nearest to $bn/2$ and initially impose, for fixed $\epsilon\in(0,1)$,
$$
 \left|w-v-(N-v)\left(\frac12+\frac1{2K}\right)\right|\le\epsilon n^5 .
 \tag{11}
$$
All positions are integer sites. The sorted order (6) holds for large $N$.

In §6 we will obtain choices with $\epsilon\to0$ slowly, and with both $B_n,C_n$ tending to lattices whose only nonzero vectors of squared norm below $T$ are
$$
 \pm e,\qquad e=(0,0,2/\sqrt b),\qquad |e|^2=T/2 .
$$
The vectors labeled by $q=2$ in both tests tend to $e$. Indeed $n^2 v/N\to0$, $n^4 u/N\to0$ and $n(\alpha-1/2)\to1/b$. For bounded $A_n$ vectors with $q\to\infty$ the limiting squared cost is at least $T$ when $\epsilon\to0$. To see this, $q=O(n)$ and
$$
 \alpha=\tfrac12+\tfrac1{2K}+o(n^{-2}).
$$
If $q$ is even it must be within $O(1)$ of a positive multiple of $2K$ to give bounded last coordinate. The first squared term alone has lower limit at least $b^2/y$. If $q$ is odd it must be within $O(1)$ of a positive odd multiple of $K$. Since $K$ is even the distance is at least one. Hence
$$
 \liminf\big((q/n)^2/y+b n^2\|q\alpha\|_{\mathbb Z}^2\big)
 \ \ge\ b^2/(4y)+1/b=7T/8+T/8=T. \tag{12}
$$
The same lower bound for growing $q$ holds in $B_n,C_n$ once the stated convergence is proved. A bounded sequence of vectors in convergent lattices has, after extraction, a fixed integer representation in convergent bases. In particular two distinct vectors cannot converge to the same point. The two exceptional limits are already occupied by $q=\pm2$.

## 6. Attaining both three-dimensional lattice bounds

### 6.1 Target and topology

Both covolumes are $\sqrt{yb}$. A suitable target lattice $\mathcal D$ has basis $e,(a,|e|/2),(d,|e|/2)$, using plane vectors $a,d$ with
$$
 |a|^2=|d|^2=7T/8,\qquad a\cdot d=3T/8 .
$$
Its squared covolume is $5T^3/16$. In the plane the form on integers $i,j$ is $T[4(i^2+j^2)+3(i+j)^2]/8$. Thus for $i^2+j^2\ge2$ it is at least $T$ and for $i^2+j^2=1$ the lift adds at least $T/8$. Pure multiples of $e$ have the claimed exception.

Use the usual topology of convergence of bases up to integer basis changes on fixed-covolume lattices. We recall the compactness facts used below. A positive lower bound on shortest length gives relative compactness. Indeed a shortest vector has a uniform upper bound by comparing a ball's volume with a fundamental cell (two points coincide modulo the lattice). Project along this primitive vector. The projected covolume is bounded above and below and the projected minimum is at least $\sqrt3/2$ times the shortest length by taking lifts of height at most half that length. Induct on dimension and lift the bounded bases. A convergent subsequence of the resulting matrices is still nonsingular by its determinant. These spaces are locally compact second-countable metrizable spaces, as is also seen from the basis matrices modulo the discrete integer basis changes. We use ordinary weak compactness of tight probability laws and the open-set lower bound for weak convergence.

For fixed $\epsilon$, take $v$ uniformly on its odd choices and, conditional on $v$, $w$ uniformly on (11). We show that in any subsequential limiting law the pair $(\mathcal D,\mathcal D)$ belongs to the support. All probability estimates below refer only to the finite sets of sites just specified.

### 6.2 No extra bounded vectors in the vertical plane

Use a fixed length cutoff $M>0$ and a small $\rho>0$. In each lattice, apart from multiples of its displayed vector tending to $e$, the probability of a nonzero vector of length at most $M$ and first coordinate of modulus at most $\rho$ is at most
$$
 C_{M,\epsilon}\rho+o(1). \tag{13}
$$
We give the counting details since thin congruence classes could otherwise constrain the support.

In $B_n$ the relevant indices satisfy $1\le q\le\rho n^3$ up to sign. We have $\beta\asymp n^{-5/2}$. For $q$ below a sufficiently small constant times $n^{5/2}$, the distance condition $n^2\|q\beta\|_{\mathbb Z}=O_M(1)$ forces $q=O_M(n^{1/2})$. As $\xi=1/2+(1/b+o(1))/n$, the other coordinate then forces $q$ even and $O_M(1)$. These are the stated multiples, including the same choice of nearest integers. For larger $q$ the phase $q\beta$ traverses an interval of length comparable to $q n^{-5/2}$ bounded below by a positive constant, on a mesh $O(q/N)=O(n^{-4})$. Counting grid points near each integer gives probability $O_M(n^{-2})$. Conditional on $v$, $q\xi$ traverses length comparable to $\epsilon q n^{-2}$ on the same order of mesh. The third coordinate passes with probability $O_{M,\epsilon}(n^{-1})$. Summing proves (13).

In $C_n$ take $a_0 u=1+p N$ with $a_0$ integral, so $p$ is odd. An equivalent basis description is
$$
 \left(\frac r{n^3},\ n^2\sqrt y\,(r a_0 v/N-k),\quad
                         n\sqrt b\,(r a_0 w/N-l)\right),\qquad r,k,l\in\mathbb Z .
 \tag{14}
$$
Indeed $r=qu-jN$ ranges over all integers and $q\equiv r a_0\bmod N$. For $1\le r\le \rho n^3$ put $h=\gcd(r,u)$ and $d=u/h$. If $d=1$, write $r=k' u$. Then $k'=O(n^{5/4})$ and $k'v/N=o(1)$. A bounded second coordinate forces $k'=O_M(n^{1/2})$. The third coordinate forces $k'$ even and bounded, again giving the specified multiples.

Suppose $d\ge2$. The $v$ phase is
$$
 r a_0 v/N=r p v/u+r v/(uN).
$$
The first term modulo one runs over the odd residues divided by $d$ since $u$ is dyadic and $v$ odd. In particular its distance from zero is at least $1/d$. The second term is of order $H=r/(u n^{5/2})=o(1)$. Since $d\le u=o(n^2)$, a hit within $O_M(n^{-2})$ requires $dH$ bounded below. There are at most $O_M(dH)$ eligible residues modulo $d$, each of probability $O(1/d)$. Within such a residue the second term runs through an interval of length comparable to $H$ at step $r d/(uN)\le r/N=O(n^{-4})$. Its conditional hit fraction is therefore $O_M(n^{-2}/H)$. Summing residues gives probability $O_M(n^{-2})$.

For $w$, conditional on $v$, the corresponding second term varies over an interval of length comparable to $J=\epsilon r/(u n^2)=o(1)$, with arbitrary starting point. There are $O_M(1+dJ+d/n)$ possible residues and each has probability $O(1/d)$. The conditional hit fraction in a residue is $O_M(\min(1,1/(nJ)))$ by the same mesh bound. It follows that the probability of a third-coordinate hit is at most
$$
 C_{M,\epsilon}\left(n^{-1}+hn/r\right).
$$
Finally $\sum_{r\le n^3}\gcd(r,u)/r=O((1+\log n)^2)$ by grouping by powers of two. Multiplying the two probabilities and summing gives (13). Zero first coordinate in either lattice gives no bounded nonzero vector for large $n$.

The displayed exceptional vectors tend uniformly to $e$. Thus (13) with a small shortest-length cutoff, bounded for instance by $M=1$, gives tightness of the joint laws. In any limiting law both lattices contain $e$ almost surely by convergence of bounded vectors. Moreover almost surely their only vectors in the plane of first coordinate zero are $\mathbb Z e$. Indeed restrict to length less than any integer $M$ and to distance greater than $1/j$ from $\mathbb Z e$ for each positive integer $j$. Existence of a vector in these open conditions with first coordinate of modulus less than $\rho$ is an open event. Apply (13), then let $\rho$ decrease to zero and take the countable union. In particular $e$ is primitive.

### 6.3 Independent motion of the two lattices

Write $U(s,t)(X,Y,Z)=(X,Y+sX,Z+tX)$. For fixed real parameters, changing $(v,w)$ to $(v+ku,w+lu)$ with integers $k,l$ induces exactly such shears. The two pairs of shear coefficients, for $B_n$ and $C_n$ respectively, are
$$
 \left(\sqrt y\,\frac{n^5 ku}{N-u},\ \sqrt b\,\frac{n^4 lu}{N-u}\right),
 \qquad
 \left(\sqrt y\,\frac{k}{n^2},\ \sqrt b\,\frac{l}{n^3}\right). \tag{15}
$$
The latter follows from (14). The site laws change in total variation by $o(1)$ whenever $|ku|=o(n^{9/2})$ and $|lu|+|ku|=o(n^5)$. Indeed the fraction lost at the ends of the $v$ interval tends to zero and on the common choices the translated $w$ intervals have relative overlap tending uniformly to one. Parity is preserved.

First choose $k,l$ by rounding so the first pair tends to any prescribed $(s,t)$. This is possible since $u=o(n^2)$ and the second pair then tends to zero. Second, for the $C_n$ marginal alone choose $k=O(n^2)$, $l=O(n^3)$ to realize any limiting second pair. These choices obey the same site conditions since $u=O(n^{7/4})$. It follows by tightness and continuity that every joint limiting law is invariant under arbitrary shears on its first factor alone, and its second marginal is invariant under arbitrary shears. Joint invariance under shears on the second factor is unnecessary.

Here is an elementary orbit argument. Among lattices with the given covolume and primitive $e$, the shear orbit of any lattice whose first-coordinate-zero vectors are exactly $\mathbb Z e$ is dense. Complete $e$ to a basis and project the other columns to the $XY$ plane. Their row of first coordinates $(a_1,a_2)$ has irrational ratio. Its orbit under right multiplication by integer determinant-one matrices is dense in the plane. Indeed there are primitive integer columns on which the row takes nonzero values tending to zero, by rational approximation and division by the common divisor. Complete each column to determinant one and change the second column by multiples of the first, so that the second entry approaches any prescribed real number. The orbit closure thus contains every $(0,c)$ and by the integer action every rational direction with arbitrary magnitude.

Approximate the first row of any oriented target plane basis in this way. The second row can be adjusted along the first by $s$ to approach the target second row since the determinant is fixed and the target first row nonzero. The heights of the two lifts modulo $|e|$ may then be adjusted arbitrarily closely by $t$ since the first-row ratio remains irrational. This last density on a two-torus follows already by fixing one height exactly and using an irrational rotation for the other. This proves the orbit claim.

The support of the second marginal therefore contains $\mathcal D$. In any neighborhood of $\mathcal D$ in that factor choose a pair in the joint support with its second member in the neighborhood and its first member satisfying the almost-sure plane property. By first-factor invariance and the orbit claim we may bring the first member arbitrarily close to $\mathcal D$ too. Thus every joint limit has $(\mathcal D,\mathcal D)$ in its support.

For any fixed $\epsilon$ and any neighborhood of this pair, realizations exist for **all sufficiently large odd** $N$. Otherwise a missing subsequence would have a further weak limit by tightness, contradicting the open-set bound. Use nested neighborhoods shrinking to the pair, with $\epsilon$ tending to zero in steps and successive size thresholds increasing. This gives the choices asserted in §5 without any uniform rate of equidistribution.

## 7. Exclusion of slower eigenmodes

Use the designs from §§5–6. Assume on a subsequence that an eigenvalue has width at most $(T-\eta)\delta$ for some fixed $\eta>0$. Use either boundary sign as in §1 to take nonnegative real part, and normalize $\sum|\psi_x|^2=N/2$. At sites $x_j=0,u,v,w$ put
$$
 a_j=\psi_{x_j},\qquad P_j=n^{w_j}|a_j|/\pi,\qquad (w_0,w_1,w_2,w_3)=(4,4,2,1).
$$
Here $w_j$ are exponents, distinct from the site $w$. Taking the imaginary part of the expectation gives
$$
 2P_0^2+2P_1^2+yP_2^2+bP_3^2\le T-\eta. \tag{16}
$$
Choose $z=t+i\kappa$, $0\le t\le\pi/2$, $\kappa\ge0$ with $\lambda=2\cos z$, by taking the root of $r+r^{-1}=\lambda$ of modulus at most one. Then $\sin t\ge\tanh\kappa$ since $\Re\lambda\le2$, and $2\sin t\sinh\kappa=O(n^{-15})$. Thus $N\kappa=O(n^{-1/2})$. Put $m=Nt/\pi$. It cannot tend to zero, since interpolation by sines from the two endpoints would give uniformly small amplitudes on every gap. At zero angle use the linear limit.

### Bounded $m$

Let $\theta=Nz$. At $w$ let $d_1,d_2$ be the outgoing sine coefficients toward the two long gaps of lengths $L_1=w-v$ and $L_2=N-w$. Phase lifts from the boundary sign have no effect on the following endpoint estimates. On these gaps the wave is $a_3\cos(jz)+d_i\sin(jz)$ from $w$, and
$$
 d_1+d_2=i\gamma_w a_3/\sin z,\qquad
 a_3\cos(L_i z)+d_i\sin(L_i z)=O(n^{-2}).
$$
Both coefficients are bounded and they cannot both vanish in the limit, by normalization on the two half-length gaps and interpolation on the short gaps. Hence $\theta\to 2\pi k$ for a fixed integer $k\ge1$ on a further subsequence. By (11), $L_i/N=1/2\pm1/(bn)+o(1/n)$. The nonvanishing coefficient gives $n(\theta-2\pi k)=O(1)$. Let its limit be $H_0$ and let $A_0=\lim n a_3$, retaining notation for the limiting $d_i$. The equations reduce to
$$
 A_0+d_i(H_0/2\pm 2\pi k/b)=0,\qquad
 d_1+d_2=i b A_0/(2\pi k).
$$
The determinant is zero only at $(H_0-4\pi k i/b)^2=0$. The width divided by $\delta$ tends to $2\pi k\Im H_0/\pi^2=8k^2/b\ge T$, impossible.

### Growing $m$

For exact propagation let $d_j^+$ and $d_j^-$ denote the right-going sine coefficient immediately after and before a trap. Thus $d_j^+=(\psi_{x_j+1}-a_j\cos z)/\sin z$. The jump is
$$
 \Delta_j=d_j^+-d_j^-=\frac{i\gamma_j a_j}{\sin z},\qquad
 |\Delta_3|=O(1/m),\quad|\Delta_2|=O(n/m),\quad
 |\Delta_0|+|\Delta_1|=O(n^3/m). \tag{17}
$$
Propagation through a free gap rotates the pair of coefficients by the complex angle equal to length times $z$. The norm and inverse norm of this matrix are $1+o(1)$. On the two long gaps the sine coefficients at both ends have modulus $1+o(1)$. Indeed they are bounded by the mean square sine estimate of §3 and $N\kappa=o(1)$, and their moduli agree up to $o(1)$ by (17) at $w$. The two short gaps have mass $o(N)$. On $[u,v]$ use interpolation if $m\le n$ and propagate backwards across $v$ otherwise. On $[0,u]$ use interpolation if $m\le n^3$ and propagate back across both $v$ and $u$ otherwise. Normalization now gives the stated modulus.

Define $S_j=|\sin((N-x_j)z)|$. The recurrence propagated from $x_j$ to $N$ gives
$$
 |d_j^+|S_j\le |a_0|+(1+o(1))|a_j|+\sum_{l>j}|\Delta_l|S_l. \tag{18}
$$
In particular $n S_3/\pi\le P_3+o(1)$. Distance of the real phase divided by $\pi$ to the nearest integer is at most $(1+o(1))S_j/\pi$ when $S_j=o(1)$, since the imaginary part can only increase the sine modulus.

1. Suppose $m=O(n)$. By (18), $S_2=O(n^{-2}+1/(mn))=o(n^{-1})$. Round $m(N-v)/N$ to $q$ with error $o(1/n)$. Then $n\|q\alpha\|_{\mathbb Z}\le P_3+o(1)$ by subtracting the phase on the last gap. If $m/n$ has positive limit, the incoming coefficient at $v$ is $o(1)$, since
$$
 |d_2^-|\le
 \frac{|a_1|+|a_2\cos((v-u)z)|}{|\sin((v-u)z)|}
 =O(n^{-2}/n^{-3/2}).
$$
Thus $|\Delta_2|=1+o(1)$, giving $m/n=yP_2+o(1)$ by (17). If $m/n\to0$, the first coordinate in $A_n$ vanishes already. In both cases the squared $A_n$ cost is at most the left side of (16) plus $o(1)$, contrary to (12).

2. Suppose $m/n\to\infty$ and $m=O(n^3)$. Then $n^2 S_2/\pi\le P_2+o(1)$, $|d_1^+|=1+o(1)$ and $S_1=o(n^{-2})$ by (17)–(18). Round $m(N-u)/N$ to $q$ with error $o(n^{-2})$. The two scaled distances in $B_n$ before multiplication by $\sqrt y,\sqrt b$ are at most $P_2+o(1)$ and $P_3+o(1)$. If $m/n^3$ has positive limit then $|\sin(uz)|\asymp n^{-9/4}$. Both sine coefficients on the short arc $[0,u]$ at its ends are $O(n^{-4}/n^{-9/4})=o(1)$ by endpoint interpolation. The coefficients on the other sides of these traps have modulus $1+o(1)$. Thus both strong jumps have modulus $1+o(1)$ and $m/n^3=2P_0+o(1)=2P_1+o(1)$. If $m/n^3\to0$, no first-coordinate contribution is needed. In either case a growing $q$ gives squared $B_n$ cost at most $T-\eta+o(1)$, impossible by §5.

3. Suppose $m/n^3\to\infty$. Now $|d_0^+|,|d_1^+|=1+o(1)$, $n^2 S_2/\pi\le P_2+o(1)$ and $S_1,S_0=O(n^{-4})$ by (17)–(18). Round $m$ to $q$ within $O(n^{-4})$. Since the ring is odd, $1\le q\le(N-1)/2$. The two weak scaled distances in $C_n$ are bounded as in case 2. Across $[0,u]$ we have $|d_0^+|\,|\sin(uz)|\le |a_1|+(1+o(1))|a_0|$. Replacing $m$ by $q$ costs $O(n^{-4}u/N)=o(n^{-4})$ in that real phase. Hence $n^4\|qu/N\|_{\mathbb Z}\le P_0+P_1+o(1)$. Since $(P_0+P_1)^2\le2P_0^2+2P_1^2$, the squared $C_n$ cost is at most $T-\eta+o(1)$ for a growing representative. This again contradicts §5.

The three cases exhaust growing frequencies by subselection. Thus the constructed designs give scaled liminf at least $T$. With (10) this proves the limit.

## 8. Necessary conditions for attaining the limit

Let $N$ tend to infinity through **any sequence of odd integers**, with a design at each $N$ whose minimum width divided by $\delta=2\pi^2N^{-15/7}$ tends to $T=(16384/35)^{1/7}$. Keep $n=N^{1/7}$. Rank the four sites by decreasing strength and use the translation and reflection of (6). Thus the strongest two, in either order, are $0,u$, followed in the positive direction by the third at $v$ and the weakest at $w$. Define
$$
 b_N=n^6\gamma_w,\qquad y_N=n^4\gamma_v,\qquad
 g_N=(\gamma_0^{-1}+\gamma_u^{-1})^{-1},\qquad
 b_*=8/T .
$$
Then
$$
 \begin{aligned}
 b_N&\to b_*,& y_N&\to16b_* /(7T^2),& g_N&\to1,\\
 u&=o(n^3),& v&=o(n^5),&
 n\left|\frac{w-v}{N-v}-\frac12\right|&\to 1/b_* .
 \end{aligned}
$$
In particular the two long gaps have limiting fractions $1/2$ and their absolute length difference divided by $n^6$ tends to $2/b_*$. These conditions are necessary. We make no sufficiency claim for them alone.

1. Section 2 applies to any fixed lower bound below $T$ for large $N$. Take subsequential limits of $b_N,y_N,g_N$ and of the gap fractions. The inequalities at the end of §4 hold with $T$ itself by continuity from below. Equality in (10) forces equality in each of them. Indeed $5T^3/16\le yb\le16b^2/(7T^2)\le1024/(7T^4)$ has equal endpoints, and the two three-dimensional bounds then force both $g\le1$ and $1/g\le1$. This proves the strength limits. The bound $T\le1/(b_*\ell^3)$ for a longer gap of limiting fraction $\ell>1/2$ in §3 would now be strict in the wrong direction. Thus $\ell=1/2$ and $\alpha,\xi,w/N$ all tend to $1/2$.
2. In each lattice of (9) the shortest squared length tends to $T/2$. Its lower limit is at least $T/2$ by the cost rule. If it stayed strictly higher on a subsequence, apply the packing proof with unit $\sqrt{T-\varepsilon}$, using a fixed lower bound for the scaled width strictly between $T-\varepsilon$ and $T$. The normalized shortest length, capped at one, would be bounded strictly above $1/\sqrt2$. Both $t^2(1-t^2/4)$ and $t^2(3-t^2)/4$ increase strictly on $[1/\sqrt2,1]$. Thus after letting $\varepsilon\downarrow0$ the corresponding squared covolume inequality would be strict.
3. By §4 all bounded-harmonic vectors with bounded norm in each test lie on a single line in the subsequential sense proved there. A shortest vector must have bounded $|q|$ since growing representatives cost at least $T$ in the limit. Choose positive sign and extract a fixed $q$. The last unscaled phase has limit $q/2$, which must be integral. All other phase arguments multiplied by $q$ before integer subtraction tend to zero. Consequently the integers subtracted in (9) are eventually $q/2$ in the last coordinate and zero in every other phase coordinate. If $q>2$, division by $q/2$ yields a shorter nonzero lattice vector. Thus the shortest directions in all three tests are represented by $q=\pm2$.
4. For $A_n$ the first coordinate at $q=2$ tends to zero. Hence $4b_N n^2(\alpha-1/2)^2\to T/2=4/b_*$. Boundedness of the $C_n$ vector at $q=2$ first gives $u=O(n^3)$ and $v=O(n^5)$. In particular $n|w/N-\alpha|\to0$, so the last coordinate of this vector already accounts for its full limiting squared length. Its first and second coordinates must tend to zero, giving $u=o(n^3)$ and $v=o(n^5)$. Since the limits are the same on all convergent subsequences, the stated conclusions follow.
