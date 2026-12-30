# A product parity on three sites

This note addresses the three-site parity case of [the main proof](proof.md) for PC-91399. Use the unnormalized squared Pauli trace sums $A_j$ of a rank-five four-qubit orthogonal projector $P$, and

$$
 \Psi=A_1-\frac{11}{10}A_3-4A_4 .
$$

We prove $\Psi\le28.19$ when $P$ commutes with a product parity on three sites. The companion bound for the other three sizes is $17197/610>28.19$.

## 1. Reduction to two projections on four labels and a qubit

Align the symmetry with $Z_1Z_2Z_3$. The difference of the ranks in the parity sectors is odd and its square contributes to $A_3$. If this difference has modulus at least three, $A_1\le36$ gives $\Psi\le26.1$. The bound $A_1\le36$ follows by aligning the four local Bloch vectors and maximizing the convex squared norm over the trace-five diagonal hypersimplex. Its vertices are five distinct sign vectors. After orienting and ordering the four sums, their first one, two and three partial sums are at most $5,8,9$, and they are all odd. Thus either all are at most three or the first is five and the others bounded by $3,1,1$.

After a bit flip take the even and odd ranks to be three and two. Index the even strings by their four sign triples $e_i$ with product $+1$, and the odd strings by $-e_i$ in corresponding order. Write the sector projections as $X,Y$, with two-by-two blocks $X_{ij},Y_{ij}$ on the fourth qubit. Define

$$
\begin{aligned}
a_i&=\operatorname{Tr}X_{ii}, & p_i&=(\operatorname{Tr}X_{ii}\sigma)_\sigma, & p&=\sum_i p_i,\\
b_i&=\operatorname{Tr}Y_{ii}, & q_i&=(\operatorname{Tr}Y_{ii}\sigma)_\sigma, & q&=\sum_i q_i,
\end{aligned}
$$

where $\sigma$ runs through the three nonidentity Pauli matrices. Set $C=\sum a_i b_i$, $d=\sum p_i\cdot q_i$, and $z=|p+q|$. For a block $B$ write $s_1(B)=\sum_\sigma|\operatorname{Tr}B\sigma|^2$. Use

$$
 R=\sum_{L=X,Y}\sum_{i,j}s_1(L_{ij}),\quad
 V=\sum_{L=X,Y}\sum_{i\ne j}s_1(L_{ij}),\quad
 Q=\sum_{L=X,Y}\sum_{i\ne j}|\operatorname{Tr}L_{ij}|^2 .
$$

The corresponding parts of a sum for one sector will carry a subscript $X$ or $Y$. Parseval and idempotence give

$$
 R_X=6-\|\operatorname{Tr}_4 X\|_F^2,\quad
 R_Y=4-\|\operatorname{Tr}_4 Y\|_F^2,\quad
 \sum(a_i^2+b_i^2)=10-R-Q .
$$

Since the Gram matrix of the $e_i$ is $4I-\mathbf1\mathbf1^T$,

$$
 A_1=4\sum(a_i-b_i)^2-1+z^2 .
$$

The diagonal words on the first three qubits contribute $1+4\sum|p_i+q_i|^2-z^2$ to $A_3$ and $|p-q|^2$ to $A_4$. Indeed the three products of two signs have the same values on $e_i$ and $-e_i$. The remaining nonzero terms flip exactly two of the first three bits. For any fixed two bits and any nonidentity $\sigma$ on the fourth qubit, sum over $XX,XY,YX,YY$ on the flipped bits and $I,Z$ on the third. These eight words on three qubits are an orthogonal basis for the eight entries in that flip pattern, each of squared Frobenius norm eight. Their contribution to $A_3+A_4$ is eight times the squared trace sum for those entries against $\sigma$. Counting all flip patterns and $\sigma$ thus gives $8V$ from these words alone. Each is charged a coefficient of at least $11/10$ in the witness penalty. Dropping other penalties yields

$$
\Psi\le37.9+2.1z^2-4|p-q|^2-8.4R-4Q-4.4V-8C-8.8d . \tag{1}
$$

All decimals denote exact terminating rationals. We have $C+d\ge0$ from the positivity of each pair of diagonal blocks, and

