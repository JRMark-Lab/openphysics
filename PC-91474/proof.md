# Counting drag peaks in separated frequency bands

For the positive finite spectrum in [PC-91474](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91474), call a group of consecutive lines a band. Its width ratio is its largest frequency divided by its smallest. The gap ratio between two bands is the lowest frequency in the higher band divided by the highest in the lower one. All frequencies here are dimensionless, in units of bath temperature.

**Theorem.** There are absolute constants $\varepsilon>0$, $R>1$ and $X>0$ with the following properties. Partition the lines into $m$ nonempty bands, of width ratios at most $1+\varepsilon$ and successive gap ratios at least $R$.

1. If there is a second band, suppose its lowest frequency is at least $X$. Then the drag has at most $m$ strict local maxima for arbitrary positive strengths. The first band may have any frequency. For a single band there is no frequency restriction.
2. If every line has $x_i\ge X$ and in every band $1\le\sum c_i/x_i^2\le2$, there are exactly $m$ strict local maxima.

Neither the number of lines per band nor the number of bands is bounded. The constants are existential. Section 7 gives a further conclusion conditional on the curvature lemma in the [proposers' note](https://github.com/DelicateNorman/thermal-drag-peaks/blob/e5f832ed9c5c94be7616df75cebc18bbe01536fe/proof.md). Parts 1 and 2 do not use that lemma or any computer-assisted estimate.

## 1. Coordinates and one line

Write $t=e^{-\eta}\in(0,1)$, $z=xt$, $y=x/t$ and $u=t^2=z/y$. Reversing the order of speeds preserves maxima. Put
$$
 L(z)=-\log(1-e^{-z}),\quad I(z)=\int_0^z L(r)\,dr,\quad
 M_x(z)=\frac{x^2}2 D_x(\eta),\quad F_x(t)=\frac{x}2 D_x(\eta).
$$
Using the substitution $r=x(\cosh\eta+s\sinh\eta)$ in the given angular integral with angular variable $s$, and integrating by parts with $-L'(r)=1/(e^r-1)$, gives
$$
 B_x(t):=\frac{M_x(z)}{z}
 =\frac{L(z)+L(y)}{1-u}-\frac{2[I(y)-I(z)]}{y(1-u)^2}. \tag{1}
$$
This is the formula from §2 of the proposers' note. It also follows from the velocity factor of [Guo et al., (3.6)–(3.7)](https://arxiv.org/pdf/2204.10886v1#page=10), with their frequency argument $x/2$ and the opposite sign for the magnitude. With $\partial=t\,d/dt$ at fixed $x$, define
$$
 T_x=F_x'(t)=(1+\partial) B_x=M_x'(z),\qquad
 K_x=\partial T_x=zM_x''(z).
$$
Primes on one-variable functions denote ordinary derivatives in their displayed argument. The derivative of the full drag with respect to $t$ is $T=\sum a_i T_{x_i}$, $a_i=2c_i/x_i>0$. Write $K=\partial T$.

We recall the single-peak argument from §1 of the note, including the limiting hot line $F_0$. Put
$$
 Q(z)=\left(\frac{z}{2\sinh(z/2)}\right)^2,\qquad
 v(z)=z\coth(z/2),\qquad p(z)=\frac z{e^z-1}.
$$
Use $Q(0)=1$. For $C=\cosh\eta$, $S=\sinh\eta$, $q(r)=Q(xe^r)$, set $A=\int_{-\eta}^{\eta}q(r)\,dr$ and $B=\int_{-\eta}^{\eta}\cosh(r)q(r)\,dr$. Integrating the angular integral by parts with the vanishing boundary factor $1-s^2$ gives $2F_x=(CA-B)/S^2$. At $x=0$ this gives $F_0=(\eta C-S)/S^2$. On every compact subinterval of $0<t\le1$, $F_x$ extends smoothly in $x$ through zero by the original integral and the removable singularity of $p$.

Here only, primes denote rapidity derivatives. The logarithmic derivative of $q$ is $2-v(xe^r)$, nonpositive and nonincreasing since $\sinh z>z$ for $z>0$. With $q_\pm=q(\pm\eta)$ and $\lambda=-(\log q)'(-\eta)$, we have $A''\le\lambda(q_--q_+)$ and $\lambda A\le q_--q_+$. Thus $AA''\le(q_--q_+)^2<(A')^2$. The strictly log-concave $A/C$ tends to zero at both ends. Differentiating gives
$$
 S^3(2F_x)'=2C G,\quad G=B-\tfrac12(C+1/C)A,\qquad
 G'=\tfrac12 S^2(A/C)' .
