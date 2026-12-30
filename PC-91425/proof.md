# Endpoint restrictions for invisible hull changes of rank four

## 1. Result and prior work

Use the hulls and all-speed Michell resistance of [Physics Commons PC-91425](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91425). Call a change $h$ invisible if it satisfies the polynomial, boundary and integral hypotheses of the problem and gives equal scalar resistances at all speeds. Its longitudinal space $U$ is the span of its coefficients as a polynomial in $y$, and its dimension is the separation rank. The **pivots** of $U$ are the orders of vanishing at $x=1$ of nonzero elements of $U$. There are exactly $\dim U$ pivots by elimination in the Taylor basis. Let $n_a$ be the smallest total derivative order of $h$ at $(1,a)$ with nonzero value, for $a=0,1$.

**Theorem.** Suppose $h$ is invisible of rank four and its four pivots have the same parity.

1. Necessarily $n_1=n_0+1$.
2. The pivots cannot all be odd.
3. If the pivots are all even, there is a real constant $C$ such that for every pivot $j$ and every $p\in U$ of order $j$,
   $$
              \frac{p^{(j+1)}(1)}{p^{(j)}(1)}
                             = C+\frac{3}{56}j .                \tag{1}
   $$
   The leading corner polynomials also obey the curvature relation in §3.

