# The finite part of the spectral gap of two facilitated rings

## 1. Result

Use $q=1/N$, $p=1-q$ and the two refresh rates of [PC-91436](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91436). A defect is a one. With no adjacent defect the rate is zero, with one it is one and with two it is $c=1$ or $2$. Each refresh uses an independent Bernoulli$(q)$ variable. Let $\lambda_c$ be the gap on the nonempty class. Write

$$
 A=\pi^2+1/4,\quad J=2\pi^2+(A/4)\tanh(1/4),\quad
 k=\frac{2c}{2+c},\quad t=1-\frac1{2k},\quad
 \lambda_*=2q\left(1-\frac{2\sqrt p}{1+p}\cos(\pi q)\right).
$$

I obtain a finite limit. More precisely, with $C=4\pi^2+A/(1+e^{-1/2})$ and $a_c=C-(2-c)J/c$,

$$
 \lambda_c=\lambda_*+a_c q^4+
 q^5\left(t^2\frac{3\sqrt3}{\pi} A\log N+\beta_c+o(1)\right).
 \tag{1}
$$

My answer to the question is **$\beta_2-\beta_1$**, with the following variational specification. All lengths in the continuum are on a circle of circumference one. The ingredients are defined below, and §10 gives two-sided approximation procedures.

$$
 \boxed{\displaystyle
 \beta_c=\frac{C_{5,c}+B_c-A\|H\|^2-I_c
                 -a_c(V_1+2\langle f,H\rangle)}{V}}.
 \tag{2}
$$

* $V,V_1$ and $C_{5,c}$ are scalar expansion coefficients of local expressions (§§2–3).
* $H$ is a centered spacing function (§4). $B_c$ is the sum of two finite parts of squared norms (§§5–6).
* $I_c$ is the squared norm of a functional in a positive quadratic form (§§7–9). There are independent variables on ordinary configurations, at a single adjacent pair and on a graph of three and four defects.

The logarithm comes from the cost of interpolating between two different contact values in an angle of $\pi/3$. The same interpolation has small action on variations in an intermediate annulus. In the interior its gradient is purely angular. On the two faces a large conductance forces a collapse to two particles, where a short path suffices to compare the values. This distinction between the squared norm and the action on variations is useful at the next order.

### Inputs

