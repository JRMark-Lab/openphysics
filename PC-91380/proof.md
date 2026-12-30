# A dyadic restriction on the spectrum of an odd quantum walk

Let $A$ be the adjacency matrix of a finite connected simple undirected graph of odd order $n\ge7$. Assume the ordinary real rank of the infinite-time average of the entrywise transition probabilities of $\exp(-itA)$ is two. Fix a dyadic place on the algebraic numbers, with $v(2)=1$, valuation ring $R$ and residue field $k$ of characteristic two. Write $\bar x$ for reduction to $k$. We can work inside a finite Galois extension of $\mathbb Q_2$ containing all the algebraic data, enlarging it as necessary. By uniqueness of the extended valuation, its Galois group preserves $v$ and acts on $k$. The three levels used below are reduction to $k$ (positive valuation of a difference), congruence modulo $\sqrt2 R$ (valuation at least $1/2$), and congruence modulo $2R$ (valuation at least one).

**Theorem 1.** All but at most one eigenvalue belong to a set $I$ on which every pair satisfies
$$
  \frac{\lambda_i-\lambda_j}{2}\in \{0,1\}+\sqrt 2 R. \tag{1}
$$
In particular $(\lambda_i-\lambda_j)^2$ is congruent to $0$ or $4$ modulo $8R$. If a root is omitted, it belongs to $2R$.

**Theorem 2.** For odd $11\le n\le141$, some adjacency eigenvalue has degree at least three over the rationals.

The first statement strengthens the common congruence in Kuprel's Theorem L. The second extends the interval $11\le n\le71$ in Physics Commons [#14586](https://github.com/OpenRSI-Foundation/physics-commons/issues/14586). Neither statement assumes regularity. These are necessary conditions. Existence above order three remains open.

## 1. The common slope

