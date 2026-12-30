# Phase resolution and unbiased feedback on nine levels

## 1. Statements and scope

Use the full-rank, simple initial spectrum and ideal feedback of [PC-91512](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91512). A control is a complex Hadamard matrix with unimodular entries, row levels $x=-4,\ldots,4$ and a column ordering. For a column pair write

$$
z_x=\overline{H_{xi}}H_{xj},\qquad p_k=\sum_x z_x^k,\qquad
w=\frac{|\sum_x xz_x|^2}{81}.
$$

Always $p_1=0$. Vanishing of a moment and its absolute value are invariant under row and column phases. Let $S_q$ restrict every control to matrices equivalent by phases and permutations to a matrix with entries in the $q$th roots of unity, denoted $\mathrm{BH}(9,q)$. Write $S_{\rm odd}$ for arbitrary switching across all odd orders. Levels, permutations and time fractions are free.

Define

$$
\delta=\frac{\pi}{6}+\arctan\frac{\sqrt3}{11},\qquad
F(t)=\frac{(\sqrt{27}+2\sqrt{31}\cos t)^2}{81},\qquad
v_*=F(0)=\frac{151+12\sqrt{93}}{81}.
$$

Let $\rho_q=\operatorname{dist}(\delta,(\pi/q)\mathbb Z)$ and $d_q=\operatorname{dist}(\delta,(2\pi/q)\mathbb Z)$, in radians.

**Theorem 1.** A single edge with $p_2=p_4=0$ obeys $w\le v_*$. For odd $q$, an order-nine Butson matrix exists exactly when $3\mid q$. For every such $q$ the exact largest single edge is $F(\rho_q)<v_*$. This maximum ranges over all matrices, edges and level assignments in the stated class.

**Theorem 2.** $S_{\rm odd}=8v_*<80/3$. Every bounded set of odd orders has a strict gap below $8v_*$. Also $S_3=24$, and for every odd multiple $q$ of three with $d_q\le 3/100$,

$$
8F(d_q)\ \le\ S_q\ \le\ 8F(\rho_q).
$$

Consequently the exact answer is $8F(\rho_q)$ whenever these hypotheses hold and $d_q=\rho_q$. This includes $q=9$ and infinitely many other orders. The two-sided estimate holds for all odd multiples of three above 104. We make no general inference of rate attainment from an optimal single edge.

**Theorem 3.** In any finite mixture meeting the unrestricted ceiling test, the first pair and the last pair each satisfy

$$
\mathbb E|p_2|\ \ge\ \frac{(\sqrt{270}-8)^2-70}{14}>0.
$$

In dimension $D>5$, imposing $p_2=0$ on every edge of every control gives a strict gap below $(D^2-1)/3$. The upper limit of the ratio to this ceiling, along dimensions admitting such controls, is at most $507/512$.