$$
So $G$ first increases from zero and then decreases to $-\infty$, using $B\le2S$ and $A\ge\eta q(0)$. This proves a unique nondegenerate maximum. In the $t$ coordinate, $T_x$ is positive before it and negative after it.

## 2. Isolating an interval of positive curvature

We use an auxiliary function, with $r>0$ a fixed large number distinct from the gap parameter $R$,
$$
 V_x=(1-\partial)(1+\partial/r)K_x,\qquad V=\sum a_i V_{x_i}. \tag{2}
$$
At an interior positive maximum of $K$ one has $V\ge K>0$. At a nonpositive local minimum, $V\le K\le0$. We will count positive intervals of $V$ using its two limiting profiles.

Let $D=z\,d/dz$ on functions of a single argument. For $z$ in a compact subinterval of $(0,\infty)$ and $x\to\infty$, (1) tends to $L(z)$ with any fixed number of logarithmic derivatives. Indeed $u=z^2/x^2\to0$ and $y=x^2/z\to\infty$. The limiting curvature and its transform are
$$
 K_\infty=Q-2p,\quad J=(1-D)K_\infty=(v-3)Q,\quad
 J_r=J+DJ/r . \tag{3}
$$
For these and subsequent identities use
$$
 Dp=p-Q,\quad DQ=(2-v)Q,\quad Dv=v-2Q,\quad D^2v=Dv+2(v-2)Q .
$$

At the other end, uniformly as $z,t\to0$ with $y=z/t^2$ unrestricted, put
$$
 G_0(y)=1+4\bar p(y)-2p(y)-Q(y),\qquad
 \bar p(y)=y^{-1}\int_0^y p(a)\,da .
$$
Then, writing $D=y\,d/dy$ on functions of $y$,
$$
 K_x=-G_0(y)+O(\xi),\qquad
 V_x=-H_r(y)+O(\xi),\qquad
 H_r=H-DH/r,\quad H=1+(v-1)Q,\quad
 \xi=z+t^2(1+|\log t|). \tag{4}
$$
The errors admit the same bounds after any fixed number of $\partial$ derivatives. To check this, subtract $-\log z+L(y)-2I(y)/y$ from (1). For $\ell(z)=L(z)+\log z$ the difference equals
$$
 \frac{\ell(z)}{1-u}
 +\frac{u}{(1-u)^2}
 \left[(1-u)(-\log z+L(y))-2(2-u)I(y)/y+2I(z)/z\right].
$$
Here $\ell(z)=O(z)$ and $I(z)/z=1-\log z+O(z)$ at zero, with the same derivative control on the remainders. If $y\le1$ the logarithms in brackets combine to $(3-u)\log(y/z)$. If $y\ge1$, then $z\ge t^2$ and the functions of $y$ there and their logarithmic derivatives are bounded. This gives the error estimate. Apply $\partial^2+\partial$ to the subtracted expression, use $I(y)=yL(y)+y\bar p(y)$ and then $(1+D)G_0=H$ to obtain (4). In particular $G_0\ge1+Q$, since $y^2p''=(v-2)Q\ge0$ implies $\bar p\ge p-Dp/2$ by the tangent inequality. Both $G_0$ and its logarithmic derivatives are bounded.

We also need the right tail, uniformly on $0<t\le b<1$ as $z\to\infty$. For each fixed nonnegative integer $j$,
$$
 \partial^j T_x=\frac{-z e^{-z}}{1-t^2}(-z)^j(1+O(1/z)),\qquad
 \partial^j V_x=\frac{-z^4 e^{-z}}{r(1-t^2)}(-z)^j(1+O(1/z)). \tag{5}
$$
Indeed $L(z)=e^{-z}+O(e^{-2z})$ and $I(\infty)-I(z)=e^{-z}+O(e^{-2z})$ from their exponential series. In (1), $y\ge z/b^2$ makes the upper-end exponentials negligible, including their differentiated terms. The second fraction has an extra $1/y=O(1/z)$ and all derivatives of the rational factors in $t^2$ are bounded. Differentiating the leading exponential gives (5). In particular $K_x>0$ and $\partial K_x<0$ far out in this tail.

