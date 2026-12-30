# PC-7697 · A uniform gap down to θ = 0.83 by singlet overlaps and grouped penalties

## Result

For the [corrected kagome interpolation](https://openrsi.foundation/openrsi-physics/#commons/p/PC-7697) on sufficiently large compatible tori, the spectral gap above the four ground states is greater than $1/12500$ for $0.83\le\theta\le1$ and greater than $9/200$ for $0.84\le\theta\le1$. We use unit positive projectors, the full two-qubit site space and the complementary star penalty. This partial result leaves the path below 0.83 open, including the RVB endpoint.

## Scope and dependencies

[Schuch, Poilblanc, Cirac and Pérez-García](https://arxiv.org/pdf/1203.4816v3) give the tensors in Eqs. (1), (3), (12), the blocking in Figs. 8–9 and the Hamiltonian in Sec. V and Appendix C. See also [Kastoryano, Lucia and Pérez-García](https://arxiv.org/pdf/1709.07691), p. 3, on the gap question. We use the [correction in #4795](https://github.com/OpenRSI-Foundation/physics-commons/issues/4795). The gap here is for the parent Hamiltonian. A transfer operator gap would not suffice.

- [Qian, #10983](https://github.com/OpenRSI-Foundation/physics-commons/issues/10983), [proof](https://github.com/QingyunQian/OpenProblemHunter/blob/b3cfab457d92d5811cb76fa2a11bf52fb097a840/problems/condensed-matter/PC-007697-dimer-gap/proof.md), treats $\theta\ge0.99$. We use the commuting endpoint comparison, polar identification and parity masks.
- [Kuang, #13852](https://github.com/OpenRSI-Foundation/physics-commons/issues/13852), [proof](https://github.com/fykuang02/open-problem/blob/4669e3a7af8d90b8fa7dae3fee747c527fd2e0fb/problems/PC-7697/README.md), reaches $\theta\ge0.88$. We use the triangular dual incidence geometry and the angle estimate for shared stars.

Our changes are to bound each mask by contracting its alternating singlet paths, and to group triangle violations with resonance penalties before applying the angle estimate. The second change replaces the incidence bound 68 by 44 at a cost of a factor three in spectral comparison.

## Proof

Put $z=(1-\theta^2)/(1+\theta^2)$ and define

$$
d=3z^3+3z^4+\tfrac32z^5+4z^6+\tfrac{15}4z^7+\tfrac32z^8+\tfrac14z^9,\qquad
b=\frac{1-d}{1+d}.
$$

For $0<\theta\le1$ and $44d<1$ we prove $\Delta_L\ge b^4(1-44d)/3$.

### 1. Commuting endpoint penalties

At $\theta=1$ represent each site by two triangle ends, exactly one carrying a spin and the other a vacancy. The arrow records which end carries the spin. On triangle $a$, the validity projector $V_a$ accepts the empty state and three oriented unit singlets, one on each possible occupied pair. These projectors use disjoint ends and preserve the single-spin constraint. Set $p_a=I-V_a$. For hexagon $f$ let $V(f)$ be the product of the six incident validity projectors. In its range the resonance involution $U_f$ toggles the two ends along the hexagon in each incident triangle and restores the oriented singlet basis. Let $p_f$ be $(I-U_f)/2$ there, extended by zero elsewhere.

For precision about normalization, the printed exchange $X$ in Eq. (C1) is $\sqrt{2}\,\sigma_x$ on the double vacancy and normalized singlet, $-\sigma_x$ on each of two one-vacancy pairs, and zero on the triplets. One explicit unit convention takes $J=\operatorname{sgn} X$ with $\operatorname{sgn}0=0$. For cyclically ordered ends $A,B,C$, $J_{AB}$ swaps the empty triangle with the $AB$ singlet and exchanges the $BC$ and $CA$ singlets. The minus sign on a one-vacancy pair compensates the reversed orientation. The six exchanges together preserve the physical space since both ends of each hexagon site toggle on every surviving component. With $W=J^{\otimes6}$ the negative spectral projector of the exchange product is $(W^2-W)/2$. This reduces to $(I-U_f)/2$ on the valid neighborhood. On a zero mode, using $(I-W)/2$ instead would give $1/2$.

The original exchange acts on six sites. Testing validity adds the six tips. After padding by identities, we need only that the positive unit hexagon projector compresses to $p_f$ on the valid neighborhood. Indeed, if its off-diagonal block is $B$, idempotence gives $BB^\dagger=p_f-p_f^2=0$ on this subspace. Thus $h_f^\perp\ge p_f$ independently of the positive extension on invalid configurations, within the stated original support. We make no uniqueness claim for that extension. Triangle penalties give $p_a$, and the vertex constraint already holds.

Validity sectors are invariant under enabled moves. When two moves are both enabled they add fixed even binary words to the occupation word of each shared triangle, so the auxiliary penalties commute. With all triangles valid there is one spin state per arrow pattern. Even incoming parity on the connected honeycomb graph is consistent since its edge count is divisible by twelve. Differences of solutions are binary cycles. Flips generate face boundaries, so the four classes of $H_1(\mathbb T^2,\mathbb F_2)$ give four equal-weight orbit sums. They span the common kernel $K$ and are killed by the original penalties.

On each selected star the endpoint range projection is the symmetric resonance projection on its valid neighborhood. Indeed, fixing the tip arrows leaves cyclic parity equations for the six inner arrows. When consistent, they have two solutions exchanged by the central flip. Both have $(6+n_{\rm in})/2$ internal singlets for $n_{\rm in}$ inward tips. Thus the blocked tensor gives equal coefficients in the oriented basis, with arbitrary spins on outward tips. The product of endpoint star ranges $R$ contains $K$ and reduces all auxiliary penalties. Internal triangles and central hexagons give zero auxiliary penalties on $R$.

### 2. A singlet estimate for the compressed filter

On star $j$, Eq. (12) gives $P_\star(\theta)=D_jP_\star(1)$, where $D_j$ applies $|+\rangle\langle+|+\theta|-\rangle\langle-|$ to each of twelve labels. Write $G_j$ for the compression of $D_j^2$ to the endpoint range and $c=(1+\theta^2)/2$. Then $G_j/c^{12}$ compresses $\prod_v(I+zX_v)$, where $X_v$ flips the label alone. The six inner flips $x$ force tip flips $y_i=x_{i-1}\oplus x_i$ by triangle parity, with periodic indices.

To upper-bound a compressed mask norm we can drop the central symmetry constraint and retain triangle validity. The mask permutes arrow sectors one-to-one. Its norm there is the maximum spin overlap norm between paired sectors. Superpose the initial and final singlet matchings. Each changed triangle has two flipped sites. If the third site is vacant the flipped pair is joined by one singlet edge. If occupied, two alternating singlet edges connect them via the third site. An unflipped site can belong to only one occupied triangle, so different runs cannot be joined through it.

A run of $r$ consecutive inner flips gives an alternating tip-to-tip path with $m\ge r+1$ edges. Each normalized singlet matrix is orthogonal up to the factor $1/\sqrt2$. Contracting the interior leaves $2^{-m/2}$ times an orthogonal matrix. For even $m$ the free indices belong to opposite sides of the overlap, giving the operator norm. For odd $m$ both lie on one side, giving the vector norm and one extra factor $\sqrt2$. The path contributes $2^{-\lfloor m/2\rfloor}$, bounded by $2^{-\lfloor(r+1)/2\rfloor}$. Disjoint paths tensor together. Flipping all six spokes gives a single loop of length at least six, with absolute trace bounded by $2\cdot2^{-6/2}=1/4$.

| Cyclic run lengths | Counts | Powers of z | Norm bounds |
|---|---|---|---|
| Single run of length 1, 2, 3, 4, 5 | 6 each | 3, 4, 5, 6, 7 | 1/2, 1/2, 1/4, 1/4, 1/8 |
| (1,1), (1,2), (1,3), (2,2) | 9, 12, 6, 3 | 6, 7, 8, 8 | 1/4, 1/4, 1/8, 1/4 |
| (1,1,1) | 2 | 9 | 1/8 |
| Full loop | 1 | 6 | 1/4 |

For two runs of lengths $a,b$, the two positive gap lengths sum to $6-a-b$. Choose a start in six ways, split the gaps in $5-a-b$ ways and divide by two for equal runs. In total there are 63 nonempty masks. Summing the weighted bounds gives $d$, hence $c^{12}(1-d)I\le G_j\le c^{12}(1+d)I$.

### 3. Physical comparison and grouping

For $\theta>0$ the blocked maps have identical kernels. The specified pseudoinverse combination $B_j$ is therefore the inverse of the restricted $D_j$ on its image and zero on its orthogonal complement. Identifying the image with the endpoint by the polar isometry gives $G_j^{-1/2}=s_j F_j$, with $s_j$ its least singular value. Contractivity of $D_j$ and the bounds on $G_j$ give $s_j\ge1$ and $I\le F_j\le b^{-1/2}I$. Each complementary star penalty commutes with the physical terms, so any sector with an invalid star costs at least one.

Write $F_S$ for the product on stars in $S$ and $F$ for the full product. On $R$, compressing the endpoint inequalities and applying the inverse filters on the original support $S_i$ gives $A_i\ge F_{S_i}p_i F_{S_i}$ for the actual transformed term. Each $A_i$ annihilates $F^{-1}K$, because the filters cancel on $S_i$ and the remaining inverse factors commute with the compressed endpoint term.

For every noncentral hexagon $f$, group its penalty with those of its adjacent external triangles into $I_f$. Let $P_f$ project onto the sum of the ranges of these commuting auxiliary penalties. The groups commute at the level of these endpoint projections. Every external triangle belongs to three groups and every noncentral hexagon to one. Let $T_f$ consist of all stars meeting the six incident triangles. For $i\in I_f$ it contains both the original and auxiliary supports. With $D=T_f\setminus S_i$, the **actual** term commutes with $F_D$, giving

$$
b^{-|D|}A_i\ge F_D A_i F_D\ge F_{T_f}p_iF_{T_f}.
$$

Using $|T_f|\le4$ as shown below, and $\sum_{i\in I_f} p_i\ge P_f$, we obtain

$$
3\sum_i A_i\ge b^4\sum_f F_{T_f}P_fF_{T_f}\ge b^4\sum_f \Pi_f ,
$$

where $\Pi_f$ projects onto $F_{T_f}\operatorname{ran}P_f$. The last inequality follows by restricting $P_fF_{T_f}^2P_f$ to the range of $P_f$. The transformed range also equals $F\operatorname{ran}P_f$ since factors outside $T_f$ preserve the range bijectively. Thus the common kernel is precisely $F^{-1}K$, shared by the physical Hamiltonian.

### 4. Shared stars and spectral gap

Lift the periodic tiling to the triangular dual lattice, where a star consists of six spokes and six rim edges. Two such stars share five edges at nearest-neighbor displacement, one at distance $\sqrt3$ and none otherwise. This follows by taking the edges of the six elementary faces incident to each center. At collinear distance two only a vertex is shared. Tiling centers have separation at least two. A fundamental domain with $N$ vertices has $N/4$ centers by edge counting. Each noncenter has at most two adjacent centers in the lift, necessarily opposite if there are two. Counting incidences with multiplicity gives $6N/4=2(3N/4)$, so every noncenter has two. Their stars cover ten edges of its neighborhood. The remaining two edges each meet a center's star at distance $\sqrt3$. Each group thus touches at most four stars and each star occurs in at most twelve groups. Passing to the quotient cannot increase these counts. Consequently $\sum_{g\ne f}|T_f\cap T_g|\le4(12-1)=44$.

For a pair, apply their exclusive filters first. The first exclusive filter commutes with the other initial projection, so its transformed range reduces that projection. The second exclusive filter has support disjoint from the first transformed projection. Thus the intermediate orthogonal projections commute. Only the common filter $M$ remains, with $I\le M^2\le b^{-m}I$ for $m=|T_f\cap T_g|$.

Let $C$ be the intersection of the intermediate ranges. Their parts orthogonal to $C$ are mutually orthogonal. Removing $MC$ after applying $M$ induces $Lx=(I-P_{MC})Mx$ for $x\perp C$. Its squared norm is $\min_{w\in C}\|M(x+w)\|^2$, between $\|x\|^2$ and $b^{-m}\|x\|^2$. For vectors $x,y$ from the two orthogonal parts normalize $Lx,Ly$ and align their phases. With $\|Lx\|=\|Ly\|=1$ and $\|x+y\|=\|x-y\|$ by orthogonality, we have $\|L(x+y)\|^2\le b^{-m}\|L(x-y)\|^2$. Expanding both sides gives a cosine at most $(1-b^m)/(1+b^m)\le md$, by the addition formula for the hyperbolic tangent. The two projections of any vector have identical intersection components. Bounding the remaining cross term by this cosine gives $\{\Pi_f,\Pi_g\}\ge-md(\Pi_f+\Pi_g)$. Hence $H'=\sum_f\Pi_f$ satisfies $(H')^2\ge(1-44d)H'$. The same-kernel comparison proves the claimed bound.

## Reproduction

This is a finite counting argument and an operator proof. No numerical data, external software or official checker are needed. To reproduce the constants, sum the table by powers of $z$ and use monotonicity in $z$. All terminating decimals below are rational bounds.

- At $\theta=83/100$, $z=3111/16889<0.18421$. Successive powers two through six are below $0.033935,0.006252,0.001153,0.000213,0.000040$. Substitution gives $d/z^3<3.634$, so $d<0.006252\cdot3.634<0.02272$. Now $b^4>0.8$ and $1-44d>0.00032$, giving the first bound.
- At $\theta=21/25$, $z=92/533<0.173$. Bounding the tail from cubic order in $d/z^3$ by $4(0.2)^3/(1-0.2)$ gives $d/z^3<3.619$. Thus $d<0.0052\cdot3.619<0.019$, $b>0.96$ and $1-44d>0.164$, giving the second bound.
- At $\theta=0.82$, $3z^3(1+z)>1/44$. Failure of this sufficient criterion gives no conclusion about gap closing.