The unrestricted question remains open. [Yu, #13703](https://github.com/OpenRSI-Foundation/physics-commons/issues/13703) already obtained $8v_*$ for the four-parameter Fourier family and $26.407\le S(9)\le80/3$ overall. The increment here is an edge criterion, the exact dependence of the edge optimum on every odd alphabet, rate bounds with matching constructions for infinitely many alphabets, and an obstruction applicable to unrestricted mixtures. No classification of order-nine matrices is assumed or claimed.

## 2. From edges to rates

We use [Yu's reduction, §§2–3](https://github.com/hmyuuu/OP/blob/95babb686446b780ccc500875c71e22f29051207/proposals/op-0074-ubb-feedback-purification-d9/sources.md) and its [restricted-class version, §2](https://github.com/hmyuuu/OP/blob/dab4bc1ee33d34ffa984d5e5d7ebe18cc5ec0852/problems/op-0074-ubb-feedback-purification-d9/proof.md). Here are the precise implications needed.

* A uniform bound $w\le v$ on all allowed edges gives speed at most $8v$. Indeed, in time $\tau=\gamma t$, the instantaneous logarithmic decay of $L$ equals eight times the average of edge weights with probabilities proportional to $\lambda_i\lambda_j$ for $i<j$. This follows from the order-two principal-minor identity, valid at ties. Integration gives $L(\tau)\ge L(0)e^{-8v\tau}$ for each record, hence also for the mean. Compactness of a union over orders is unnecessary.
* Write $W(M)$ for the sum within the first $M$ columns. A single allowed array satisfying $W(M)\ge(M-1)v$ for $2\le M\le9$ gives speed supremum at least $8v$ if arbitrary column permutations are allowed. Yu's sufficiency argument works in the convex hull of just those permutations. It orders the average rates by adjacent swaps, introduces a small uniform component, and uses the uniform component to prepare separated eigenvalues before finite-period switching. All these controls use the same alphabet. We claim a supremum over protocols, without requiring an individual protocol at the limiting rate.

In dimension nine every row has weight sum $2A$ with $A=10/3$, by taking a diagonal entry of $X^2$. Total weight is $9A$. If $W'(k)$ is the weight within the last $k$ columns, then

$$
W(9-k)=(9-2k)A+W'(k). \tag{1}
$$

Thus checking both ends through four columns suffices for a proposed $v\le A$. For $k=0,1$ the reverse weight is zero.

## 3. The edge splits into three triangles

If $p_1=p_2=p_4=0$, Newton's identities give $e_1=e_2=e_4=0$ for the elementary symmetric functions of the nine phases. In particular the term involving $p_3$ in the fourth identity has coefficient $e_1=0$. Unimodularity gives $e_{9-j}=e_9\overline{e_j}$. The polynomial with these roots therefore has the form

$$
T^9-e_3T^6+e_6T^3-e_9.
$$

Its roots, with multiplicity, form three triples $\lambda_a(1,\omega,\omega^2)$ with $\omega=e^{2\pi i/3}$. This assertion concerns one pair of columns at a time. Different pairs need not have a common partition.

For odd $q$ first remove arbitrary equivalence phases. The automorphisms of the cyclotomic field that square or fourth-power each $q$th root send $p_1=0$ to $p_2=p_4=0$. Each $\lambda_a$ can be chosen among the roots in the edge. In particular $\omega$ is a quotient of two $q$th roots, so $3\mid q$. Conversely the tensor product of two order-three Fourier matrices works if $3\mid q$.

For a triple of levels define

$$
s_a=\sum_{b=0}^2 x_{ab},\qquad Z_a=\sum_{b=0}^2 x_{ab}\omega^b,\qquad
N_a=|Z_a|^2=\frac{3\sum_b x_{ab}^2-s_a^2}{2}.
$$

The edge numerator is $|\sum_a\lambda_a Z_a|^2$, bounded by $(\sum_a\sqrt{N_a})^2$. These are the triple sums of [Yu, §§3–5](https://github.com/hmyuuu/OP/blob/dab4bc1ee33d34ffa984d5e5d7ebe18cc5ec0852/problems/op-0074-ubb-feedback-purification-d9/proof.md). We give a short separation proof because the gap to other partitions matters for discrete phases.

**Partition gap.** Apart from

$$
\{-4,1,2\},\quad\{-3,0,3\},\quad\{-2,-1,4\}, \tag{2}
$$

the squared sum of lengths is less than $264$. In (2) the squared lengths are $31,27,31$.

Indeed, $\sum_a N_a=90-\sum_a s_a^2/2$. Integer sums with total zero have squared sum $0,2$ or at least $6$. In the last case Cauchy–Schwarz gives at most $261$. For zero sums the triple containing zero is $\{-j,0,j\}$. Among the three remaining positive numbers two must add to the third, giving $j=2,4$. The squared lengths are respectively $(12,39,39)$ and $(48,21,21)$, both giving less than $264$.

For squared sum two let $N$ be the squared length of the zero-sum triple. Its possible values are $3,12,21,27,39,48$, by listing opposite pairs with zero or positive pairs adding to at most four and their negatives. The sum of all squared lengths is $89$. The bound

$$
\sqrt{N}+\sqrt{2(89-N)}
$$

increases up to $89/3$ and decreases thereafter. For $N\le21$ or $N\ge39$ its square is at most $\max(157+4\sqrt{714},139+20\sqrt{39})<264$. The remaining case $N=27$ forces $\{-3,0,3\}$. The sum-one triple is one of $\{-4,1,4\},\{-2,-1,4\},\{-2,1,2\}$. The first and last give the other lengths $7,\sqrt{13}$, the middle gives (2). This proves the gap and the bound $w\le v_*$.

## 4. Exact optimization with discrete phases

Put $m=\sqrt{31}$ and $n=\sqrt{27}$. For (2) choose orders $(-4,1,2),(-3,3,0),(-2,-1,4)$. The arguments of their $Z$ values are

$$
\pi+\theta,\quad 5\pi/6,\quad 4\pi/3-\theta,
\qquad \theta=\arctan(\sqrt3/11).
$$

Each reordering amounts to multiplication by a power of $\omega$ and possible conjugation. Simultaneously conjugating the entire sum preserves its magnitude, so we can fix the middle orientation. Relative to that middle argument, the two outer arguments, modulo $2\pi/3$, are independently

$$
\alpha\in\{\delta,\sigma\},\qquad
\beta\in\{-\delta,-\sigma\},\qquad \sigma=\pi/3-\delta.
$$

Let $h=2\pi/q$. Multiplication by arbitrary $q$th roots shifts these angles by multiples of $h$. Since $q/3$ is odd, $\pi/3\equiv h/2\pmod h$. Thus each outer angle has circular distance at least $\rho_q$ from the middle. Their difference is congruent to $2\delta,-2\delta$ or $h/2$ modulo $h$, with distance at least $2\rho_q$, since $\rho_q\le h/4$. All three minima hold at once by choosing the same branch for the two outer triples and reducing its opposite angles to $\pm\rho_q$ in some order. Expanding the squared magnitude into pairwise cosines now gives exactly $(n+2m\cos\rho_q)^2$.

Every phase assignment used here has an actual completion. For $a=-1,0,1$ and $b,g,k=0,1,2$ take

$$
H_{(a,b),(g,k)}=\omega^{bg+ak}P_a^{\,g},\qquad P_a^q=1. \tag{3}
$$

For distinct $g$ the sum over $b$ vanishes, and for identical $g$ and distinct $k$ the sum over $a$ vanishes. The edge $(0,0),(1,0)$ uses precisely $\sum_a P_a Z_a$. Equation (3) specializes Yu's Fourier construction. Its role here is to complete an edge chosen by discrete optimization.

To see that (2) wins for $q\ge15$, use $\rho_q\le\pi/30<0.105$ and $\cos\rho_q>0.994$. The elementary bounds $n>5.196$ and $m>5.567$ give $n+2m\cos\rho_q>16.25>\sqrt{264}$. For $q=9$ define $\varepsilon=2\pi/3-3\delta$. Direct substitution gives

$$
\cos\delta=\frac{5\sqrt3}{2\sqrt{31}},\qquad
\sin\delta=\frac{7}{2\sqrt{31}},\qquad
\sin\varepsilon=\frac{19}{62\sqrt{31}}.
$$

Since $\pi/6<\delta<\pi/3$, the last identity and $\sin(0.06)\ge0.06-0.06^3/6$ imply $0<\varepsilon<0.06$. Thus $d_9=\rho_9=\varepsilon/3<0.02$, and the same comparison applies.

For $q=3$ each of $1,\omega,\omega^2$ occurs three times, by $p_1=0$. The level sums $s_j$ of the three equal-phase groups satisfy $\sum s_j=0$ and $|s_j|\le9$. Hence $\sum s_j^2\le162$ by the vertices of that hexagon. The numerator is $\frac32\sum s_j^2\le243$, exactly $81F(\rho_3)$ because $\rho_3=\sigma$ and $\cos\sigma=3\sqrt3/\sqrt{31}$. The construction above attains it.

Finally $2\cos(2\delta)=13/31$ is rational and nonintegral. If $\delta/\pi$ were rational, this number would be a sum of roots of unity and hence an algebraic integer. Therefore $\rho_q>0$ for every finite $q$. This completes Theorem 1.

## 5. Simultaneous prefix inequalities

For $q=3$ take (3) with $P_a=1$ and $x_{ab}=3(b-1)+a$. The three columns at any fixed $k$ have all mutual weights $3$. Order the columns by $k$ and then $g$. Each end has a pair of weight $3$, a triple of weight $9$, and a four-column sum at least $9$. Equation (1) proves feasibility at $v=3$.

Now take any odd multiple $q$ of three with $d_q\le0.03$. In (2) choose the $+\delta$ triple at $a=1$, the $-\delta$ triple at $a=-1$, and the middle one at $a=0$. A cyclic reordering of the negative-angle triple removes its extra $2\pi/3$, so that $Z_a$ has argument $5\pi/6+a\delta$. Choose $\ell$ nearest to $q\delta/(2\pi)$, set

$$
r=\delta-2\pi\ell/q,\qquad P_a=e^{-2\pi i a\ell/q},\qquad
\phi=3\delta-2r,\qquad v=F(r).
$$

Use (3). In passing from group $g$ to group $g+1$ with $k$ increment $\Delta$ modulo three, the weight is $F(r+2\pi\Delta/3)$ for $g=0,1$ and $F(\phi+2\pi\Delta/3)$ for $g=2$ wrapping to zero. This follows by inserting (3), since the wrapping factor is $P_a^{-2}$. Within a group any distinct pair has weight $t=3/81$, from the three level sums $-1,0,1$. The three wrapping weights sum to $T=(27+2\cdot31)/27=89/27$ by Fourier orthogonality, so $t+T=A$.

Order by successive $k=0,-1,-2$ modulo three, using $g=0,1,2$ in each chain. The first two and last two columns have weight $v$ each. The first and last triples have weight $2v+F(\phi)$. At either end the four-column sum is

$$
2v+F(\phi)+t+F(r+2\pi/3)+F(\phi-2\pi/3)
=2v+A+F(r+2\pi/3)-F(\phi+2\pi/3).
$$

For example the extra column at the start is $(0,-1)$, joining $(0,0)$ within its group, $(1,0)$ by increment $+1$, and $(2,0)$ by a wrapping increment $-1$. The reverse end uses the same increments.

By periodicity and evenness, the subtracted weight is $F(2\pi/3+\varepsilon+2r)$. Its numerator before squaring has absolute value at most

$$
m-n+2m|\varepsilon+2r|<0.38+2(5.57)(0.12)<\sqrt3.
$$

Here we used the unit Lipschitz bound on cosine. Thus the subtracted weight is below $3/81$, whereas $A-v\ge A-v_*>3/81$ since $151+12\sqrt{93}<267$. Both four-column sums exceed $3v$. This proves all prefix inequalities by (1), including the central prefix of length five.

We have shown $S_q\ge8F(d_q)$ under the stated small-angle condition. Theorem 1 gives the other direction. All $q\ge105$ satisfy $d_q\le\pi/q<0.03$. Along $q=6j+3$ the fractional parts of $q\delta/(2\pi)$ are dense by irrationality of $3\delta/\pi$ and the irrational rotation theorem. Infinitely many lie within $1/4$ of an integer, exactly the branch where $d_q=\rho_q$. Also $d_q\to0$, so $S_{\rm odd}\ge8v_*$. The instantaneous bound gives the reverse inequality for any switching protocol. A bounded set of odd orders has maximum edge strictly below $v_*$ by finiteness and Theorem 1. This proves Theorem 2.

## 6. A test without a phase alphabet

Rotate the quotients by one common phase so $\sum xz_x$ is real nonnegative. With $u_x=\Re z_x$ and $c=|p_2|$ we have $\sum u_x^2\le B=(9+c)/2$. Put $t=u_{-4}^2+u_4^2$. By Cauchy–Schwarz on the endpoints and on the other seven levels,

$$
9\sqrt w\le4\sqrt{2t}+\sqrt{28(B-t)}
\le8+\sqrt{70+14c}.
$$

The middle expression is increasing up to $t=2$ because its unconstrained maximizer is $32B/60\ge2$. The square of the right side is concave and increasing in $c$. For a ceiling mixture the expected first weight is at least $A$ by $M=2$, and the expected last weight is at least $A$ by $M=7$ and (1). Jensen's inequality proves Theorem 3's first assertion for each end separately. In particular $p_2=0$ on every edge yields the nine-level rate bound $8(8+\sqrt{70})^2/81<80/3$.

For general $D$ with $p_2=0$, use $w=|\sum x z_x|^2/D^2$ and $\sum u_x^2=D/2$. Cauchy–Schwarz gives $8w\le(D^2-1)/3$. Equality would require $u$ proportional to $x$, with endpoint square $3(D-1)/(2(D+1))>1$ if $D>5$. Compactness of the relaxed real vectors gives a uniform strict gap at each such dimension.

For the limiting gap put $y=2x/(D-1)$ and $b=3/4$. Pointwise,

$$
yu\le \tfrac b2u^2+\max_{|v|\le1}(yv-\tfrac b2v^2).
$$

The maximizing $v$ is $f(y)=\max(-1,\min(1,4y/3))$. On averaging over the uniform level grid and taking the upper limit, the right side tends by Riemann sums to

$$
\frac b4+\int_0^1\left[y f(y)-\frac b2 f(y)^2\right]dy
=\frac{13}{32},
$$

since $\int_0^1 f^2=1/2$ and $\int_0^1 yf=13/32$. The rate divided by $(D^2-1)/3$ is bounded by the largest possible $6(D-1)/(D+1)$ times the squared mean of $yu$. Its upper limit is therefore at most $6(13/32)^2=507/512$. This argument uses only individual edge bounds. It places no restriction on correlations between switching times and the measurement record.