## 3. A strict curvature comparison

We prove two inequalities on the limiting profiles,
$$
 D^2\log H\ge-10/3,\qquad D^2\log J<-4\quad(J>0). \tag{6}
$$
First, for $h=(v-1)Q$ put $a=Dv/(v-1)$. Since $D^2v\ge Dv$, we have
$$
 D^2\log h\ge-Dv+a-a^2\ge-v-v/(v-1)^2 .
$$
Here $0\le a\le v/(v-1)$. The logarithmic curvature of $1+h$ is at least $h/(1+h)$ times that of $h$, by differentiation. For $2\le v\le4$, $Q\le1$ gives the bound $-(v-1)-1/(v-1)\ge-10/3$. For $v\ge4$ we have $z>3$ and $v-z=2p(z)<1/3$, so $Q=v^2/(4\cosh^2(z/2))\le 2 v^2 e^{-v}$. To get the same $10/3$ bound it suffices that
$$
 h\big(v-10/3+v/(v-1)^2\big)\le10/3 .
$$
For $v\ge4$, $v/(v-1)^2\le4/9$ and $Q\le(3/2)v^2e^{-v}$ since $e^{1/3}<3/2$. Thus the left side is at most $(3/2)v^3(v-26/9)e^{-v}$. Using $v-26/9\le9v^2/104$ and maximizing $v^5 e^{-v}$ gives at most $27\cdot5^5/(208 e^5)<10/3$, as claimed.

For $J>0$ put $w=v-3>0$ and $a=Dv/w$. Then
$$
 D^2\log J=-Dv+a-a^2+2(w+1)Q/w.
$$
When $0<w\le1$, we have $z>5/2$ and $Q<2/3$, by evaluating $v$ and $Q$ at $5/2$ and using monotonicity. Thus $Dv>w+5/3$, and the last display is at most
$$
 -w-1/3-1/(3w)-25/(9w^2)<-4 .
$$
When $w\ge1$, $z>3$ and $Q<1/2$ (one can use $z>7/2$, since $v(7/2)<4$). Thus $Dv>w+2$, giving the upper bound $-w-1-1/w-4/w^2<-4$, as $w+4/w^2\ge3$. The elementary tests here follow directly from $v=z+2z/(e^z-1)$ and $Q=z^2e^z/(e^z-1)^2$.

Fix $r$ sufficiently large. Since $H\ge1$ and its logarithmic derivatives of every fixed order are bounded, $H_r\ge1/2$ and $D^2\log H_r>-7/2$ everywhere. The function $J_r$ has just one positive interval, with two simple endpoints, and $D^2\log J_r<-15/4$ on it. Here are the details. On compact sets $J_r\to J$ smoothly. At the simple zero of $J$, use the strict inequality
$$
 J D^2J-(DJ)^2+(15/4)J^2<0
$$
which persists in a neighborhood. Near zero argument $J_r$ is uniformly negative. For all sufficiently large arguments put $B=D\log J$. There $B=3-z+O(1/z)$ and $DB,D^2B=-z+O(1/z)$ by (3). Thus $J_r=J(1+B/r)$ crosses down exactly once there, and while positive its logarithmic curvature is
$$
 DB+\frac{D^2B}{r+B}-\frac{(DB)^2}{(r+B)^2}<-4 .
$$
These statements give the claimed interval and bounds. Fix $0<l<L<\infty$ with both endpoints of that interval strictly inside $[l,L]$. We may take $l$ smaller and $L$ larger so that (4) makes $V_x$ strictly negative for $z\le l$ and all sufficiently small $t$, and (5) makes it strictly negative for $z\ge L$ on the same range of $t$.

## 4. The high-speed end, uniformly over the strengths