[Zhang and Cui, §§3–5](https://github.com/DelicateNorman/wigley-wave-twins/blob/31bc86e72b9dac8131354ee0677c97ce49fde086/proof.md) give a rank-nine example and rule out rank below four. [Titov, §4](https://github.com/DTitovAI/physics-commons-research/blob/1a9280c25082ebb7da3550f274e6caccec7d3044/pc-91425/proof.md) treats rank four with *mixed* parity, proving $n_1=n_0+1$ and pivots of the form $\{2u,2u+1,2v,2v+1\}$ with $1\le u<v$. Hence, including that result, the equality of total orders is necessary at every rank-four solution. Neither the paired nor the all-even case is resolved here. The minimum remains between four and nine.

## 2. The coefficient tests

We use the phase separation and endpoint tests in [Zhang and Cui, equations (4)–(8)](https://github.com/DelicateNorman/wigley-wave-twins/blob/31bc86e72b9dac8131354ee0677c97ce49fde086/proof.md), with the mixed-phase normalization of [Titov, equations (3)–(6)](https://github.com/DTitovAI/physics-commons-research/blob/1a9280c25082ebb7da3550f274e6caccec7d3044/pc-91425/proof.md). Here are the needed details.

Evenness makes the transforms real on the integration ray. Subtraction of the two squares leaves the cross term of $f_0=(1-x^2)(1-y^2)$ with $h$. Write $\rho=1/\nu$, $X=\lambda/i$, and define
$$
 P_a(X)=\sum_{j+b=n_a}(-1)^{a+b}4^{b+1}
                         \partial_x^j\partial_y^b h(1,a) X^j .
$$
Every exponent occurring is a pivot, since $\partial_y^b h(\cdot,a)$ has precisely that order. Write $P_a^+$ for the same sum one total order higher. For the positive longitudinal endpoint the terms of $F_h$ at depth endpoint $a$, with their exponential removed, begin with
$$
 \rho^{n_a+2}X^{-2n_a-3}
          [P_a(X)+\rho X^{-2}P_a^+(X)+O(\rho^2)] .
$$
This follows directly from integration by parts. The two longitudinal endpoints give conjugates on the real ray.

In the product, let $q=0,1,2$ be the sum of depth endpoints, and $l=0,\pm2$ the sum of longitudinal signs. The phase factor is
$\exp[-\nu(q\lambda^2/4-il\lambda)]$. The $l=2$ mixed phase ($q=1$), including $\lambda^4$ but excluding the square-root weight, is $\rho^{n+6}(W+K)$ where $n=\min(n_0,n_1-1)$ and
$$
\begin{aligned}
 W={}&64\rho^{n_0-n}X^{-2n_0-5}
 (1+\rho/X)(1-4\rho/X^2)
 [P_0+\rho X^{-2}P_0^++O(\rho^2)],\\
 K={}&-8\rho^{n_1-1-n}X^{-2n_1-3}
 (1+\rho/X)(1-32\rho^2/X^4)
 [P_1+\rho X^{-2}P_1^++O(\rho^2)] .
\end{aligned}                                                   \tag{2}
$$
Indeed the baseline longitudinal factor is $-2\rho^2 X^{-2}(1+\rho/X)$, and the two baseline depth factors are $4\rho X^{-2}(1-32\rho^2/X^4)$ and $-32\rho^2 X^{-4}(1-4\rho/X^2)$. Thus the two pure $l=2$ amplitudes after removal of powers $\rho^{n+5},\rho^{n+7}$ respectively are $W$ and $K$ multiplied by
$$
 -\frac{X^2}8\frac{1-32\rho^2/X^4}{1-4\rho/X^2},
 \qquad
 -\frac8{X^2}\frac{1-4\rho/X^2}{1-32\rho^2/X^4}.              \tag{3}
$$
Both multipliers have nonzero real leading values at $\lambda=1$. The $l=0$ amplitudes are twice the real parts after multiplying the corresponding $l=2$ amplitudes by $(1-\rho/X)/(1+\rho/X)$ to flip the baseline longitudinal sign.

The cited phase separation gives vanishing of each endpoint series of nonconstant phase, and of each integrated coefficient for $q=l=0$. For $l=2,q>0$ the first possible amplitude coefficient also vanishes at $X=4/q$. This last test comes from the highest pole after applying the rational differentiation identity of Zhang and Cui at the simple zero of the phase derivative. In particular $P_1(2)=0$, and the leading coefficient of $W+K$ vanishes at $X=4$. The two pure endpoint tests give $P_0(-i)=P_1(-i)=0$.

In fact both constant-in-$\rho$ coefficients in (2) have at least a double angular zero at $\lambda=1$, allowing identically zero coefficients. To see this first consider the pure keel group at its own first possible order. Write $a$ for the angular derivative of the first coefficient at one and $b$ for the next coefficient evaluated there. The $l=2$ and $l=0$ equations are $b+a/(2(1-2i))=0$ and $\Re(b+a/2)=0$. This uses $\Gamma(3/2)/\Gamma(1/2)=1/2$. As all exponents have a single parity, $a$ is real or purely imaginary. Thus $a=0$. In the normalization (2) the keel coefficient and its derivative at one vanish, and its next coefficient there vanishes too, including if delayed by one order. For $W$, comparing the pure waterline and mixed endpoint equations now gives $b+a/(2z_0)=b+a/(2z_1)=0$, where $z_q=q/2-2i$ and $a,b$ refer to $W$ in (2). The multiplier (3) cancels because the leading coefficient vanishes at one. Thus again $a=b=0$.

## 3. The next endpoint condition

Use subscripts $0,2$ for $W,K$, respectively. With $t=\lambda-1$ their terms of total degree two in $(t,\rho)$ are
$$
               A_i t^2 + b_i \rho t + c_i \rho^2,\qquad i=0,2.
$$
All lower terms vanished in §2. Consequently derivatives of the amplitude multipliers (3), the baseline sign ratio and the analytic part of $(\lambda^2-1)^{-1/2}$ do not enter at this order. The quadratic term of the phase also contributes only at a higher order. For phase derivative $z$, the endpoint equation after division by its nonzero common factor is
$$
             c+\frac b{2z}+\frac{3A}{4z^2}=0 .                  \tag{4}
$$
Indeed the relative gamma factors are $1/2$ and $3/4$. Use this for $i=0,2$ with $z=z_i$ and for their sum with $z=z_1$. For the keel and the mixed phase we also have the real parts of (4) with $z=1,1/2$ respectively, from $l=0$.

Put $\beta_i=b_i/(2z_i)$ and $D_i=3A_i/(4z_i^2)$. Eliminating $c_i=-\beta_i-D_i$ in the mixed equation gives
$$
 \beta_0-\beta_2=-\frac{z_0+z_1}{z_1}D_0+\frac{z_2+z_1}{z_1}D_2. \tag{5}
$$
The real equations after multiplying each by its real $z^2$ are
$$
\begin{aligned}
 0&=\Re[(z_2-1)\beta_2+(z_2^2-1)D_2],\\
 0&=\Re\sum_{i=0,2}[(z_i/2-1/4)\beta_i+(z_i^2-1/4)D_i].
\end{aligned}                                                   \tag{6}
$$
Subtract the first from the second and use (5). The coefficient of $\beta_2$ cancels. After removing $3/4$ we obtain
$$
 0=\Re\left[\frac{z_0-1/2}{z_1}A_0+\frac{z_0}{z_1z_2}A_2\right]
   =\frac1{85}\Re[(75-40i)A_0+(24+28i)A_2].
$$
The angular leading coefficients in (2) are real for odd pivots and imaginary for even pivots. Hence
$$
 A_0=rA_2,\qquad
 r=\begin{cases}-8/25 &\text{odd pivots},\\
                   7/10 &\text{even pivots}.\end{cases}           \tag{7}
$$

## 4. Sparse auxiliary polynomials and alignment

Write the four pivot exponents as $j,j+2a,j+2b,j+2c$ with $0<a<b<c$, and set $d=c-b$. Factor out $X^j$ and use the variable $s=-X^2=\lambda^2$. The reduced polynomials have support in $\{0,a,b,c\}$. Two useful normalized polynomials are
$$
\begin{aligned}
 B(s)&=s^b-\frac ba s^a+\frac{b-a}{a},\\
 D(s)&=s^c-\alpha s^b+\beta s^a-\gamma,\\
 \alpha&=\frac{c(c-a)}{b(b-a)},\qquad
 \beta=\frac{c(c-b)}{a(b-a)},\qquad
 \gamma=\frac{(c-a)(c-b)}{ab}.
\end{aligned}
$$
They have a double and a triple root at one respectively, by direct substitution. The double-root subspace has basis $B,D$, and the triple-root subspace is the line spanned by $D$ by the Vandermonde determinant.

We record simple dominance bounds. For $x\ge4$,
$$
 \left|\frac{D(-x)}{(-x)^c}-1\right|
 \le x^{-d}\left(\frac{(d+1)(d+2)}2+
              \frac{d(d+2)}x+\frac{d(d+1)}{2x^2}\right).         \tag{8}
$$
Indeed these bound $\alpha,\beta,\gamma$ term by term, using $a,b-a\ge1$. For fixed $x\ge4$ the right side decreases with integer $d\ge1$, since each numerator grows by a factor less than four at a step. At $x=4$ it is at most $61/64$ for $d\ge1$ and $131/256$ for $d\ge2$. At $x=16$ it is less than $1/5$. Similarly
$$
 25/32\le B(-4)/(-4)^b\le25/16,\qquad
 0<B(-16)/(-16)^b\le(17/16)^2 .
$$
For the latter estimates put $g=b-a$. The two smaller terms divided by the leading monomial have moduli at most $(g+1)x^{-g}$ and $g x^{-g-1}$. For the lower bound at four, when $g$ is odd the second-highest term adds to the leading one. When $g$ is even use $g\ge2$ in both errors.

In particular the polynomial $D$ has no root at $-4$ or $-16$. The active leading term of $K$, when present, cannot have a triple root at one, since $P_1(2)=0$. If only $W$ is active at the first order, the mixed critical condition $P_0(4)=0$ rules out a triple root there too. If only one term is active, (7) would make its quadratic coefficient zero, a contradiction. This proves $n_1=n_0+1$ and shows that both $A_i$ are nonzero.

## 5. The constant phase excludes all odd pivots

After alignment, removing the common factor $X^{j-2n_0-5}$ from the leading terms of $W,K$ gives polynomials $w(s),k(s)$, respectively, with the constants $64,-8$ retained. Both have double roots at one. The angular quadratic ratio (7) is also the ratio of the second derivatives in $s$, since both leading zeros are double. The critical conditions are
$$
                         k(-4)=0,\qquad w(-16)+k(-16)=0 .
$$
By §4, $B(-4)\ne0$, so $k$ has nonzero top coefficient. Divide both polynomials by that coefficient. It follows that
$$
 k=D+\xi B,\qquad
 w=r\xi B+[r-(1+r)Z]D,\qquad
 \xi=-\frac{D(-4)}{B(-4)},\qquad Z=\frac{k(-16)}{D(-16)} .       \tag{9}
$$
The sign of $\xi$ is $(-1)^{d+1}$ and $0<Z<1$. Indeed the number subtracted from one to form $Z$ is positive and by (8) bounded above by
$$
 4^{-d}\frac{(1+61/64)(17/16)^2}{(25/32)(4/5)}<1 .
$$
For $d\ge2$ we also have
$$
                  |\xi|\ge4^d\frac{125/256}{25/16}
                             =5\cdot4^{d-2}.                    \tag{10}
$$

Suppose now the pivots are odd. The first coefficient of the pure waterline amplitude is real on the ray. Its nonoscillating group $q=l=0$ therefore gives the condition
$$
 \mathcal I(w)=0,\qquad
 \mathcal I(p)=\int_1^\infty
       \frac{\lambda^{-2P}p(\lambda^2)}{\sqrt{\lambda^2-1}}\,d\lambda,
 \qquad 2P=2n_0+3-j .                                          \tag{11}
$$
The power is from the factor $X^2$ in (3). Since $P_1$ has its top exponent $j+2c$, $n_1\ge j+2c+1$ from keel vanishing, hence initially $n_0\ge j+2c$. To use the stronger waterline vanishing, observe that the top coefficient of $w$ in (9) is $r-(1+r)Z<0$ for $r=-8/25$. Therefore $P_0$ also has its top exponent and $n_0\ge j+2c+2$. This gives $P\ge2c+4$.

We need the following bounds on the two positive integrals:
$$
             0<\frac{\mathcal I(D)}{\mathcal I(B)}
                \le\frac{\alpha d}{P-c}
                \le \frac{(d+1)(d+2)d}{2(d+6)} .                \tag{12}
$$
Substitution $t=\lambda^{-2}$ gives
$$
    \mathcal I(s^h)=\frac12\int_0^1 t^{P-h-1}(1-t)^{-1/2}\,dt
        =\frac12\sum_{m\ge0}\frac{\binom{2m}m 4^{-m}}{P+m-h}.
$$
All four monomial series converge. At $v=P+m$ the combination of the fractions $1/(v-h)$ for $B$ is
$$
 \frac{b(b-a)}{v(v-a)(v-b)},
$$
and that for $D$ is
$$
 \frac{c(c-a)(c-b)}{v(v-a)(v-b)(v-c)} .
$$
Both are positive. Their ratio is $\alpha d/(v-c)$, proving the first inequality. The final one uses $c=b+d\ge d+2$.

If $d$ is odd both coefficients of $B,D$ in $w$ are negative. If $d$ is even, the coefficient of $B$ is positive with magnitude at least $(8/5)4^{d-2}$ by (10). The magnitude of the negative coefficient of $D$ is less than one by $0<Z<1$. The right side of (12) equals $3/2$ at $d=2$ and grows by a factor less than four at each integer step. Consequently $\mathcal I(w)$ is strictly negative in the odd case and strictly positive in the even case. Either contradicts (11).

## 6. A slope constraint for the remaining single-parity case

Suppose the pivots are even. For each pivot $j'$ write $\gamma_{j'}$ for the ratio in (1). It is independent of the chosen element of order $j'$ since subtraction after matching the first derivative of that order leaves an element of order at least $j'+2$ or zero. If $p_{a,j'}$ is the coefficient of $X^{j'}$ in $P_a$, the odd part of $P_a^+$ is
$$
                 X\sum_{j'} \gamma_{j'}p_{a,j'}X^{j'} .
$$
Indeed at the corresponding depth derivative all lower horizontal orders vanish. If the leading coefficient is zero there cannot be a first nonzero derivative at the odd order $j'+1$. An odd order not following any pivot is absent for the same reason.

The next coefficients of both $W,K$ vanish at $\lambda=1$, as shown in §2. Hence the odd parts just displayed vanish at $X=-i$ separately, since all coefficients are real. The two vectors $(p_{a,j'}(-i)^{j'})_{j'}$ therefore annihilate $(\gamma_{j'})$. They span the two-dimensional space annihilating $(1)_{j'}$ and $(j')_{j'}$, by the double-root conditions and independence of the leading polynomials. For independence, (9) applies also here and $Z>0$, $1+r\ne0$. Consequently $\gamma_{j'}=C+\sigma j'$ for constants $C,\sigma$.

Put $A_2=iL$, so $A_0=7iL/10$ by (7) with real $L\ne0$. Equations (5) and (6) imply
$$
 \Im\beta_2=-3L/50,\qquad
 \Im\beta_0=-3L/160,\qquad
 \Re b_0=-3L/40 .
$$
For instance $D_0=-21iL/160$, $D_2=(-12-9i)L/100$. Use the first real equation in (6), then (5) and $b_0=2z_0\beta_0$.

On the other hand, in the first correction of $W$ the term contributing to $\Re b_0$ can only come from the odd part of $P_0^+$. The baseline correction multiplies a double zero and the even part is imaginary after multiplication by the common odd Laurent power. The odd part is $X(C+\sigma X\partial_X)P_0$. Thus its contribution after (2) is, up to terms with a double zero at one, $\sigma X^{-1}\lambda\partial_\lambda$ applied to the leading term of $W$. Since $X^{-1}=i$ at $\lambda=1$, this gives
$$
                    \Re b_0=2i\sigma A_0=-7\sigma L/5 .
$$
Equating yields $\sigma=3/56$, proving (1).
