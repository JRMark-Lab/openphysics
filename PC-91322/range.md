# The sharp long-range attraction threshold

This supplement sharpens §8 of the [main proof](proof.md). Keep a fixed integer $R_b\ge R_0$, fix any $\tau>\lambda_*(R_b)$ and write $F=H+\tau W_{R_b}$. For integer $R\ge R_b$ set
$$
 \kappa_\tau(R)=\inf_{\langle W_R\rangle>0}
                 \frac{\langle F\rangle}{\langle W_R\rangle},
$$
where the infimum includes all finite boxes, all particle numbers and all unit vectors in those sectors. This is the largest attraction strength for which $F-\kappa_\tau(R)W_R$ stays nonnegative.

**Theorem.** For every such fixed background,
$$
             \lim_{R\to\infty}R^2\kappa_\tau(R)=\frac{\pi^2}{6}.
             \tag{R1}
$$
For instance $\tau>2$ is always allowed. In regime 3 of §8 we can take $\tau=0$ and obtain the exact limit of $R^2(-\lambda_*(R))$.

## 1. A single pair close to a neighbor

Freeze the outside spins of a labeled pair, and let $l,u$ be the closest outside spins on the left and right. Either may be absent. In the coordinates of §2 take a pair amplitude $f(a,d)$ extended by zero unless $l<a<a+d<u$, omitting missing constraints. Put $b=\langle f,B f\rangle$ and $g(a)=(-1)^a f(a,1)$. Uniformly in the exterior positions we claim
$$
 \sum_{\substack{l<a<u-1\\ \min(a-l,u-1-a)\le R}} |g(a)|^2
    \le (6/\pi^2+o(1))R^2 b .
 \tag{R2}
$$
Missing distances are infinite. If both neighbors are absent the sum is zero.

Write $B(q)$ for the anchor fiber at $\pi+q$, and $e_1$ for separation one. For $q\ne0$ the Cauchy inequality in the fiber form gives the lower bound on $b$
$$
 b\ge\int_{-\pi}^{\pi}\beta(q)|\widehat g(q)|^2\frac{dq}{2\pi},
 \qquad \beta(q)=\langle e_1,B(q)^{-1}e_1\rangle^{-1}.
$$
The soft eigenvalue is $q^2/2+o(q^2)$ and the limiting mass of $e_1$ on its eigenspace is $3/4$. The complementary inverse stays bounded, so $\beta(q)=(2/3+o(1))q^2$. Away from zero it has a positive lower bound.

For fixed $\epsilon>0$ choose a sufficiently large fixed integer $m$ and set $g_m(a)=m^{-1}\sum_{h=0}^{m-1}g(a+h)$. For $\nabla v(a)=v(a+1)-v(a)$ we have
$$
 \|\nabla g_m\|^2\le(3/2+\epsilon)b,\qquad
 \|g_m-g\|\le C_m\sqrt b .
$$
Indeed the first multiplier squared is $|e^{imq}-1|^2/m^2\le\min(q^2,4/m^2)$, which suffices first near zero and then on the complement. The second bound follows by telescoping and (5).

The smoothed function vanishes at $l-m$ and $u-1$ whenever those endpoints exist. Cover the indicated sites in (R2) by intervals of at most $R+m$ lattice steps measured inwards from the respective zero endpoints. If they overlap, split at the middle, giving disjoint sets of sites. The differences from the zero endpoints through the corresponding last sites are then disjoint as well. With one zero endpoint the elementary inequality on $n$ sites is
$$
 \sum_{j=1}^n|v_j|^2\le
       \frac{1}{4\sin^2(\pi/(4n+2))}
       \sum_{j=1}^n |v_j-v_{j-1}|^2,\qquad v_0=0 .
$$
Its best eigenvector has entries $\sin(\pi j/(2n+1))$, by the difference equation with $v_{n+1}=v_n$ and the strictly positive first mode. Apply this to $g_m$ from the applicable ends. The square root of the left side of (R2) is at most
$$
 \left(\frac{\sqrt{3/2+\epsilon}}{2\sin(\pi/(4(R+m)+2))}+C_m\right)\sqrt b .
$$
Taking $R\to\infty$ before $\epsilon\to0$ proves the uniform estimate.

## 2. Many-body lower bound

By (12), $Q_0\le C_\tau F$ in form order. Use the second matching in §4 with $A>R_b+2$ and $T$ so large that the error (10) is at most $\epsilon\langle F\rangle$. These parameters are independent of the growing range $R$. Since the residual Hamiltonian is $F$ on the remaining spins and is nonnegative, the sum of all selected pair energies in all components is at most $(1+\epsilon)\langle F\rangle$.

Any adjacent bond involving a selected spin must be the selected pair itself. Its contribution to $W_R$ is bounded by (R2) after freezing all other particles, with no treatment of $W_R$ as additive across the groups. The number of other adjacent bonds is at most the number of unselected spins. By (13) this costs at most $C_{A,T,\tau}\langle F\rangle$ after summation over the components. As the squared weights sum to one,
$$
 \langle W_R\rangle\le
 \left[(6/\pi^2+o(1)) R^2(1+\epsilon)+C_{A,T,\tau}\right]\langle F\rangle .
$$
First let $R$ increase and then let $\epsilon$ decrease. This proves the lower bound in (R1).

## 3. Two pairs suffice for the upper bound

Use (16) with $p=2$ at scale $R$ on a box of length $MR$ with $M$ a fixed large integer. Equivalently rescale a fixed smooth function on $0<x_1<x_2<M$ to the unit simplex of §5. In the coordinates
$$
       z=(x_1+x_2)/2,\qquad t=x_2-x_1
$$
take the function $h(z)v(t)$, with both factors smooth of compact support and $v$ supported strictly inside $(0,\infty)$. Choose $M$ and the translated support of $h$ to keep the product away from all boundaries. The Jacobian is one. Expectations below use the unnormalized trial from the Riemann sampling at scale $R$. By (17),
$$
 R^2\langle F\rangle\longrightarrow
   \tfrac14\|h'\|^2\|v\|^2+\|h\|^2\|v'\|^2 .
$$
Indeed $W_{R_b}$ vanishes for large $R$. On the other hand
$$
 \langle W_R\rangle\longrightarrow
       \tfrac32\|h\|^2\int_0^1|v(t)|^2\,dt .
$$
Each pair has limiting adjacency weight $3/4$. For bounded internal separations the scaled gap between pairs tends to $t$, and the line $t=1$ has measure zero. One may first keep finitely many separations, then use the exponential tails and the norm-small correction in (16), since $W_R$ is bounded by three in this sector.

Taking a broad $h$ makes $\|h'\|^2/\|h\|^2$ arbitrarily small. On the relative half-line take $\sin(\pi t/2)$ up to $t=1$, followed by a linear decline from one to zero over length $B$. This function has trace zero at $t=0$ and can be approximated in $H^1$ by the allowed smooth functions. The ratio of its squared derivative norm to the mass on $[0,1]$ tends to $\pi^2/4$ as $B\to\infty$. These test shapes can all be fixed before taking the large-$R$ limit, enlarging $M$ as needed for each choice. This yields the upper bound $(2/3)(\pi^2/4)=\pi^2/6$.