We use a sequential argument. Consider any sequence of finite spectra with band widths tending to one uniformly and gap ratios tending to infinity uniformly. The numbers of bands and lines can vary. Suppose the bottom bands have all their frequencies bounded by a fixed $A$ and the remaining $h$ bands have minimum frequency tending to infinity, uniformly over these $h$ bands. Either group may be empty. We call the latter the high bands. Choose $t_0>0$ small enough that bounded frequencies have $xt_0\le l$ and satisfy $K_x<0$, $V_x<0$ for $0<t\le t_0$, by (4). On this interval their $|\partial K_x|/|K_x|$ are uniformly bounded. Shrink $t_0$ further so all bounded lines have $T_x(t_0)>0$, bounded below by a fixed constant. This is possible by single-line unimodality, nondegeneracy and continuity on the compact frequency range $[0,A]$.

For all sufficiently late spectra, $V$ has at most $h$ positive components on $(0,t_0)$. Indeed each high band with lowest frequency $b$ can contribute positively only within
$$
                         l/2\le b t\le 2L .
$$
These windows are disjoint and lie below $t_0$. In any one window let $U$ be the weighted mean of the $V_x$ in that band, with the positive weights $a_i$ normalized within the band. In coordinates $\log(bt)$, $U$ approaches $J_r(bt)$ in $C^2$, uniformly over the bands. This follows from (1)–(3), since $x/b$ tends uniformly to one. In particular $U$ has a single positive interval with simple endpoints and on it
$$
 \partial^2\log U<-15/4,\qquad |U|+|\partial U|\ge c>0,\qquad
 |\partial^2U|\le C .
$$
These claims are stable on the compact window. At either zero use the strict cross-multiplied inequality from §3 with $U$ in place of $J$.

Every other line gives a negative contribution $-N$ to $V$ in this window, up to its positive weight. We claim $N/U$ is convex in $\log t$ where $U>0$. For lower lines $z=xt\to0$ and $t\to0$ uniformly on the windows. By (4), $\partial^2\log N>-7/2$ for all sufficiently late spectra, using the uniform margin in §3. Hence the positive ratio is log-convex. For higher lines $z\to\infty$ uniformly. Put $a=\partial U/U$. By (5),
$$
 \frac{\partial^2(N/U)}{N/U}
 =z^2+2za+2a^2-\frac{\partial^2 U}{U}+O(z+|a|).
$$
The quadratic form is positive definite in $(z,a)$, and $|\partial^2 U/U|\le C'(1+|a|)$ by the two bounds above. This gives strict convexity even arbitrarily close to the zeros of $U$. The positive set of $V$ in this window is a sublevel set of the sum of these convex ratios with positive weights, hence an interval or empty. This proves the count. No estimate here depends on the total number of tails or on their relative strengths.

Now $K$ is negative near $t=0$ by (4) for each finite spectrum. If $K(t_0)\ge0$ then $\partial K(t_0)<0$ for all sufficiently late spectra. Indeed the high terms of $K$ are positive there with $-\partial K_x/K_x$ tending uniformly to infinity by (5), while the bounded terms are negative with bounded logarithmic rates. Thus every positive component of $K$ has a positive maximum in the interior. Separate two such maxima by a nonpositive local minimum. The sign test after (2) shows that the number of positive components of $K$ is at most $h$.

Finally, if $T(t_0)\le0$, then $K(t_0)>0$. The negative high terms of $T$ have $K_x/(-T_x)$ tending uniformly to infinity there. Their magnitudes must cover all positive bounded terms of $T$, whose $|K_x|/T_x$ are bounded. This also proves that $t_0$ is never a maximum of the drag. Every strict local maximum of the drag gives a downward crossing of $T$ by analyticity. Between two successive downward crossings, $K$ must be positive somewhere. After the last one $K$ must also be positive somewhere, either by $T(t_0)>0$ or by $K(t_0)>0$. These positive points belong to distinct components, since $K$ is negative somewhere at each intervening downward crossing. Hence at most $h$ maxima occur in $(0,t_0]$.

## 5. The compact-speed remainder

If there are no bounded bands, every $T_x$ is negative from $t_0$ onwards by (5) and single-line unimodality. Otherwise normalize the weights $a_i$ so their sum on the bounded bands is one. On $[t_0,b_*]$, for any fixed $b_*<1$ above all the bounded-line peaks, write
$$
                 T=A_j-B_j,