We recall the reduction behind [#14586, §§1 and 5](https://raw.githubusercontent.com/gitchw/physics-commons-contributions/7d73c069db612b6c742225f546a6104a41c3db54/pc91380/proof.md) and [Kuprel's Theorem L](https://raw.githubusercontent.com/Kuprel/oqm-a57/5a651362b16982fcfa99a38a7aa306a22123187f/examples/jepa-Lift.tex). If $E_\lambda$ is the entire orthogonal projector at $\lambda$, time averaging kills every cross term between distinct frequencies. The resulting matrix has entries $\sum_\lambda E_\lambda(u,v)^2$. It is the Gram matrix, with the trace inner product, of
$$
  D_u=\bigoplus_\lambda (E_\lambda e_u)(E_\lambda e_u)^t .
$$
Here each block is restricted to the corresponding eigenspace. Since $\operatorname{tr}D_u=1$ and $\sum_uD_u=I_n$, the points $D_u$ lie on a nonconstant affine line.

Any block of dimension at least two is spanned by the ranges of its two endpoint matrices. Both endpoint ranges must be lines, so the block is two-dimensional and every interior point would have rank two in this block. Thus only the endpoints occur. Weighted by their class sizes, the two block matrices sum to the identity and are perpendicular rank-one projections. Each direction gives an eigenvector supported on its class, of constant nonzero modulus there. The positive Perron vector is constant on each of the two classes by its own block. Orthogonality to it makes both class sizes even, an impossibility.

The spectrum is therefore simple. Every squared eigenvector is affine in one coordinate on the line. We can take that coordinate to be an integral vector $t$ of sum zero with an odd entry. Indeed the vectors $\operatorname{diag} A^h$, $0\le h<n$, span the squared eigenvectors by Vandermonde inversion. Center a nonconstant one by multiplying by $n$ and subtracting its sum, then divide out common factors of two. Put $S=\{u:t_u\text{ odd}\}$ and $E=V\setminus S$. The size of $S$ is positive and even, so $|E|$ is odd.

Scale each algebraic eigenvector to be integral at the place with some coordinate equal to one. Call two columns linked if they are proportional by a unit modulo $2R$. For any pair, interchanging the columns if necessary, their squares satisfy $x_u^2=g y_u^2+C$ with $g\in R$. Choose $r^2=g$. Unless they are linked, a coordinate $a$ of $x-r y$ of minimum valuation satisfies $v(a)<1$. Then $z=(x-r y)/a$ is integral, has a unit coordinate equal to one and satisfies
$$
  z_u^2+(2/a)r y_u z_u=C/a^2 .
$$
Consequently $\bar z=\mathbf 1$. Two disjoint unlinked pairs are impossible by orthogonality and odd $n$. Since linkage is an equivalence relation, some class $I$ has size $m\ge n-1$. Indeed after removing an unlinked pair the rest are linked, and at least one removed column must join that class. The class of size at least $n-1$ is unique and invariant under the local Galois group. Its eigenvalues coincide modulo $2R$ by the eigenvector equation at a unit coordinate. If one root is omitted, trace zero puts it in $2R$.

For $i\in I$, take two other members $j,k$ and linking units $r,s$. Then $x_i^t x_i=(x_i-rx_j)^t(x_i-sx_k)\in4R$. In the affine profile $x_i(u)^2=c_i+d_i t_u$, this gives $c_i\in4R$. The slope $d_i$ is a unit by the existence of odd and even coordinates of $t$ and a unit entry of $x_i$. Rescale by a square root of its inverse and retain the name $x_i$. Thus
$$
 x_i(u)^2=t_u+4b_i,\qquad x_i^t x_i=4n b_i,\qquad b_i\in R. \tag{2}
$$
The rescaling can use algebraic numbers outside the real field. All dot products from here on are bilinear. The $b_i$ are canonical for this $t$, since they are determined by the ratio of intercept to slope. In particular the local Galois group permutes them together with the eigenvalues. Each $\bar x_i$ is $s=\mathbf1_S$.

## 2. Three columns and the two possible residues

For $i,j\in I$ put $z_{ij}=(x_i-x_j)/2$. These vectors are integral since the squares in (2) coincide modulo $4R$. Indeed if the difference of two integral elements has valuation below one, their sum has the same valuation. We have
$$
 z_{ij}(u)^2+x_j(u)z_{ij}(u)=b_i-b_j,\qquad
 x_j^t z_{ij}=-2n b_j,\qquad z_{ij}^t z_{kj}=n b_j \tag{3}
$$
where the dot products use distinct indices. For any $i,j$, $s^t\bar z_{ij}=0$.

There is a useful exact congruence on $S$. For $u\in S$ let $w_u=z_{ij}(u)/x_j(u)$. Since $x_j(u)^2\equiv1\bmod 2R$, we have $w_u^2+w_u\equiv b_i-b_j\bmod 2R$. Choose an integral root $h$ of $h^2+h=b_i-b_j$. The product $(w_u-h)(w_u+h+1)=w_u^2+w_u-h^2-h$ lies in $2R$. The factors differ by the unit $2h+1$, so one belongs to $2R$. Since $-h-1\equiv h+1\bmod 2R$, on $S$ we obtain
$$
 z_{ij}(u)\equiv x_j(u)(h+\epsilon_u)\pmod{2R},\qquad \epsilon_u\in\{0,1\}.
$$
The number of ones is even, by $s^t\bar z_{ij}=0$ and even $|S|$. Using the same base $j$ for two differences, the two cross sums and the constant sum vanish modulo $2R$. Hence
$$
 \sum_{u\in S} z_{ij}(u)z_{kj}(u)\equiv d_{ijk}\pmod{2R},
 \qquad d_{ijk}\in\{0,1\}. \tag{4}
$$

Write $r_i=\sqrt{\bar b_i}\in k$. On $E$, (3) gives $\bar z_{ij}(u)=r_i+r_j$. Reducing the last identity of (3), using (4) and odd $|E|$, yields for every distinct triple
$$
 r_i r_j+r_j r_k+r_k r_i\in\mathbb F_2 . \tag{5}
$$
There cannot be four distinct values. For four such values $a,b,c,d$, subtracting two instances of (5) gives $(a+b)(c+d)=1$. All three pairings would give one, yet their sum is zero. Each repeated value is in $\mathbb F_2$ by applying (5) with that value twice.

**At most $n-4$ indices have $r_i=1$.** To see this, write $B=\bar A$, $a=\bar\lambda_j$ for the common eigenvalue residue and $e=\mathbf1_E$. We have $Bs=as$ and $B\mathbf1=cs$ for some bit $c$. Indeed the degree vector is $\operatorname{diag} A^2$, hence affine in $t$. Its slope and intercept are 2-integral by comparing an odd and an even coordinate of $t$. The intercept vanishes modulo two by the even sum of the degrees. In particular $Be=(c+a)s$.

Fix an anchor $j$, choosing $r_j\ne1$ if possible. On the remaining indices with $r_i=1$ we can write
$$
 \bar z_{ij}=(1+r_j)e+h s+\epsilon_i,\qquad h^2+h=1+\bar b_j,
$$
where $\epsilon_i$ is a binary even-weight vector supported on $S$. The eigenvector equation gives
$$
 (B-aI_n)\bar z_{ij}=\overline{(\lambda_i-\lambda_j)/2}\,s .
$$
The symmetric zero-diagonal matrix $B$ is alternating in characteristic two. Multiplying this equation on the left by $\bar z_{ij}^t$ and using $\bar z_{ij}^t s=0$ gives $a\bar z_{ij}^t\bar z_{ij}=0$. By (2) and orthogonality, $\bar z_{ij}^t\bar z_{ij}=\bar b_i+\bar b_j=(1+r_j)^2$, so $a(1+r_j)=0$. Thus the $e$ term of $(B-aI_n)(1+r_j)e$ vanishes, and $(B-aI_n)\epsilon_i\in k s$. For distinct $i,\ell$ among these indices, (3) gives $\epsilon_i^t\epsilon_\ell=\bar b_j+(1+r_j)^2=1$. Their diagonal dot products are zero.

If at least $n-3$ indices had $r_i=1$, there would still be $n-3$ available after the anchor choice, since $m\ge n-1$. The Gram matrix of $n-3$ such masks is $I+J$ of even order, invertible in characteristic two. Their images in the even-weight space on $S$ modulo its radical $k s$ are independent. Hence $|S|-2\ge n-3$, forcing $|S|=n-1$. They span this quotient. For any two vertices $u,v\in S$, the columns of $B-aI_n$ at $u,v$ therefore differ by a multiple of $s$. On $S$ the symmetric block of $B-aI_n$ has entries $a+f_u+f_v$ with bits $f_u$, as seen by comparing all columns to a fixed one and using its diagonal entry $a$. All the adjacencies to the one vertex outside $S$ agree. One of the two groups with fixed bit $f_u$ contains at least three vertices. They have identical neighbors outside that group and are either all adjacent or all nonadjacent inside it. Over the reals their coordinate differences give an eigenspace of dimension at least two, contradicting simplicity.

There must now be at least one index with $r_j=0$. Otherwise every repeated value is one, and at most two other indices can occur, so at least $m-2\ge n-3$ indices have value one.

**Every index with $r_i\ne0$ is fixed by the local Galois group.** Keep a zero index $j$. For a local automorphism $\sigma$, simplicity and (2) give $\sigma x_i=\pm x_{\sigma i}$. The signs contribute multiples of $s$ when reducing the half-differences. Thus, modulo $ks$,
$$
 \bar z_{i,\sigma i}+\bar z_{j,\sigma j}
 \equiv \bar z_{ij}+\sigma\bar z_{ij}
 \equiv (r_i+r_{\sigma i})e . \tag{6}
$$
The second congruence holds because on $S$ the entries of $\bar z_{ij}$ are a constant plus a binary mask. If $\sigma i\ne i$, take the dot product with $\bar z_{ij}$. The left side is $r_i^2$ by (3), orthogonality, and $r_j=0$, also when $\sigma j=j$. The right side is $(r_i+r_{\sigma i})r_i$. This contradicts $r_i r_{\sigma i}\ne0$. In particular every such $b_i$ is in $\mathbb Q_2$ and reduces to one. The bound on the number of ones shows there are at least three zero indices.

## 3. Lifting the half-differences

We claim $b_i\equiv r_i\bmod 2R$ for all $i$, identifying each bit with its integer representative. This is already established for $r_i=1$. Let $Z$ be the set of zero indices. Suppose $\alpha=\min_{i\in Z} v(b_i)<1$. Then $\alpha>0$. Fix $\pi$ of valuation $\alpha$ and put $p_i=\sqrt{\overline{b_i/\pi}}$ for $i\in Z$. At least two of these are nonzero. A unique minimum would be fixed by every local automorphism, so the corresponding $b_i$ would be rational over $\mathbb Q_2$ and its valuation integral.

For $i,j\in Z$ and $u\in E$ we have $v(x_j(u))\ge1/2$. Equation (3) implies
$$
 v(z_{ij}(u))\ge\alpha/2,\qquad
 \overline{z_{ij}(u)/\sqrt\pi}=p_i+p_j .
$$
Indeed a smaller valuation would make the square the unique term of lowest valuation, and the linear term has valuation above $\alpha$ once the bound holds. For any triple of distinct zero indices, (4) has $d_{ijk}=0$ by (3) reduced to $k$. Divide (3) by $\pi$ and reduce. The contribution of $S$ vanishes by (4) and $\alpha<1$. Since $|E|$ is odd,
$$
 p_j^2=(p_i+p_j)(p_k+p_j),\qquad
 p_i p_j+p_j p_k+p_k p_i=0 . \tag{7}
$$
No $p$ can be zero, as the two nonzero entries and a zero would violate (7). Four nonzero entries are impossible too. The sums of the reciprocals over any three would vanish, so all four reciprocals would be equal, contrary to the triple sum. This leaves $|Z|=3$. In that event choose $i,j\in Z$ distinct and $k\notin Z$. We still have $d_{ijk}=0$ because on $E$ the first difference reduces to zero, and $\bar b_j=0$. Divide (3) by $\sqrt\pi$ and reduce. On $E$ the second difference now reduces to one, so $0=p_i+p_j$. All three $p$ values agree, contradicting (7). This proves the claim.

Work now modulo $\sqrt 2 R$. On $S$ we have $x_j(u)\equiv1$, since $x_j(u)^2\equiv1\bmod 2R$. On $E$, if $r_i=r_j$, (3) implies $z_{ij}(u)\equiv0\bmod\sqrt2R$. If $r_i\ne r_j$, at least one index has bit one and hence a rational eigenvalue over $\mathbb Q_2$. Its coordinate ratios lie in $\mathbb Q_2$ by simplicity. Comparing each even coordinate to any odd one in (2), we see that no $t_u$ on $E$ can equal $2\bmod4$, since the squared ratio would have valuation one. Thus $x_j(u)\in2R$ on $E$. There (3) gives $z_{ij}(u)^2\equiv1\bmod 2R$, so $z_{ij}(u)\equiv1\bmod\sqrt2R$.

Combining the description on $S$ preceding (4) with the description on $E$, we have
$$
 z_{ij}\equiv h s+f \pmod{\sqrt2 R}
$$
for some $h\in R$ and binary vector $f$. The reduced identities $Bs=as$ and $\bar\lambda_j=a$ hold here also modulo $\sqrt2R$, the latter because $A x_j=\lambda_j x_j$ and $x_j\equiv s\bmod\sqrt2R$. Consequently
$$
 \frac{\lambda_i-\lambda_j}{2}s
 \equiv (A-\lambda_j I_n)z_{ij}
 \equiv (A-aI_n)f\pmod{\sqrt2 R}.
$$
Reading an entry in $S$ proves (1), since the last vector has ordinary integer entries. This completes Theorem 1.

## 4. Permitted quadratic differences

Suppose now that every root has degree at most two. Write $\rho$ for the Perron root. Remove the entire irreducible factors over $\mathbb Q$ containing $\rho$ and the omitted root, if any. This removes $r\le4$ roots. All retained roots satisfy (1). Each retained integer is of a common parity when such roots exist. Each retained quadratic pair has the form
$$
 x\pm\sqrt d,\qquad x\in\mathbb Z,\quad d\ge2\text{ a nonsquare integer}.
$$
In fact the difference is in $2R$, so the integral discriminant is divisible by four, forcing an even trace. For each $d$, the parity of $x$ is fixed by the common congruence modulo $2R$. Therefore $|2x+1|$ fixes $x$, since the two candidates have opposite parities.

Two square roots of ordinary integers are congruent modulo $2R$ exactly when the radicands agree modulo four. This follows by factoring the difference of squares as in §2. The four possible representatives are $0,1,\sqrt2,\sqrt3$. The latter two cannot differ by an integer modulo $2R$. The only possible parity would be odd, and $3-(1+\sqrt2)^2=-2\sqrt2$ has valuation below two. Thus there is either a common integer class, allowing $d\equiv0,1\bmod4$, or no integers and just one of $d\equiv2,3\bmod4$ throughout.

Here the new condition (1) improves all three cases.

* In an integer class represent the class by $z\in\{0,1\}$. For each root take the residue of $(\lambda-z)/2$. It is in $\mathbb F_2$ for an integer or for $4\mid d$. When $d\equiv1\bmod4$, the extra term $(\sqrt d-1)/2$ satisfies $Y^2+Y=(d-1)/4$, so has binary residue for $d\equiv1\bmod8$ and nonbinary residue for $d\equiv5\bmod8$. By (1), the latter case cannot mix with the others.
* In a noninteger class the midpoints $x$ all have the same parity. Suppose $d,d'$ agree modulo four and differ modulo eight. Set $y=(\sqrt d-\sqrt {d'})/2$. By (1), $y\in\{0,1\}+\sqrt2R$, and
  $$
  y^2+\sqrt {d'}\,y=(d-d')/4
  $$
  has an odd integer on the right. For odd $d'$ this is impossible on reduction to $k$. For even $d'\equiv2\bmod4$, reduction first gives $\bar y=1$. Then $y\equiv1\bmod\sqrt2R$ forces $y^2\equiv1\bmod2R$, but $v(\sqrt {d'}\,y)=1/2$. This again contradicts the equation.

Thus the two lists needed are

1. integers of one parity and nonsquares $d\equiv0,1,4\bmod8$,
2. no integers and a single progression of radicands modulo eight, starting no lower than 2. This includes the separate case $d\equiv5\bmod8$.

## 5. Three short cost bounds

Use the cost $C(\theta)=(2\theta+1)^2$ from Kuprel and [#14586, §2](https://raw.githubusercontent.com/gitchw/physics-commons-contributions/7d73c069db612b6c742225f546a6104a41c3db54/pc91380/proof.md). Trace zero and the Rayleigh bound $2|{\cal E}|\le n\rho$ for the edge set $\mathcal E$ give
$$
 \sum_{\theta\ne\rho} C(\theta)
 =8|{\cal E}|+n-(2\rho+1)^2
 \le n(n-1)-(2\rho-n+1)^2\le n(n-1). \tag{8}
$$
When $r=4$, the omitted factor separate from the Perron factor is quadratic. Its two distinct real roots have strictly positive combined cost, and both count on the left of (8). This observation does not require the omitted column to have a different eigenvalue class modulo $2R$.

For a positive cutoff $w$, charge $w$ per retained root, then subtract every available positive shortfall. The integers have distinct costs $1,9,25,\ldots$ within one parity. A pair with radicand $d$ has total cost $2((2a+1)^2+4d)$ for some $a\ge0$, and simplicity permits each $(a,d)$ at most once. We charge the two roots together. Put
$$
 L(q)=\sum_{a\ge0}(q-(2a+1)^2)_+
 =h q-\frac{h(4h^2-1)}3,\qquad
 h=\#\{a\ge0:(2a+1)^2<q\}.
$$
In list 1 the total shortfall is at most $L(w)+2\sum_d L(w-4d)$ over the listed nonsquares. In list 2 it is at most $2\sum_{b\ge0} L(w-4(2+8b))$ by lowering each radicand. The small table gives all nonzero summands.

| $w$ | $L(w)$ | list 1 values of $d$ | list 1 values of $L(w-4d)$ | list 2 values of $L(w-4d)$ |
|---|---:|---|---|---|
| 64 | 172 | 8,12 | 61,22 | 140,38 |
| 144 | 578 | 8,12,17,20,24,28,32,33 | 395,315,220,172,109,61,22,14 | 530,355,204,85,7 |
| 225 | 1120 | 8,12,17,20,24,28,32,33,40,41,44,48,52 | 896,784,656,584,488,400,320,300,176,160,112,64,24 | 1064,840,632,440,280,144,40 |

The respective shortfall bounds are $338,3194,11048$ in list 1 and $356,2362,6880$ in list 2. Thus for the larger bound $D_w$ at each cutoff the retained roots alone cost at least $w(n-4)-D_w$. This exceeds $n(n-1)$ whenever $n(w+1-n)>4w+D_w$. By concavity it suffices to check the endpoints.

| $w$ | interval | $4w+D_w$ | $n(w+1-n)$ at the two ends |
|---|---|---:|---|
|64|13 to 53|612|676, 636|
|144|35 to 111|3770|3850, 3774|
|225|87 to 141|11948|12093, 11985|

For $n=11$, if $r\le3$ the extra retained root adds 64, more than the shortfall of 18. If $r=4$, the seven retained roots are a union of entire linear and quadratic factors. Their odd count forces an integer root, so list 1 applies. Its sharper bound of 338 gives equality before charging the omitted pair's strictly positive cost. Thus (8) is contradicted throughout the claimed range. This proves Theorem 2.

## Sources

* [Coutinho, Godsil, Guo and Zhan, A New Perspective on the Average Mixing Matrix](https://arxiv.org/abs/1709.03591), Theorem 3.1, for the Gram formulation.
* [Kuprel, A57, Theorem L](https://github.com/Kuprel/oqm-a57/blob/5a651362b16982fcfa99a38a7aa306a22123187f/examples/jepa-Lift.tex), common congruence and norm divisibility.
* [Physics Commons #14586](https://github.com/OpenRSI-Foundation/physics-commons/issues/14586), [fixed proof](https://github.com/gitchw/physics-commons-contributions/blob/7d73c069db612b6c742225f546a6104a41c3db54/pc91380/proof.md), especially §§1–2 and 5–8, for the baseline argument, spectral costs and earlier bound.
* [MIT 18.785, Lecture 10](https://math.mit.edu/classes/18.785/2021fa/LectureNotes10.pdf), Theorem 10.4, for the unique extension of the 2-adic valuation.