I use the reference process and angular trial function of [Xinglang Zhang and Zhiqing Cui](https://github.com/DelicateNorman/facilitated-ring-gap/blob/f408540ef5e4d1d719bd84a6ed603c4e38071dd5/proof.md), abbreviated ZC, from [the original proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/14166). In particular I use the coefficient $a_c$ already obtained there. For the isolated first eigenvalue I use [Lluis Eriksson, Theorem 2, Corollary 3 and §2.1](https://airr.science/papers/ARR-2026-5KJF7KDFN58S5AHG/ARR-2026-5KJF7KDFN58S5AHG-v1.pdf). All inner products are real or use the real part of their complexification.

## 2. The reference and a spectral reduction

Let $\mu_N$ be the Bernoulli product law. Functions on the nonempty class are extended by zero on the empty state. Centering subtracts the conditional mean on the nonempty class. Norms use the original product weights. Write $\mathcal E_c$ for the actual Dirichlet form, $D$ for the positive generator of the reference bond process refreshing each nonempty bond at rate one conditionally on nonemptiness, and $\mathcal E_*$ for the form of $qD$. Set

$$
 \mathcal D_N=q^{-3}\mathcal E_c,\qquad \mathcal D_N^*=q^{-2}D
$$

where we also use the latter notation for its quadratic form. By the inverse comparison, the scaled inverses differ in norm by $O(q)$. The two ground directions are the empty and nonempty indicators. Off them the lowest reference eigenvalue is $\lambda_*/q^3\to A$, is simple for large $N$, and the next tends to $A+\pi^2$. These statements also follow in the limit for the actual generator. In particular, off both ground directions and the first reference mode,

$$
 \mathcal D_N(v)-b_N\|v\|^2\ge c_0\mathcal D_N(v)
 \quad\text{for } b_N\to A.
 \tag{3}
$$

Indeed the two first eigenspaces differ by $O(q)$ in projection norm by the separated inverse eigenvalue. In the limiting form the corresponding gap above $A$ is at least $\pi^2$.

For positive integer spacings $d_i$ between consecutive defects, use the centered first reference mode $f_N$ from ZC (4),

$$
 f_N=\sum_i F_N(d_i)\ \text{ before centering},\qquad
 F_N(d)=q^2\sum_{1\le l<d}(d-l)p^{-l/2}\sin(\pi ql).
$$

Use linear interpolation between integer arguments and take the only spacing to be $N$ for one defect. Write

$$
 U(s)=\int_0^s e^{y/2}\sin(\pi y)\,dy,\quad
 F(s)=\int_0^s U(y)\,dy.
$$

The slope of $F_N$ at lattice distance $d$ is $q U(qd)+O(q^2)$ uniformly, by summation. The limit $f$ is the centered sum of $F$ of the gaps of a Poisson process of intensity one on the unit circle, with law denoted by $\mu$. It is zero at the empty configuration. The norm expansion used below is

$$
 V_N=\|f_N\|^2=V+q V_1+O(q^2),\qquad V=\frac{1+e^{-1/2}}{2 A^2}.
$$

The leading value is ZC (14). The coefficient $V_1$ can be taken by expanding $\mathcal E_*(f_N)/\lambda_*$ as specified in §3.

Given a centered trial $g_N=f_N+q H_N$ with $\|H_N\|$ bounded, write $\nu_N=\mathcal E_c(g_N)/\|g_N\|^2$ and

$$
 \mathcal B_N(g)=\mathcal E_c(g)-2\mathcal E_*(f_N,g)+\mathcal E_*(f_N).
$$

Then

$$
 \nu_N-\lambda_*=
 \frac{\mathcal B_N(g_N)-q^2\lambda_*\|H_N\|^2}{\|g_N\|^2}.
 \tag{4}
$$

Let $v$ be perpendicular to the two ground directions and to $f_N$. For $b$ near $A$ define

$$
 \mathcal R_N^b(v)=q^{-4}\big(\mathcal E_c(g_N,v)-\mathcal E_*(f_N,v)\big)
                     - b\langle H_N,v\rangle .
$$

The following identity uses $b=\lambda_c/q^3$.

$$
 \lambda_c=\nu_N-\frac{q^5}{\|g_N\|^2}
 \sup_v\left(2\mathcal R_N^b(v)-\mathcal D_N(v)+b\|v\|^2\right).
 \tag{5}
$$

In fact the minimum of $\mathcal E_c(g_N-qv)-\lambda_c\|g_N-qv\|^2$ is zero, since the first eigenfunction can be rescaled to have the required projection on $f_N$. Expand to obtain (5). The estimates below bound $\mathcal R_N^b$ uniformly in the dual energy norm. Hence by (3) one can replace $b$ in the supremum by $A$ at an $o(1)$ cost. All optimizing vectors have bounded energy.

## 3. Moving a linear term before completing the squares

Here and below a mark includes its exterior configuration. On a clockwise bond write
$\Delta v=v_{10}-v_{01}$ and $\delta v=v_{11}-(v_{10}+v_{01})/2$. Put $w=q^2p\,\mu_{\rm out}$ and $e_q=2q/(1+p)$, where $\mu_{\rm out}$ denotes product weight outside the bond. Its reference contribution is $w[(\Delta v)^2/2+e_q(\delta v)^2]$. The actual one is

$$
 w\left[\alpha_R(v_{11}-v_{10})^2+\alpha_L(v_{11}-v_{01})^2\right],
$$

where $\alpha_R$ is one for a vacant site just outside on the right and $c/2$ for an occupied one, and likewise on the left. This splits a doubly facilitated move equally over two bonds. These are ZC (6)–(7).

Use the following three types of marks. The local positive quadratic form is denoted by $Q_m$ and its bilinear form by the same letter. The vector of differences is $j_m v$.

* **I.** Both immediate exterior sites vacant. Take $j=(\Delta,\delta)$, $Q=\Delta^2/2+2\delta^2$ and weight $w$.
* **T.** On a triple with both immediate exterior sites vacant group the first bond with third site occupied and the second with first site occupied. The common weight is $w'=q^3p\,\mu_{\rm out}$ with exterior now outside the triple. Use the states $P=011$, $Q'=110$, $B'=101$, $Z=111$, $S=010$, $S_-=100$, $S_+=001$. The vector $jv=(x,y,D_0)$ has components
$$
 x=v_{B'}-(v_P+v_{Q'})/2,\quad
 y=v_Z-(v_P+v_{Q'})/2,\quad D_0=v_P-v_{Q'} .
$$
Here $Q=D_0^2/2+2y^2+c(x-y)^2$. For the **reference** use the sum of the two original bond forms. Each of the two $\Delta,\delta$ pairs is a linear function of these three coordinates.
* **R.** All remaining bonds. Use $j=(\Delta,\delta)$ with the actual two-term quadratic form above and weight $w$. There must be at least two exterior defects within distance two of the bond.

This is a partition. Write $w_m$ for the appropriate weight and $Q_m^*$ for the reference form without the weight. Thus the local polynomial for $\mathcal B_N(g)$ is

$$
 Q_m(z)-2 Q_m^*(j_m f_N,z)+Q_m^*(j_m f_N),\qquad z=j_m g .
$$

At a T mark put $a=f_P-f_{B'}$, $b'=f_{Q'}-f_{B'}$, $s=a+b'$ and $d=a-b'$, with $f_N$ understood. Remove $dD_0/2$ from this polynomial and transfer it to the two I marks having doubletons $P,Q'$. This is exact since

$$
 D_0=\delta_P g-\delta_{Q'} g-\tfrac12(\Delta_P g+\Delta_{Q'}g).
$$

In the receiving polynomials multiply by the weight ratio $q/p$. No other transformations of linear terms are made. Complete the squares in the resulting polynomials, defining their minimizers $b_m$ and minima $c_m$. Then exactly

$$
 \mathcal B_N(g)=C_{N,c}+\sum_m w_m Q_m(j_m g-b_m),\qquad
 C_{N,c}=\sum_m w_m c_m .
 \tag{6}
$$

For I, if $d_P,d_{Q'}$ are the sending values of $d$ when the mark serves in the two respective roles (zero when absent), the targets are

$$
 b_\Delta=\Delta f_N+\frac{q}{4p}(d_P+d_{Q'}),\qquad
 b_\delta=\tfrac12 e_q\delta f_N-\frac{q}{8p}(d_P-d_{Q'}).
 \tag{7}
$$

For T the targets are $(-s/(2k),-s/4,d)+O(q^2)$. Indeed the linear part before the transfer, at $e_q=0$, is $s x-d D_0/2$. After transfer the coefficient of $D_0$ is $-d$. The $e_q$ terms shift the minimizer by $O(q^2)$ since all local differences of $f_N$ are $O(q)$. For R, $b_m=O(q)$. All $Q_m$ are uniformly positive definite in their displayed coordinates. Moving the term is important. It changes the preferred $D_0$ by an amount of order $q$, which cannot be neglected on the scale in (1).

### Scalar expansion rule

Use $C_{5,c}=[q^5]C_{N,c}$ from (6), always with the **exact** polynomials, including the $e_q$ terms. Here is a finite prescription for this coefficient and $V_1$. By translation use one mark position and multiply by $N$. Split the finitely many occupations in a fixed window containing all sites used to determine the mark and its transfers, for instance five sites on each side. Outside this window only the distances to the first and last occupied sites matter for the differences of $f_N$. In an interval of length $M=N-O(1)$ use weight $p^M$ for no point, $qp^{M-1}$ for one specified point and $q^2p^{i-1+M-j}$ for first $i$ and last $j>i$. The same rule works for $\mathcal E_*(f_N)$. A common exterior spacing cancels in every difference.

All sums so obtained have expansions to arbitrary fixed order. In fact $F_N$ is given by a finite geometric sum and its derivative in the ratio $p^{-1/2}e^{i\pi q}$. After products and the remaining one- or two-index summations only geometric sums with polynomial weights and integer affine endpoints in $N$ occur. A ratio identically one uses ordinary power sums. Every other ratio tends to one analytically in $q$ and an affine-in-$N$ power has an analytic extension at zero by the logarithm. The resulting Laurent series has only removable singularities when the expression is bounded. This also explains why no rounding subsequence occurs. The local estimates in §§4–6 give $\mathcal B_N(g_N)-C_{N,c}=O(q^5\log N)$ and (5) will have a bounded supremum. Thus $[q^4]C_{N,c}=V a_c$ with all lower coefficients zero, by the leading gap comparison of ZC. One may equivalently extract this coefficient by the same scalar rule.


## 4. Trial, heights and limiting coefficients

Set $M_0=\left(\begin{smallmatrix}2&-1\\-1&2\end{smallmatrix}\right)$. For $a,b\ge0$ with positive sum define $\Theta(a,b)$ as the angle from $M_0^{-1/2}(1,0)^T$ to $M_0^{-1/2}(a,b)^T$, divided by $\pi/3$. Thus $\Theta(0,b)=1$, $\Theta(a,0)=0$ and $\Theta(a,b)+\Theta(b,a)=1$. Its derivatives of orders $j=1,2$ are bounded by $C(a+b)^{-j}$.

For a nonempty list of positive continuum gaps $\mathbf z=(z_1,\ldots,z_m)$ let

$$
 \Phi(\mathbf z)=\sum_{k'=2}^m\Theta(z_1+\cdots+z_{k'-1},z_{k'})
                     +\Theta\left(\sum z_i,1\right),\qquad \Phi(\varnothing)=0.
$$

On a cyclic list of gaps $\mathbf s$, let $\Phi_i^\pm$ apply this rule to all other gaps starting next to $s_i$ in the indicated direction. Define

$$
 B(\mathbf s)=\sum_i U(s_i)(\Phi_i^++\Phi_i^-).
$$

Splitting a point into two at vanishing separation increases $B$ by $U(s_{\rm left})+U(s_{\rm right})$. This follows by inserting a zero in the lists. It contributes an extra one only at the start, including the case of an empty list.

Use ZC's trial (16). Collapse each run to its midpoint on the lattice, with successive midpoint spacings $d_i$ and $\mathbf s=q\mathbf d$. Before centering take

$$
 g_N=\sum_i F_N(d_i)+q t B(\mathbf s)
       -\frac q4\sum_{\text{runs of length at least 3}}
           \big(U(s_{\rm left})+U(s_{\rm right})\big).
 \tag{8}
$$

Count the only spacing twice for one run. Take $g_N=f_N$ before centering on the full and empty states. The centered $H_N=(g_N-f_N)/q$ converges strongly to $H$, the centered $t B$ on Poisson gaps. Indeed the difference before dividing is bounded by $q$ times a polynomial in the number of defects, and the probability of any adjacency is $O(q)$. Here and later strong convergence can be realized by identifying a configuration with the cells of side $q$ occupied by Poisson points and using the natural density factor. More explicitly, on the event of no repeated cell the mass of a specified $j$-set of cells is $e^{-1}q^j$. Multiply the lattice function there by $(e p^{N-j})^{1/2}$ and use zero on repeated cells. This is an isometry into $L^2(\mu)$, with factor tending to one for fixed $j$. The same construction applies with one independent uniform marked coordinate using its cell. Polynomial tails are uniformly integrable by the binomial factorial moments.

### The edge vector

For marked vectors use the scalar product
$\langle r,s\rangle_N=\sum_m q^{-3}w_m Q_m(r_m,s_m)$.
Define
$$
 r_N=(j g_N-b)/q,\qquad
 \mathcal B_N(g_N)=C_{N,c}+q^5\|r_N\|_N^2,\qquad
 \mathcal R_N^A(v)=\langle r_N,jv\rangle_N-A\langle H_N,v\rangle.
 \tag{9}
$$

The last identity follows by differentiation in (6). Also $\|jv\|_N^2=\mathcal D_N(v)$.

We describe two limits of this vector. For I use the configuration with the moving site at the left end of the bond. Look at triples of distinct run representatives including that site. For a short lifted ordered triple $z_1,z_2,z_3$ set

$$
 y=(z_1+2,z_2,z_3-2),\quad x=\tfrac13\sum y_i,\quad
 \rho=|y-x(1,1,1)|.
$$

The height is the minimum such radius, capped at $N/10$. Use triples in cyclic order, with lifts of span less than $N/2$, and the cap if none occur. For T use the distance to the nearest exterior defect from the center, again capped at $N/10$. R has height zero. Only cutoffs below $N/1000$ will matter. In the continuum use the I rule without the two shifts and with circumference one. On the infinite lattice use no caps and no span restriction. For the latter, a missing triple has infinite height.

### Outer limit

Let $x$ now be a uniform point of the unit circle, $Y$ an independent Poisson configuration, and $l,r$ the distances from $x$ to the preceding and following points of $Y$, each one if $Y$ is empty. Use $L_-=U(l), L_+=U(r)$ and $\partial_x$ moving only the point $x$ in $Y\cup\{x\}$. For any fixed sufficiently small $\epsilon>0$, heights at least $\epsilon N$ have squared norm and pairings given in the limit by the I field

$$
 r^o=\left(-t\partial_x B-\frac{L_--L_+}{2},\ \frac{L_-+L_+}{4}\right)
 \tag{10}
$$

restricted to continuum height at least $\epsilon$. Its scalar product is the integral of $Q_I$ in $dx\,\mu(dY)$. Indeed on I the weights after division by $q^3$ scale as $q^{-2}$ times marked probability (up to factors tending to one). Use $r_N/q$ in this representation. Away from collisions $\Delta(g_N-f_N)/q^2\to -t\partial_x B$, and the midpoint interpolation of the $F_N$ sum gives zero contribution to $\delta g_N$. The smooth $B$ term there is $O(q^3)$. Both senders in (7) have $d/q\to L_--L_+$ and $\delta f_N/q\to-(L_-+L_+)/2$. This gives (10).

Here are uniform estimates for this limit and the matching estimates below. Write $P(K)$ for a fixed polynomial bound in the number of exterior points plus a fixed constant. It can change between estimates. With I height $s_0$ and T height $s_1$,

$$
 |r_{N,\Delta}|\le P(K)(q+(1+s_0)^{-1}),\quad
 |r_{N,\delta}|\le P(K)(q+(1+s_0)^{-2}),\quad
 |r_{N,T}|\le P(K)(q+(1+s_1)^{-1}),\quad
 |r_{N,R}|\le P(K).
 \tag{11}
$$

For I, moving the representative by one changes the first term of (8) by the change of the original $f_N$ up to $q^2 P(K)$, since neighboring endpoints shift by at most $K$ lattice sites. The midpoint error is $O(q^2)$ by the slope estimate. The long-run correction also changes by at most $q^2 P(K)$. A differentiated nonterminal angle that varies with the point involves at least two other representatives in its span. Its first and second lattice derivatives therefore cost $C/(1+s_0)$ and $C/(1+s_0)^2$ up to constants, using bounded differences for small radii. A terminal angle or derivatives on $U$ have the regular factors of $q$. For T collapse again. The midpoint of $P$ or $Q'$ moves from the center by a half step, $Z$ adds the long-run correction, and $B'$ splits the center into two. The zero-split identity above gives the target $x=-s/(2k)$ to order $q$, using $t=1-1/(2k)$ and the two neighboring slopes. It gives $y=-s/4$ with the long-run correction and $D_0=d$ at this order. Moving the split points one step changes each affected angle by $O((1+s_1)^{-1})$ since there is an exterior point in its span or it is terminal. The distance from a neighboring defect to its representative costs at most $K$ in the regular slopes. This proves (11), also when a separate exterior pair is present. R uses the local $O(q P(K))$ bound for changes in (8).

Thus at height at least $\epsilon N$ convergence on I is strong in the marked norm, by dominated convergence. On T the total scaled weight is $O(q^{-1})$ and its contribution tends to zero there. In describing pairings at the outer end the corresponding test coordinates are $(\Delta v/q,\delta v/q)$, taken weakly in the same marked space.


### Inner limit

Keep an origin $x$ with the same independent $Y$ as in (10). Use the integer line for local offsets from the origin. Take one representative per translation of each of the following marks, always using the original exterior restrictions.

* Bonds of type I or R have two specified exterior defects.
* Triples of type T have one specified exterior defect.

All unspecified local sites are vacant. Use counting measure on these marks and $dx\,\mu(dY)$. For a mark with local defect set $D'$ in a state of that mark, the following values specify the inner vector. Use
$$
 f^i(D')=L_-\min D'-L_+\max D'.
$$
Write $z_1,\ldots,z_m$ for ordered midpoints of its runs. There are at most three runs. Define $g^i$ by starting with $L_- z_1-L_+ z_m$ and making the following additions.

1. If $m\ge2$ add $t(L_-+L_+)$.
2. If $m=3$ also add
$$
 t\big[L_-\Theta(z_2-z_1,z_3-z_2)+
 L_+\Theta(z_3-z_2,z_2-z_1)\big].
$$
3. Subtract $L_-/4$ if the leftmost run has length at least three and $L_+/4$ if the rightmost does.

Compute $b_m^i$ by the local completion of §3 with $f^i$, setting $e_q=0$ and the receiving factor $q/p=0$, while still removing $dD_0/2$ on T. Put

$$
 r_m^i=j_m g^i-b_m^i.
 \tag{12}
$$

Here and below the superscript $i$ denotes the inner limit. A common translation adds a constant to the values, with no effect on differences. When the two exterior sites of an I mark are adjacent, the mark has infinite height and $r_m^i=0$. Keep it in the inner **energy** even so.

For any fixed height cutoff $R$ the squared norm of $r_N$ at heights below $R$ converges to the integral of $Q_m(r_m^i)$ for these marks below $R$, denoted $E_i(R)$. Indeed the required occupations in a bounded neighborhood are two for I or R, one for T. An additional occupation there gives a vanishing contribution by (11) and an extra factor $q$. For each fixed pattern, summing over origins and dividing by $q^3$ leaves marked probability with a factor tending to one, since the original weight with the forced sites is $q^4p$ times the exterior product weight. At separated macroscopic points the limit of differences of $f_N/q$ is that of $f^i$ by the slope rule. In (8) exterior gaps move only by $O(q)$, and inserting a string of one or two vanishing gaps contributes exactly the extra terms in the lists in §4. In particular when two gaps vanish together the angle of their ratio remains. This gives (12), including the case of no exterior points by using $L_-=L_+=U(1)$. Polynomial bounds give strong convergence on each fixed finite list of marks. The same argument gives convergence at any individual fixed offset even if the height is infinite.

## 5. Matching the squared norms and the actions on variations

Here is the main estimate. Put

$$
 \Lambda=\frac{3\sqrt3}{\pi}\,t^2 A V .
$$

In a band of heights $[R,R')$ with $R$ large and $R<R'\le2R\le N/1000$, write $r_{N,\mathrm{band}}$ for the restriction. Uniformly,

$$
 \begin{split}
 \left|\|r_{N,\mathrm{band}}\|_N^2-\Lambda\log(R'/R)\right|
       &\le C(R^{-1/2}+\sqrt{qR}),\\
 |\langle r_{N,\mathrm{band}},jv\rangle_N|
       &\le C(R^{-1/2}+\sqrt{qR})\sqrt{\mathcal D_N(v)}.
 \end{split}
 \tag{13}
$$

In particular the second line has no logarithm. We prove both lines, retaining the lattice factors in the face estimates.

### Restricting to one separated triple

Polynomial weights in (11) can be carried in counts of forced occurrences. Conditional on any bounded number of specified points the remaining binomial count has uniformly bounded moments. An I mark in the band requires two other representatives within $C R$ of the moving point. In this count one can use occupied sites of the respective runs closest to the moving site. This costs $O((qR)^2)$ in marked probability. An adjacent pair somewhere costs a further $O(q)$, as the selected points are in different runs. Indeed it either requires an extra neighbor of a specified point or two additional adjacent sites somewhere, costing at most $2q$ per specified point or $Nq^2$ overall. By (11) the squared norm from that exception is $O(q)$. For T the probability of one further point within $2R$ is $O(qR)$, so the total squared norm on T in the band is $O(1/R)$. R marks have height zero.

For the remaining I marks take a triple of singletons as in §4. Use the line cut at zero. Keep centers $100R<x<N-100R$, with exterior set $Y$ at distances greater than $100R$ from $x$ and with all mutual cyclic distances greater than $100R$. In this paragraph $Y$ is a lattice set outside the triple. The cost of the exclusions in squared norm is $O(qR)$. Indeed after the two other sites of the triple are specified, a fourth within $O(R)$ costs $O(qR)$, a close exterior pair costs $O(N Rq^2)$, and the fraction of positions cut away at the seam is $O(qR)$. The selected triple is unique on the retained region. The coefficient of each such isolated move in the marked scalar product is exactly $q p^{-3}\mu_N(Y)$ times $Q_I$. Here $\mu_N(Y)$ is the probability that the entire defect set is $Y$ before inserting the three points. In particular it includes the vacant factors on those three sites.

Let
$$
 D(x,Y)=t\big[U(q\,\operatorname{dist}_{-}(x,Y))-
                  U(q\,\operatorname{dist}_{+}(x,Y))\big]
$$
using the two directed nearest distances, $N$ when empty. Write $\vartheta(y)=\Theta(y_2-y_1,y_3-y_2)$. For a positive unit move of coordinate $j$ from $y$, the residual vector can be replaced by

$$
 (-D(x,Y)\partial_j\vartheta(y),0)
 \tag{14}
$$

with total squared error $O(qR+R^{-2})$ on the retained region. To verify this, the two angles on just the selected triple combine by $\Theta(a,b)+\Theta(b,a)=1$. Their coefficients can be frozen at $x$ at an error $O(qR)$ multiplying $O(1/R)$. Changing the arguments by the two offsets in §4 and replacing a finite difference by a derivative costs $O(R^{-2})$. The second coordinate is bounded by (11). Every other varying nonterminal angle involves a further point, hence has derivative bounded by $C/d_4$, where $d_4$ is the nearest exterior distance to $x$, with $N$ for the empty set. The squared error in a component is at most
$P(K)(q^2+R^{-4}+d_4^{-2})$.
A dyadic count using $\Pr(d_4\le s)\le C q s$ for $s\ge100R$ gives expected inverse square on this region at most $C(q/R+q^2)$, also with polynomial weight. The marked mass is $O(R^2)$, proving the estimate. The leading vector has bounded squared norm on each such band.


### Integration in the angle

Use orthogonal coordinates along $(1,1,1)/\sqrt3$ and in its perpendicular plane. The ordered region has opening angle $\pi/3$, $\vartheta$ is the angle divided by $\pi/3$ with endpoint values zero and one, and the volume element is $\sqrt3\,dx\,\rho\,d\rho\,d\theta$. Indeed the Gram matrix for the two gap gradients is $M_0$. Let $d\nu=q\,dx\,\mu_N(Y)$ with the retained restrictions on $x,Y$.

For the squared norm of (14) we may integrate its squared gradient with this volume factor and coefficient $p^{-3}/2$. The error is $O(1/R+qR)$. Here are explicit lattice comparison details, also for the linear pairing. Tile the ordered region by tetrahedra in unit cubes using sorted fractional parts. Each has a chain of three positive coordinate moves as edges. For an interior axis edge the total incident volume on chains containing it is one, since for each $j=0,1,2$ the number with $j$ other directions preceding the edge is $\binom2j j!(2-j)!$. At ordering faces the volume can only be smaller. On unit cells touching a radial end or either face the number of possible gap pairs per unit axial length is $O(R)$ by the area of a constant-width strip. The corresponding squared norm is $O(1/R)$. For cells touching a center restriction the excluded fraction in $x$ is $O(q(1+|Y|))$ for each gap pair. These strip bounds include edges for which only one endpoint satisfies the choice of cutoff. On other cells the change of (14) is $O(R^{-2}+q/R)$ by differentiation, so the stated bound follows. The same comparison against arbitrary edge differences costs at most $C(R^{-1/2}+\sqrt{qR})\sqrt{\mathcal D_N(v)}$ by Cauchy–Schwarz. All edges of intersecting tetrahedra are admissible I moves since the shifts leave gaps at least two in ordered coordinates. Within this single band the widened restriction still identifies the unique cluster for large $R$.

The angular integral of $|\nabla\vartheta|^2$ with $\rho\,d\rho$ is $(3/\pi)\log(R'/R)$. Also

$$
 \int D(x,Y)^2 d\nu=2t^2 A V+O(qR)
$$

by the Poisson coupling and the nearest-distance integrals of ZC §5, since the omitted configurations cost $O(qR)$ and a cell displacement costs $O(q)$ in expectation. This gives the first line of (13) by the norm errors already proved.

For the pairing interpolate $v$ at the configurations $Y\cup\{y_1-2,y_2,y_3+2\}$ affinely on the same tetrahedra. Its gradient on each tetrahedron has the three forward differences along the chain as its coordinates. The two minus signs in the first component of (14) and in $\Delta v$ cancel. Integration of the angular derivative therefore reduces the pairing, up to the stated error and a choice of orientation, to

$$
 \frac{3\sqrt3}{2\pi}p^{-3}
 \int D(x,Y)\int_R^{R'}(v_L-v_R)\,\frac{d\rho}{\rho}\,d\nu .
 \tag{15}
$$

The two traces are affine interpolations on the faces $y_1=y_2$ and $y_2=y_3$. No radial or axial integration by parts is necessary.

### Face estimates

Each face vertex is a state $B'=101$ of a T mark, with a further site at distance $\sqrt{3/2}\rho+O(1)$ from its center. Replace the pair by the middle singleton $S$. The squared error of this replacement in the measure $d\nu\,d\rho/\rho$ is at most $C\mathcal D_N(v)/R$. In fact
$$
 v_{B'}-v_S=x(v)+\tfrac12(v_P+v_{Q'})-v_S .
$$
The last two terms together are controlled by the two I marks used for the transfer in §3, via their $\Delta,\delta$. The T weight in $\mathcal D_N$ is $q p^{-3}\mu_N(Y)$ for the indicated vertex, and the I weights are larger by $p/q$. A vertex is used on bounded area in $(x,\rho)$ since the face maps are linear of rank two with constant nonsingular area factors. Each datum identifies the vertex up to bounded multiplicity because the additional point is the only other point near the pair. The I data also have bounded multiplicity by the two possible extensions. These facts and convexity of the square prove the bound.

After replacement the two-point configurations on each face straddle $j_0=\lfloor x\rfloor$ at distances of order $\rho$. Move their left point to $j_0-1$ and then their right point to $j_0+1$ using unit steps. This is a common destination on the two faces. Each step is an I move with weight $p^{-2}\mu_N(Y)$ in $\mathcal D_N$. For fixed $\rho$ the multiplicity is bounded in the sum over $j_0$, vertices and sides. The other nearby point fixes $j_0$ up to a bounded list of offsets from the rounded face coordinates on the first leg, and fixes it directly on the second. Edges are traversed at most once per leg. Cauchy–Schwarz over $O(R)$ steps gives a squared difference after collapse bounded in $d\nu$ by $C q R\mathcal D_N(v)$. The radial integral of $1/\rho$ is at most $\log 2$ in this band. Using the two face estimates in (15) proves the second line of (13).

## 6. The matched finite parts

Let $E_o(\epsilon)$ be the integral of $Q_I(r^o)$ over continuum height at least $\epsilon$. With $E_i$ of §4 put

$$
 B_c=\lim_{R\to\infty}\{E_i(R)-\Lambda\log R\}
       +\lim_{\epsilon\downarrow0}\{E_o(\epsilon)+\Lambda\log\epsilon\}.
 \tag{16}
$$

Both limits exist. For a band at fixed lattice radii take $N\to\infty$ in (13) to get errors $O(R^{-1/2})$. At fixed rescaled radii the errors are $O(\sqrt\epsilon)$. Thus the limits follow by dyadic summation, including a last partial band. In applying this argument a boundary of fixed lattice height always belongs to the upper band, and at a continuum cutoff below the cap there is no atom.

At fixed $R$ and $\epsilon$, the omitted interval from $R$ to $\epsilon N$ has squared norm
$\Lambda\log(\epsilon N/R)+O(R^{-1/2}+\sqrt\epsilon)$,
and its pairing has dual norm at most $C(R^{-1/2}+\sqrt\epsilon)$. It follows that

$$
 \|r_N\|_N^2=\Lambda\log N+B_c+o(1).
 \tag{17}
$$

Also $\langle r_N,jv\rangle_N$ is uniformly bounded for $\mathcal D_N(v)\le1$, using any fixed two cutoffs at first. In the next sections only the two truncated ends are needed to pass to the limit in the variational problem.


## 7. The continuum energy and its approximation

We describe the continuum domain explicitly to control the infinitely many possible particle numbers. On $L^2(\mu)$ use the marked gradient $\partial_x u(Y\cup\{x\})$ and the form

$$
 \mathcal A(u)=\tfrac12\int |\partial_x u(Y\cup\{x\})|^2\,dx\,\mu(dY) .
$$

Initially use the following family and then take its form closure. Include the two ground indicators. For $r\ge1$ let $A_z$ range over unions of alternating arcs with $2r$ distinct endpoints $z$ on the circle. Use sorted coordinates in $[0,1)$ and both choices of alternating arcs. Integrate over the sorted simplex with Lebesgue measure and sum over the choices. The tests are
$$
 W_\varphi(X)=\int \varphi(z,A_z)\,e^{|A_z|/2}
                             1_{\{X\cap A_z=\varnothing\}}\,dz .
 \tag{18}
$$
The weight is smooth across the circular seam with the corresponding interchange of the two choices, smooth up to the faces on each sheet, and vanishes at endpoint collisions. It suffices to take determinants of exponentials $\exp(2\pi i(n_j+\alpha) z_i)$, with distinct integers $n_j$. For $\alpha=1/2$ use equal signs on the two choices. For $\alpha=0$ use opposite signs. Cyclic sorting has permutation sign $-1$, giving exactly the seam rule. Take real and imaginary parts.

These tests are Lipschitz under movement of a point and remain so for inserting one next to another with cost bounded by their distance times a constant. Indeed the indicator can change only if an endpoint lies between the two positions. In every open ordered particle chamber they are smooth by integrating over the allowed subintervals. The measure $dx\,\mu(dY)$ exactly counts the choices of a point to differentiate, by the Poisson factorial weights. Hence the gradient is closable by the ordinary interior weak derivative on each chamber. Denote its closed domain by $\mathcal V$ and the associated nonnegative operator by $\mathsf A$.

### A graph core

We give the details justifying this choice of domain. In (18) take endpoints on the cell boundaries of the $N$-cycle, arcs made of whole cells, replace $e^{|A_z|/2}$ by $p^{-\# A_z/2}$ using the number of covered cells and use the Riemann weight $q^{2r}$. Denote this test by $W_{\varphi,N}$. It converges strongly to (18). Its differences on a mark are $O(q)$ uniformly by the endpoint count. In the marked measure $\Delta W_{\varphi,N}/q$ on I tends strongly to $-\partial_x W_\varphi$. Indeed for a move across a cell boundary only endpoints on that boundary matter. The remaining endpoint sum is the Riemann sum for the derivative obtained by moving that integration boundary. Coincident constraints have zero limiting measure and the uniform bound applies. The $\delta$ coordinate costs $o(1)$ in $\mathcal D_N^*$ by the factor $e_q$ and all nonisolated terms cost $O(q)$.

We claim that $\mathcal D_N^* W_{\varphi,N}$ converges strongly as an operator action, with limit
$$
 \left(\sum_{j=1}^{2r}\left(\tfrac18+2\pi^2(n_j+\alpha)^2\right)\right)
 W_\varphi + \text{a function in the closed span of lower levels}.
 \tag{19}
$$
For the normalized lattice void indicator, each boundary contributes itself minus $\sqrt p/(1+p)$ times the two indicators from moving the boundary by one cell, each normalized for its own length. This follows directly by refreshing the straddling bond, where the probability of a particular vacant end conditional on a nonempty bond is $p/(1+p)$. When two endpoints meet they are removed. Transfer the noncolliding shifts to $\varphi$. The face values vanish and the determinant is an eigenfunction of the sum of these symmetric differences with Dirichlet face values, including at a one-cell separation. Each frequency contributes $q^{-2}(1-2\sqrt p\cos(2\pi q(n_j+\alpha))/(1+p))$. This gives the first term of (19).

For the remaining terms insert a one-cell island or hole into a lower-level pattern. For each possible insertion the weight, relative to the lower Riemann weight $q^{2r-2}$, is $-2\sqrt p\,\varphi(z,A_z)/(1+p)$ because the two inward moves remove that pair. The value of $\varphi$ is $O(q)$ uniformly, and divided by $q$ it tends to the one-sided splitting derivative at every interior insertion point. Thus summing over insertion sites gives a uniformly bounded coefficient with an ordinary integral limit. Omitting sites touching an existing boundary has vanishing cost. This proves strong convergence by bounded convergence, including level zero (the full and empty arcs). The lower-level functions belong to the stated closed span since the determinants span the endpoint $L^2$ spaces by antisymmetric Fourier expansion on the two sheets and the integral map is bounded.

The tests are total. Approximating a fixed union of arcs by local averages in endpoint space gives its void indicator in $L^2$ since endpoints almost surely miss the points. Products of void indicators correspond to unions and determine the configuration law, for instance by rational intervals. Testing (19) against the lattice tests by the reference form identifies the limiting action with $\mathsf A W_\varphi$. This uses the gradient convergence just proved. The range of $1+\mathsf A$ on the test span is dense by induction on $r$ in (19), starting with the ground indicators. Consequently this span is an operator core, since $(1+\mathsf A)^{-1}$ maps $L^2$ continuously to the graph domain.

The same reference testing, or the single-arc weight proportional to $\sin(\pi|A_z|)$ in (18), gives $\mathsf A f=A f$. For the single arc, integrating the possible starting point of a void of length $y$ gives $\sum_i(s_i-y)_+$, hence exactly the uncentered sum of $F$. In particular $f$ is in the test span after centering. The reference spectral separation passes by these test limits to the form:
$$
 \mathcal A(u)\ge(A+\pi^2)\|u\|^2
 \quad (u\perp f,\ 1_{\varnothing},\ 1_{\ne\varnothing}).
 \tag{20}
$$

### Weak limits and recovery

Let $v_N$ have bounded $\mathcal D_N$ and norm. After subsequence extraction let $u$ be its weak limit via the isometry of §4. On I extract weak limits
$$
 (\Delta v_N/q,\ \delta v_N/q)\rightharpoonup (g,\xi)
$$
in the marked space of (10). The vacant conditions are implemented by zero extension and the exact weight by the square root of the density as in §4. These factors tend to one relative to marked probability on each fixed separated sector. Ordinary difference quotients give $g=-\partial_x u$ in each open chamber. In detail, against a smooth compactly supported marked test there, the two singleton values have the same weight. Move the unit shift to the test and sum over which point was marked. The limiting pairing is the integral of $u$ against the derivative of the test. Such tests are dense in the marked space.

In fact $u\in\mathcal V$. We have $\mathcal D_N^*\le C\mathcal D_N$ in form order directly on bonds. Pairing with (19) therefore gives
$$
 |\langle u,\mathsf A W_\varphi\rangle|\le
 C\sqrt{\mathcal A(W_\varphi)}
$$
also for linear combinations. By the graph core this holds on the operator domain. Apply the spectral theorem with bounded spectral cutoffs of $u$ as tests to get $u\in\mathcal V$. Its closed gradient agrees with the chamber derivatives by closability. This argument enforces the contact conditions implicit in (18), which would be lost by using just interior gradients.

Conversely, for tests in (18) evaluate the continuum function at the scaled midpoints of the runs. The resulting lattice recovery converges strongly in norm, has $\Delta/q\to-\partial_x u$ and $\delta/q\to0$ strongly on I, and has vanishing energy elsewhere. The midpoint removes the first-order error in $\delta$ on separated configurations. For domination the displacement or collapse of the affected runs changes the function by at most $q P(K)$ by the Lipschitz property, including nonisolated moves. A second recovery with norm tending to zero realizes any smooth $\xi$ of bounded separated support and finitely many exterior counts. Give a configuration having just one adjacent doubleton and otherwise isolated points the value $q\xi$ at the doubleton midpoint and the remaining points, and give other configurations zero. On a separated I mark its only contribution is to $\delta/q$. Other I configurations have probability $O(q)$ of an exterior adjacency and the differences are $O(q)$. Nonisolated energy again vanishes. Such $\xi$ are dense in the marked $L^2$ space. These two recoveries have limiting quadratic energy $\mathcal A(u)+2\|\xi\|^2$, and pair against every bounded sequence by the corresponding weak limits.


## 8. The graph at fixed lattice spacings

The remaining tests live on the inner marks of §4. Take finite sets of offsets modulo translation. The variable $\zeta$ on a set of three sites with an adjacency is fixed at zero. The free variables are on separated triples (gaps at least two) and four-site sets with an adjacency. Evaluate $j_m\zeta$ by the same differences as in §3 on each inner mark. Only three- and four-site states occur in these differences. For every $(x,Y)$ the graph energy is

$$
 \mathcal G(\zeta)=\sum_m Q_m(j_m\zeta).
$$

Equivalently, from each three-site set add one neighboring site, with weight one for one occupied neighbor and $c$ for two. These are all edges, counted once per allowed addition on a translation representative, with parallel edges retained. Indeed this is the original bond formula before grouping. Each three-site vertex of the free part can move one point by a unit step via a four-site set. Closing a gap down to adjacency gives a path to the fixed vertices, and every free four-site set has a deletion to a triple. Thus the energy is a norm squared on the free values.

The graph has $O(R^2)$ vertices of diameter at most $R$, bounded degree and edge lengths at most one in the diameter variable. There is no extra condition at infinity on finite-energy functions. First truncate their values at a large magnitude, with convergence in energy by dominated convergence on edges. Next multiply a bounded function by a cutoff equal to one up to diameter $R$, decreasing linearly in log diameter to zero at $R^2$. The energy of the cutoff differences is $O(1/\log R)$ by dyadic counting. The product rule on edges gives convergence in energy. This proves density of finite support. The energy space is complete since values at each vertex are controlled by a finite path to the fixed set. We use its $L^2(dx\,\mu(dY))$ version with norm squared $\int\mathcal G(\zeta)$. Finite graph support with smooth coefficients on separated compact sets of finitely many exterior counts is dense by the same argument.

### Why the fixed vertices have value zero

Consider again $v_N$ of bounded norm and energy. For a fixed pattern near a lattice origin $j$ subtract $v_N(Y\cup\{j\})$ from the value at the pattern with exterior $Y$. Work first with the origin and all exterior points at fixed positive macroscopic separation. Here $j$ may change by any fixed number of cells without changing the subtracted value in the weak limit. In fact an isolated singleton move has mean square difference $O(q^2)$ in marked probability. With one additional specified nearby site the analogous estimate for a facilitated edge between two and three points is $O(q)$. In general a birth from $m$ local points to $m+1$ has weight relative to marked probability in $\mathcal D_N$ of order $q^{m-3}$, from the product weight of the $m$ sites and the refresh factor $q$ summed over $N$ origins. This estimate is two-sided on any fixed finite pattern list.

Any two-point set at bounded separation can be joined to a singleton by finitely many such moves with at most two points on the smaller side of each edge. A triple with an adjacency can first delete a point. Hence the subtracted values at the fixed vertices tend to zero in mean square locally. At every free vertex the subtracted values are bounded in local marked $L^2$ by the finite path estimate. Extract weak limits on a countable exhaustion. Changing the anchor by a fixed number of sites translates smooth tests by $O(q)$ and changes the subtracted singleton by $o(1)$ in norm, so these limits depend only on the translation class. The limits of the mark differences are exactly $j_m\zeta$. They hold weakly also for each whole fixed mark with no separation cutoff: the differences have a uniform $L^2$ bound from the mark weight, and the separated tests are dense. This does not require any bound on the subtracted values in rare overlapping clusters. The full integrated graph energy is finite by weak lower semicontinuity on finite lists of distinct marks. Such lists at separated configurations have no double counting for large $N$.

### Recovery of graph tests

For a finite graph test as above, put its value on the indicated cluster, evaluating at the scaled leftmost site and exterior points. Only translations with the cluster separated from the exterior by a fixed positive macroscopic distance enter the support. Use smooth zero extensions at the support boundary. The exterior is made of singletons, with one additional convention: if it has a single doubleton, use its midpoint as one exterior point. Give other configurations zero. Use cyclic offsets near the seam. This convention is needed since a birth beside a distant singleton can carry nonvanishing scaled weight.

Here are details of the energy count. For fixed support bounds, a local pattern of $m$ sites has probability $O(q^{m-1})$ after summing over the origin. In the birth representation its outgoing scaled edge weight is $O(q^{m-3})$ for a bounded number of allowed birth positions, with an additional factor $O(q)$ if a distant doubleton is required. A free three-site pattern admits no internal death. From it the internal births give exactly the four-site neighbors. Conversely every internal death from a four-site pattern is included from its three-site side, even when that triple is fixed. These edges with singleton exterior have the limiting graph weights. Additional internal births from four points or internal edges with an exterior doubleton have vanishing total weight. An exterior birth at a singleton with previously separated exterior changes the recovered value by $O(q)$ by the midpoint convention. Exterior edges involving a further birth when a doubleton is already present have vanishing weight. The reverse of the first exterior birth is the only exterior death to check on the support. These cases exhaust edges incident to a nonzero value. Separation and finite support ensure that the same cluster is identified on neighboring configurations whenever both are in this support. The lattice norm tends to zero and the energy tends to $\int\mathcal G(\zeta)$. Its pairing with any bounded-energy sequence tends to that with the weak graph differences. The two recoveries of §7 have vanishing energy on any fixed list of these marked patterns, so all three limiting energy contributions are orthogonal.

## 9. Passing through the optimization

Put $\mathcal V_\perp=\mathcal V\cap\{1_\varnothing,1_{\ne\varnothing},f\}^{\perp}$. For $u\in\mathcal V_\perp$, a marked $L^2$ function $\xi$, and an integrated finite-energy graph function $\zeta$, put

$$
 \mathcal Q(u,\xi,\zeta)=
 \mathcal A(u)-A\|u\|^2+2\|\xi\|^2+\int\mathcal G(\zeta).
$$

For the outer and inner cutoff regions in §§4–6 let

$$
 \begin{split}
 \mathcal R_{\epsilon,R}(u,\xi,\zeta)={}&
 \int_{\text{height}\ge\epsilon}
      Q_I(r^o,(-\partial_x u,\xi))\,dx\,\mu(dY)-A\langle H,u\rangle\\
 &+\int\sum_{\text{height}<R}Q_m(r_m^i,j_m\zeta)\,dx\,\mu(dY).
 \end{split}
 \tag{21}
$$

The limits exist in the norm dual to $\mathcal Q$ as $\epsilon\downarrow0$, $R\to\infty$. Indeed the band estimates (13) pass to either end by the recoveries on a dense set with the other cutoff fixed. At the inner end apply them first to finite graph tests, and at the outer end to the two recoveries of §7. Equation (20) makes the norm with the mass subtraction equivalent to that without it. Dyadic summation gives convergence. Denote the resulting functional by $\mathcal R$. The final coefficient in (2) is
$$
 I_c=\sup_{u,\xi,\zeta}\{2\mathcal R(u,\xi,\zeta)-\mathcal Q(u,\xi,\zeta)\}.
 \tag{22}
$$

For any bounded sequence from (5) with the extracted weak limits, $u$ belongs to $\mathcal V_\perp$ by strong convergence of the reference functions. Equations (9)–(13) give convergence of its linear term to $\mathcal R$, by first fixing the two cutoffs and then taking their limits. The lower bound for the subtracted energy deserves care as weak convergence alone has the wrong sign for the mass term. Use any sum of the three test recoveries with macroscopic component in $\mathcal V_\perp$. Project off the two ground indicators and $f_N$. These corrections vanish in norm and energy. Indeed the projection coefficients tend to zero and $\mathcal D_N(f_N)=O(1)$ by the local $O(q)$ differences. All pairing limits hold unchanged. Apply (3) to the difference of $v_N$ and this projected test and expand. For every limiting test $w$ this gives
$$
 \liminf_N\big(\mathcal D_N(v_N)-A\|v_N\|^2\big)
 \ge 2\mathcal Q((u,\xi,\zeta),w)-\mathcal Q(w).
$$
Taking the supremum over tests gives the required lower bound $\mathcal Q(u,\xi,\zeta)$. Density holds also on the perpendicular space since the excluded functions are in the test span. Conversely each projected recovery attains its limiting quadratic and linear values. This proves convergence of the suprema in (5) to (22) by boundedness of maximizing vectors and subsequence extraction.

Finally $\|g_N\|^2=V+q(V_1+2\langle f,H\rangle)+o(q)$ by §4. Substituting (17), (6) and (5) into (4) gives (1)–(2). The two values of $t$ are $1/4,1/2$. Their squared difference in the order $c=2$ minus $c=1$ is $3/16$ and $a_2-a_1=J$, giving the subtraction in the question.


## 10. Obtaining two-sided bounds

The specification uses only fixed-dimensional operations after truncations. I give details on error control to distinguish a finite-part prescription from fitting long rings. No estimate of the rate of the spectral convergence in (5) is needed.

### Radii

For (16) sum the squared-norm errors of the dyadic end bands. For (21) sum the corresponding dual errors. Each sum is bounded by a constant times $R^{-1/2}+\sqrt\epsilon$. In applying a dual error to (22) work on $\sqrt{I_c}$, the norm of the functional. The conversion from the unsubtracted energy norm costs less than two by (20). The estimates can be used with loose constants. The following is one way to majorize the end-band errors using only the terms in (13) that survive in each limit.

Use $R\ge10^3$ and $0<\epsilon\le10^{-5}$. For a single inner band with radii between $R$ and $2R$ the multiplier is $R^{-1/2}$, and for a single continuum band between $\epsilon$ and $2\epsilon$ it is $\sqrt\epsilon$. For either squared-norm error or action against unit unsubtracted energy, a common overestimate for the constant multiplying these factors is

$$
 C_* = 10^{100}\,\mathbb E[(100+Z)^{100}],\qquad Z\sim\mathrm{Poisson}(1).
$$

For reproducibility, the following bounds give this deliberately large choice.

* On the inner end the formula (12) is exact. On I with three separate sites, only the angular difference remains after the linear slopes cancel, including for the midpoint difference. In T with the further site at distance $s\ge10^3$, collapsing the two states $P,Q'$ gives midpoints a half step to either side. The $D_0$ and $y$ targets are attained, and in $x$ the remaining error is at most $100/s$ from the angle of one gap of length two against a gap at least $s-1$. This follows directly by substituting the three rules of §4, or by using $|U|\le2$ and $|\partial_j\Theta|\le 10/(a+b)$. R has no such tail. Thus the T squared error costs at most $10^7/R$, summing both sides. On I, $|\nabla\vartheta|\le 1/\rho$ and the Hessian norm is at most $2/\rho^2$ on the perpendicular plane. Shifting the triple, taking a forward or a midpoint difference and replacing the coefficient by the angular derivative incurs at most $10^3/R^2$ per coordinate, by the mean value theorem. There are at most $10^4 R^2$ choices per anchor in a band, including the three choices of moving site, since both gaps are below $6R$.
* For the comparison on unit cells the radial and face strips can be enlarged by ten lattice units. In gap coordinates the map to the perpendicular plane has singular values between $1/\sqrt3$ and one. Each strip then has at most $10^6 R$ gap pairs including all choices of moved coordinate, by adjoining unit squares and using the areas of annuli and straight strips. Each edge is used in at most six chains. On a face, the slope of the two varying coordinates in $(x,\rho)$ follows from $(x-\rho/\sqrt6,x-\rho/\sqrt6,x+2\rho/\sqrt6)$ or the reversed reflection. The area for any rounded vertex is at most 100. The additional site and either choice of pair give at most four identifications per vertex, with two possible extensions per I datum. The T and I edge differences used in the face collapse cost at most 100 times their $Q_m$ forms by the displayed formulas in §§3 and 5. These bounds suffice for the strip square roots and face term at the inner end. The collapsed motion term disappears there.
* At the outer end use (10) directly. The marked intensity of triples of radius at most $2\epsilon$ is bounded by $10^3\epsilon^2$ by choosing two other points within $5\epsilon$ of the mark. The fraction lost in the good-region restrictions is bounded in the same count by an additional factor $10^4\epsilon$, by considering one further point, an exterior pair, or an endpoint of the line cut. With any polynomial weight use the factorial moment identity: integrate the specified distinct points with unit intensity, then add an independent process to them. Thus these bounds hold with a factor $\mathbb E[P(Z+5)]$ for a nondecreasing polynomial weight $P$ on the number of points. The marked field is bounded on the band by $10^4(10+K)^4/\epsilon$, with $K$ the total number of points. Indeed the two lists for each of $K$ coefficients contain at most $K$ angles each, the endpoints of a partial sum of gaps move at speed at most one each, and $|U|,|U'|\le2$. On the good region the error from the leading angular derivative is at most $10^4(10+K)^4(1+1/d_4)$ by the same count and the Lipschitz bound for freezing the coefficient, now in continuum units. Integrating $d_4^{-2}$ with the nearest point beyond $100\epsilon$ costs at most $1+2/(100\epsilon)$ before polynomial weights, by integrating the possible nearest point on either side. The leading angular integral loses at most the same excluded mass bound times its bounded coefficient. The unit-cell strips and the uncollapsed face error disappear in this limit.
* For the surviving comparison of collapsed positions in (15), each path has at most $10R$ edges. At fixed radius there are at most $10^4$ uses per edge in the integration over $x$: two faces, at most eight roundings, two legs and fewer than 100 possible integer origins per choice, since the stationary site on that leg fixes the origin to within two cells. The I norm bounds the squared step by twice the quadratic form. Thus the path estimate in squared norm can use $10^7 qR$ after integration in $d\rho/\rho$. The factors $p^{-3}$ tend to one. All cases above enter additively, or through one Cauchy–Schwarz comparison of a squared norm with its perturbation. They are bounded by $C_*$ as stated.

One may therefore use $10 C_*(R^{-1/2}+\sqrt\epsilon)$ for either total end error, including the form norm conversion. This estimate is for the **limiting** end problems. It is very conservative.

### Fixed cutoffs

The inner sum in (16) has finitely many nonzero marks at fixed cutoff. For the outer integrals all marked fields on the retained part are bounded by polynomials in point count and $1/\epsilon$ as above. The same holds without a radius cutoff for the undifferentiated spacing functions. Truncate point count using the Poisson series for these polynomial bounds. Integrate on sorted finite simplices. Subdivision and interval bounds converge: away from coincidence faces and the indicated cutoff surfaces the functions are elementary and continuous, and boxes meeting those null boundaries can use the uniform bounds. The scalar expansions in §3 are finite.

The three variables in (22) are orthogonal. At fixed radii, the $\xi$ contribution is the ordinary $L^2$ completion of the square with weight two. For the graph use the finitely many loaded edges, enlarge to finite graphs and compute the two quadratic optima with zero boundary values and with the exterior edges discarded. The former increase to the answer by finite-support density. For the latter include paths to ground for all loaded vertices. The optima are bounded by the squared norm of the edge load. Along any exhaustion, one can extract a pointwise subsequence of optimizers by fixed paths to ground (irrelevant floating components may be assigned zero). The energy lower bound from every finite edge set gives a finite-energy limit and the load converges, proving convergence from above. These finite quadratic calculations can be done at fixed $L_-,L_+$ or integrated as quadratic forms in the two numbers. Their coefficients are the only dependence on $(x,Y)$ in (12).

For $u$, approximate the retained gradient load in marked $L^2$ by smooth vector functions of compact support in open chambers, with finitely many point counts. This is possible with a checked norm error by the same integration and truncation, using, for example, piecewise polynomial bumps strictly inside boxes. The error in the dual form is bounded by twice its marked norm in the gradient scalar product, by (20). Integration by parts gives an ordinary $L^2$ load, summing the marked derivatives over each point. Include $-A H$ and project away the three excluded directions to obtain a load $b$. Seek a finite linear combination $w$ of perpendicular tests (18). For the corresponding supremum the lower value is
$$
 2\langle b,w\rangle-\mathcal A(w)+A\|w\|^2 .
$$
The excess over this lower value is at most $\|b-(\mathsf A-A)w\|^2/\pi^2$ by (20). This residual can be made arbitrarily small since the tests are a graph core, by enumerating rational combinations and checking the norm. The operator action for the check is (19) with the stated splitting derivative integral. All of these tests and their actions are bounded for each fixed linear combination. This provides converging two-sided bounds in (2), albeit without a claim of fast numerical evaluation.