$$
where $j$ indexes the sequence, $A_j$ is the bounded-line derivative sum, and $B_j$ is the negative of the high-line derivative sum. Such $b_*$ exists by compactness, and beyond it all lines have negative derivative. If there are any high lines, then by (5), for every fixed $k\ge0$,
$$
 (-1)^k B_j^{(k)}>0,\qquad
 \frac{|B_j^{(k+1)}|}{|B_j^{(k)}|}\longrightarrow\infty
 \quad\text{uniformly on }[t_0,b_*]. \tag{7}
$$
Here we return to ordinary $t$ derivatives. For a single line the leading factors are $(-x)^k$ relative to $-T_x$, since the lower logarithmic derivatives in $d^k/dt^k$ have lower powers of $z$. Their signs agree between lines at each order, so (7) holds for the sum without any bound on its size. With no high lines set $B_j=0$.

For use also in §7, suppose $A_j\to A_*$ in all fixed $C^k$ norms on this compact interval, where $A_*$ is analytic, positive at $t_0$ and negative at $b_*$. If the total multiplicity of its real zeros is $q$, there are at most $(q+1)/2$ downward crossings of $A_j-B_j$ for all sufficiently large $j$.

To prove this, take disjoint small closed neighborhoods of the zeros. In the complement, where $A_*$ is bounded away from zero, any zero of $A_j-B_j$ must have $A_j=B_j$ bounded below positively. It crosses upward by (7). Near a zero of multiplicity $k$, the derivative $A_j^{(k)}$ is bounded away from zero and has constant sign, and $A_j^{(k+1)}$ is bounded. If this sign is opposite to $(-1)^k$, then $(A_j-B_j)^{(k)}$ has that opposite sign throughout. Otherwise
$$
             (-1)^k(A_j-B_j)^{(k)}
$$
can cross zero only upwards, by (7) at a zero. The statements also hold with $B_j=0$.

If there are $p$ downward crossings nearby, one can choose $2p$ successive values of alternating sign, starting positive. By the mean value theorem, when $2p>k$ the signed $k$th derivative in the last display has at least $2p-k$ alternating samples starting positive. In the opposite-sign case this is impossible, giving $p\le\lfloor k/2\rfloor$. In the other case at most one such sample is possible, giving $p\le\lfloor(k+1)/2\rfloor$. Even $k$ therefore costs at most $k/2$ crossings. For odd $k$ the allowance is $(k+1)/2$ at a downward zero of $A_*$ and $(k-1)/2$ at an upward one. There is one more downward than upward zero, proving the bound. This argument includes horizontal tangencies.

To prove Part 1 by contradiction, if no absolute constants worked, choose counterexamples with width ratios at most $1+1/j$, gap ratios at least $j$ and second-band frequencies at least $j$ whenever a second band exists. Pass to a subsequence on which the first band's lowest frequency tends to infinity or to a finite $x_*\ge0$. In the first case all bands are high and §4 suffices. In the second case the first band is the only bounded one. The normalized bounded-line derivative sum tends to $T_{x_*}$ with all fixed derivatives on the compact interval, since the band's width ratio tends to one. By §1 there is just one simple zero. Thus at most one maximum occurs above $t_0$, and §4 gives at most $m-1$ below. This contradicts the assumed counterexamples.

## 6. Attaining one peak per band

Increase $X,R$ and decrease $\varepsilon$ if necessary. For a band with lowest frequency $b$ test at $t=(\log2)/b$. By (1), $M_x(xt)$ approaches $zL(z)$ uniformly near $z=\log2$ at large $x$. Thus every line in the band has $M_x(xt)$ bounded below by a positive absolute constant at this point. The drag is $\sum 2c_i M_{x_i}/x_i^2$, so the lower weight condition gives a positive lower bound at each test.

Between consecutive bands with lowest frequencies $b<b'$ test also at $t=(\log2)/\sqrt{bb'}$. All tests have $t<1/2$ for large $X$. Since $I$ is increasing, (1) gives
$$
            0<M_x(z)\le C z L(z)\le C'\min(\sqrt z,1/\sqrt z).
$$
At each intermediate test, arguments in the lower band are at most $(1+\varepsilon)(\log2)/\sqrt R$, and in the higher band at least $(\log2)\sqrt R$. Successive bands farther away gain a factor of at least $R$ in the appropriate direction. The upper weight condition gives a total at most $C'' R^{-1/4}/(1-R^{-1/2})$. This is below the first tests for large $R$, uniformly in $m$. The drag tends to zero at both external endpoints. The alternating values thus force at least $m$ interior strict maxima, since the function is analytic and nonconstant. Part 1 gives the reverse inequality.