$$
 d\ge z^2/8-(R-V)/2
$$

by Cauchy–Schwarz on $\sum(p_i+q_i)$. Use this bound first only on $-0.8d$ after discarding $-8(C+d)$, then on the entire $-8.8d$. We obtain two further upper bounds

$$
\begin{aligned}
 \Psi &\le37.9+2z^2-4|p-q|^2-8R-4Q-4.8V, \tag{2}\\
 \Psi &\le37.9+z^2-4|p-q|^2-4(R+Q)-8.8V-8C . \tag{3}
\end{aligned}
$$

## 2. Small fourth-qubit polarizations

For $L=X$ or $Y$ the partial trace $\operatorname{Tr}_4 L$ is the sum of two positive contractions, obtained by choosing the two qubit basis vectors along a unit axis. With polarization component $s$ on that axis, their traces are $(\operatorname{rank} L\pm s)/2$. The sum of the $k$ largest eigenvalues is at most the sum of the two minima of $k$ and those traces, by the variational principle. Consequently,

$$
 R_X\ge 3-\frac12(3-s)^2\quad(1\le s\le3),\qquad
 R_Y\ge 2s-\frac12s^2\quad(0\le s\le2).
$$

Indeed the respective majorizing lists for the partial traces are $(1+\alpha,1,1-\alpha,0)$ and $(1+\beta,1-\beta,0,0)$ with $\alpha=(3-s)/2$ and $\beta=(2-s)/2$, using the component for the corresponding sector.

We also have

$$
 R_X\ge \tfrac32-\tfrac12 |p|^2 . \tag{4}
$$

For $|p|\ge1$ this follows from $R_X\ge1$, since the partial trace is bounded by $2I$ with trace three. Otherwise diagonalize the partial trace on its four-dimensional label space. Let its eigenvalues in descending order be $2-h,1+h-k,\lambda_3,\lambda_4$, so $\lambda_3+\lambda_4=k$. A unit vector in the rank-three range orthogonal to the first two-dimensional fiber exists by dimension. Its squared mass in the last two fibers is at most $k$, the trace there. Thus the qubit block of the second fiber has largest eigenvalue at least $1-k$ and smallest at most $h$. Its Bloch length is at least $1-h-k$. The other fibers have combined length at most $h+k$, so $h+k\ge D=(1-|p|)/2$. If $h\ge D$, the list is majorized by $(2-D,1+D,0,0)$. Otherwise it is majorized by $(2-h,1+2h-D,D-h,0)$ since $k\ge D-h$. The squared norm of this last list is convex in $h$ and takes the same value at $0$ and $D$. Both bounds therefore give squared norm at most $5-2D+2D^2$, proving (4).

Choose the axis of $p+q$, arbitrary if zero, and let $s,t$ be the components of $p,q$ along it. They sum to $z$. If either component is negative, $p\cdot q\le0$ since the transverse parts are opposite. Then (2) gives $\Psi\le37.9-8R-2(|p|^2+|q|^2)\le27.9$ by (4) and $R_X\ge1$. If $0\le s\le1$ and $0\le t\le2$, put $w=|p|^2-s^2$. In (2), $|p-q|^2=(s-t)^2+4w$ absorbs the $4w$ loss in using (4). The bound becomes

$$
 \Psi\le25.9+2s^2+2t^2-16t+12st\le27.9
$$

by separate convexity and the four corners.

## 3. Four scalar variables

It remains to consider $1\le s\le3$, $0\le t\le2$. Put

$$
x=(3-s)/2,\quad y=(2-t)/2,\quad
u=\sum_i (a_i-1)_+,\quad v=\sum_i (b_i-1)_+ .
$$

Let $\bar a_i=\min(a_i,2-a_i)$ and $\bar b_i=\min(b_i,2-b_i)$. These bound $|p_i|,|q_i|$ since the diagonal blocks are positive contractions. Their sums are $3-2u,2-2v$, so $0\le u\le x\le1$ and $0\le v\le y\le1$.

The trace list $a$ is majorized by $(1+u,1,1-u,0)$ and $b$ by $(1+v,1-v,0,0)$ by the definition of the excess above one. Consequently

$$
 R\ge5-2x^2-2y^2,\qquad R+Q\ge5-2u^2-2v^2.