## 7. Conditional extension without a lower frequency cutoff

**Corollary assuming the curvature lemma of Zhang and Cui.** With some absolute $\varepsilon,R$ as above, Part 1 holds without the second-band frequency assumption.

We specify the external input. The [curvature lemma in §3, proved in §§4–5 of the proposal](https://github.com/DelicateNorman/thermal-drag-peaks/blob/e5f832ed9c5c94be7616df75cebc18bbe01536fe/proof.md) uses interval calculations. We have not run them. Its assertions used here for a finite $x>0$ are that the peak lies at $t<1/4$ and $xt<45/64$, and for $0<t\le1/4$ the following hold.

* $K_x<0$ if $xt\le11/8$.
* $\partial^2\log|K_x|>-7/2$ if $xt\le45/64$.
* Any zero of $K_x$ above the first range crosses upwards, and $\partial^2\log K_x<-7/2$ wherever $K_x>0$.

The hot line has its peak strictly before $1/4$ in the $t$ coordinate. Indeed at $t=1/4$ the rapidity test in §1 gives $G=2S-(C+1/C)\log4>0$ for $C=17/8$, $S=15/8$. Also $K_0<0$ on $0<t<1/4$, with $\partial^2\log(-K_0)\ge-7/2$. For the sign, take $x\downarrow0$. On any compact subinterval there the functions $\log(-K_x)+7(\log t)^2/4$ are convex in $\log t$ and bounded above. A zero of the limit $K_0$ would force their values to tend to $-\infty$ throughout an open interval by convexity. This contradicts analyticity and the nondegenerate hot peak. The non-strict differential inequality follows by smooth convergence.

We need the following consequence with multiplicities. Any positive combination of $F_0$ and one $F_x$ has derivative with at most three zeros counted with multiplicity. If the two peaks coincide there is one simple zero. Otherwise order the lines as $U,W$ by their peaks $t_1<t_2$. Only on $(t_1,t_2)$ can their derivatives cancel. Here $U'<0<W'$ and $K_W=t W''<0$. Write
$$
 a_F=-t F''/F',\qquad B_F=\partial\log |t F''|,\qquad
 g=\partial\log(-U'/W')=a_W-a_U .
$$
Where $U''\le0$ one has $g>0$. Any region $U''>0$ is a final interval by the curvature lemma, and there $U$ must be the finite line. On it $\partial(B_W-B_U)>0$ and
$$
 \partial g=(a_W+a_U+B_W)g+a_U(B_W-B_U).
$$
This identity follows from $\partial a_F=a_F(B_F+a_F)$. Multiplying by the positive integrating factor for the homogeneous part, the derivative of the resulting multiple of $g$ has at most one zero, simple if present. Thus $g$ has at most two zeros counted with multiplicity. Applying Rolle with multiplicities to the logarithm of the ratio minus any constant proves the required derivative bound. This is the two-line comparison in the proposal, used here also for a limiting line and for tangencies.

Now suppose counterexamples exist for arbitrarily narrow and widely separated bands, as in §5 but with no lower frequency assumption. After passage to a subsequence we can split the bands into bounded ones and high ones as in §4. Among the bounded bands, at most one has a nonzero limiting frequency. To see this, use the lowest band frequencies, separating those at most one from those above one. If the smallest frequency above one tends to infinity, take all bands above one as high. Otherwise pass to a finite limit for it and include that band among the bounded ones. Every subsequent band then tends uniformly to infinity. In either case all but the last bounded band tend uniformly to zero by the gap assumption. Empty groups cause no difficulty.

If there are bounded bands, pass to a further subsequence so the last one's frequency and normalized weight converge. On the compact speed interval their normalized derivative sum therefore converges with all derivatives to a single line's derivative or a mixture of the hot and one finite line's derivatives. In the latter case there are at least two bounded bands. Section 5 now allows at most two maxima there in that case, and at most one in the single-line limit. With the high-band count of §4 this contradicts any counterexample to the corollary. The result concerns well-separated bands only. Intermediate gaps in a general spectrum remain open.