$$

Since $\sum |p_i|^2\le\sum\bar a_i^2=\sum a_i^2-4u\le3+2u^2-4u$, subtraction from the bound for $R_X$ gives $V_X\ge2(2u-u^2-x^2)_+$. The same argument in the other sector gives

$$
 V\ge2g,\qquad g=(2u-u^2-x^2)_++(2v-v^2-y^2)_+ .
$$

Moreover $\bar b_i\le1-v$ for every $i$, and any two $\bar a_i$ sum to at most $2-u$. Indeed if those two indices contain all entries above one, subtracting twice their excess gives the claim from the two-term majorization bound. Otherwise an omitted entry above one contributes at least $1-u$ to the sum $3-2u$. Thus

$$
 C\ge\sum_i\bar a_i\bar b_i\ge(1-u)(1-v)=C_0 ,
$$

since the smallest possible weighted sum places weight $1-v$ on each of the two smallest $\bar a_i$.

To bound $d$, let the nonnegative deficits be $\epsilon_i=\bar a_i-p_i^z$, $\eta_i=\bar b_i-q_i^z$, with superscript $z$ denoting the chosen axis. Their sums are $2(x-u),2(y-v)$. The transverse parts have length at most $\sqrt{2\bar a_i\epsilon_i}$ and $\sqrt{2\bar b_i\eta_i}$. Retaining the longitudinal product and applying Cauchy–Schwarz gives

$$
\begin{aligned}
 d &\ge C_0-\left(\sqrt{\sum_i\bar b_i\epsilon_i}+
                      \sqrt{\sum_i\bar a_i\eta_i}\right)^2\\
   &\ge C_0-2\left(\sqrt{(1-v)(x-u)}+\sqrt{y-v}\right)^2 .
\end{aligned}
$$

Use $z=5-2x-2y$ and $|p-q|^2\ge(1-2x+2y)^2$. Substituting the bounds in (2), (3), (1), respectively, and writing $j=u^2+v^2$, $k=u+v-uv$, gives $10\Psi\le\min(D,B,H)$ where

$$
\begin{aligned}
D={}&439-240x-560y+480xy+80j-96g,\\
B={}&309-40x-360y-120(x^2+y^2)+400xy+80(j+k)-176g,\\
H={}&276-260x-580y+12(x^2+y^2)+488xy+80j+168k-88g\\
   &+176\left(\sqrt{(1-v)(x-u)}+\sqrt{y-v}\right)^2 .
\end{aligned}
$$

## 4. Finite verification protocol

The verifier works on the entire closed region $0\le u\le x\le1$, $0\le v\le y\le1$. It starts with the unit four-cube. At each box it tightens the endpoints using the two order constraints, or drops an empty intersection. It tests the three upper bounds in succession. The bilinear part of $D$ is bounded by its four corner values. For $g$ it uses the lower endpoint of each increasing quadratic $2u-u^2$, $2v-v^2$, and upper endpoints of $x^2,y^2$. The quantities $j,k$ are coordinatewise nondecreasing. All remaining terms use the endpoint giving the largest contribution. For the square root cross term use a ceiling square root by integer Newton iteration. The initial power of two is above the root, the iteration cannot drop below its floor, and at the first nondecrease the floor has been reached. Thus all bounds are outward in integer units of $2^{-30}$ for $D,B,H$.

Accept a box if at least one upper bound multiplied by ten is at most $2819$. Otherwise split its longest edge by an integer midpoint in coordinates of mesh $2^{-15}$. A depth limit, an unresolved unit box or the cap on visited nodes cannot give a positive result. A complete verification must end with an empty stack, nonnegative minimum accepted margin and twice the total leaf count equal to the visited node count plus one. These terminal requirements distinguish a complete covering argument from a search for sample points.

The [verifier](verify.py) returned [PASS](out.json) on 32,119 nodes. The three bounds closed 149, 3,443 and 12,468 boxes respectively, with no discarded empty boxes and no remaining nodes. The leaf count 16,060 gives $2\cdot16060=32119+1$. The smallest certified margin in units of $1/(100\cdot 2^{30})$ was 65,536. Hence $\Psi\le28.19$ throughout the required region.
