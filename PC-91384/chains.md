# Arbitrary battery size at entanglement depth three

## 1. Result

Use the exact complete charging assumptions of [PC-91384](https://openrsi.foundation/openrsi-physics/commons/p/PC-091384/), including a pure state, a bounded piecewise continuous Hamiltonian, no ancillas, and $\hbar=1$. Put $\alpha=\pi/2$ and $L=\int_0^T\Delta_\psi H\,dt$.

**Theorem.** If at every time the state is a product over some partition into blocks of at most three sites, then for every $N$,

$$
 L\ \ge\ \alpha\sqrt{\lceil N/3\rceil}.
$$

There is no bound on the number of partition changes. More generally, the proof gives $L\ge\alpha\sqrt{\lceil N/k\rceil}$ for size limit $k$ whenever at each junction in arbitrarily fine finite reductions below every block has at most one nonsingleton intersection with the next partition and at most one with the preceding partition. The condition holds automatically if $k\le3$. Section 6 allows branching as long as the underlying graph is a forest.

The argument uses the finite reduction and random covering principle from [the accepted partial solution #14625](https://github.com/gitchw/physics-commons-contributions/blob/d5d5d6f9f1214d0278c29fa7695001c445e71b30/pc91384/proof.md). The new point is to retain an entangled pair across a change of its surrounding group. We follow all such transfers, vary endpoint angles through a deformation of amplitudes, and finally cover intervals on each chain.

## 2. Finite arrays of block motions

We recall the reduction for completeness. The horizontal speed of the ray of the Schrödinger solution is $\Delta_\psi H$, by projecting its derivative off the complex span of the state. Use the projective distance $d(u,v)=\arccos|\langle u,v\rangle|$ between unit representatives. This is spherical distance minimized over a phase. In normalized arclength time $[0,1]$ the ray is $L$-Lipschitz. Indeed distances are bounded by the integrated speed, so zero-length portions can be collapsed.

The inverse images of the finitely many admissible product sets form a closed cover of $[0,1]$, by compactness of the product sets. Subdivide a mesh of maximum spacing $h$, where $Lh<\alpha$, into finitely many steps whose two ends lie in a common member of the cover. To do this within one mesh interval, from the current left endpoint take a set containing points arbitrarily close on its right. Finiteness and closedness guarantee such a set containing that endpoint. Advance to its last point in the mesh interval. This set cannot be used for another advance in this interval, so the procedure terminates.

For a step of duration $\Delta$, choose the common partition at its endpoints. Write $d_B$ for the endpoint distance of block $B$ and $d$ for the full distance. Since $\cos d=\prod_B\cos d_B$ and $d\le L\Delta$,

$$
 \sum_B d_B^2\le -2\log\cos d
 \le L^2\Delta^2\sec^2(Lh).
$$

The estimates follow by integrating the second derivative $2\sec^2 x$ of $-2\log\cos x$ twice. Join each block's endpoints by a shortest projective arc of constant speed. The sum of their speed-squared integrals, divided by $\alpha^2$, satisfies

$$
 \mathcal E_0=\sum_{\text{steps}}\sum_B
     \frac{d_B^2}{\alpha^2\Delta}
 \le \frac{L^2}{\alpha^2}\sec^2(Lh).                  \tag{1}
$$

We need only the resulting finite family of arcs and its junction states.

## 3. Chains and intervals

At a junction the state factors over the nonempty intersections between the two partitions. Indeed each first-partition block has a pure reduction, which by the second partition is a product of reductions on the intersections. Every factor in that product must have rank one.

Make a vertex for each block of each step. For every intersection of size at least two, draw an edge from the earlier vertex to the later one, carrying the pure factor on that intersection. All other intersections are single sites in pure states. At the global endpoints every site is pure as well.

For $k\le3$ each vertex has at most one entering and one leaving edge. Time increases along edges, so the components are chains, including single vertices. Index each chain's vertices consecutively. Follow each site through the edges containing it. A maximal such passage, possibly consisting of just one vertex, will be called an occurrence. It is a discrete interval of vertices in a chain. Its entrance and exit states are pure one-site rays. A site crossing a singleton intersection ends one occurrence and starts another, even if both vertices are in the same chain.

For each physical site $i$, all its occurrences taken together tile the time interval, with repetitions in a chain allowed. For an occurrence $e$ let $\tau_e$ be its total duration, and $\alpha u_e$ the projective distance between its entrance and exit rays. At a change of occurrence the exit and the next entrance are the same ray. The global endpoints are orthogonal, hence

$$
 \sum_{e\text{ of }i}\tau_e=1,\qquad
 \sum_{e\text{ of }i}u_e\ge1,\qquad
 A_i:=\sum_{e\text{ of }i} u_e^2/\tau_e\ge1 .         \tag{2}
$$

The last inequality is Cauchy–Schwarz.

Represent a chain in a tensor product with one binary coordinate for each of its occurrences. At each vertex the active coordinates are exactly the sites in that block. Keep all other coordinates in fixed one-site rays, the entrance ray before the occurrence and the exit ray after it. This defines a continuous curve of rays on the chain. At a common boundary the continuing coordinates carry exactly the common intersection factor. All departing and arriving coordinates have their respective fixed rays there. Thus the pieces match projectively. The active motion is the block arc and adding the inactive factors costs no speed. This tensor product just stores the finite list of block motions in a proof of an inequality. It is not used to implement a charging protocol.

Choose an orthonormal basis separately for each occurrence so its entrance and exit rays are represented by $(1,0)$ and $(\cos(\alpha u_e),\sin(\alpha u_e))$. Choosing the phase of the second vector permits this even for orthogonal rays. Replace every coordinate of the full chain vector, in this product basis, by its absolute value. We get an absolutely continuous nonnegative real unit vector on each chain. This operation preserves all fixed factors, with their nonnegative representatives, and never increases speed. To see the latter take horizontal lifts on each arc and use the coordinatewise Lipschitz property of absolute value. The sum of the new Euclidean squared-speed integrals divided by $\alpha^2$ is at most $\mathcal E_0$.

## 4. Varying all occurrences of one site

In the real arrays just constructed we can change the prescribed exit angles of one physical site while controlling expected energy. Different occurrences of that site have disjoint active times. In particular at almost every time in a given chain, at most one of the changed coordinates is active.

For one occurrence $e$ write each pair of amplitudes indexed by the other coordinates $z$ as

$$
 (f_{0z},f_{1z})=r_z(\cos\theta_z,\sin\theta_z),
 \qquad r_z\ge0,\quad 0\le\theta_z\le\alpha .
$$

To replace $u_e>0$ by $u'_e\in[0,1]$, keep $r_z$ and replace the angle by

$$
 \min\{\alpha,(u'_e/u_e)\theta_z\}.
$$

Map a zero pair to zero. If $u_e=0$ we will always take $u'_e=0$, and in this case send every angle to zero. The map is positively homogeneous and preserves the radius of each pair. The entrance factor stays fixed and the exit factor becomes the desired one. Any other inactive factor is preserved, because it multiplies each pair by a nonnegative scalar. On the time span where $e$ itself is inactive this map merely exchanges one fixed unit factor for another, leaving the remaining vector unchanged.

For a fixed ratio $a_e=u'_e/u_e$ (zero in the zero case), this map is Lipschitz on the nonnegative quadrant. Indeed distances squared in polar coordinates are the squared radius difference plus $4r_1r_2\sin^2((\theta_1-\theta_2)/2)$, and the angular map is $a_e$-Lipschitz. The chain remains absolutely continuous. Almost everywhere with $r_z>0$ the original contribution to squared speed and an upper bound after the change are, respectively,

$$
 \dot r_z^2+r_z^2\dot\theta_z^2,\qquad
 \dot r_z^2+a_e^2 r_z^2\dot\theta_z^2 .               \tag{3}
$$

On the zero set both vector derivatives vanish almost everywhere, as for every absolutely continuous vector on a constant level set.

Apply these changes to every occurrence of site $i$. On each active interval only one change needs estimate (3). The others replace fixed factors and commute with that change there by homogeneity. At all remaining times the energy does not change. In particular if the new angles are random with $\mathbb E (u'_e)^2\le u_e^2$ for every occurrence, the expected total energy does not increase. Dependence among the changes for this site is allowed.

For site $i$ pick exactly one of its occurrences with probabilities

$$
 \Pr(e\text{ picked})=\frac{u_e^2}{\tau_e A_i}.
$$

Set $u'_e=\sqrt{\tau_e}$ on the picked occurrence and zero on all others. These are feasible angles by $\tau_e\le1$. Equation (2) gives $\mathbb E(u'_e)^2=u_e^2/A_i\le u_e^2$. Repeat this procedure one site at a time, independently between sites. Every previous change preserves the entrance and exit factors of all other occurrences. Conditional on all earlier changes, (3) therefore applies again. The final expected normalized energy is at most $\mathcal E_0$.

## 5. Covering the picked intervals

Fix any outcome. On a picked occurrence $e$ the chain has length at least $\alpha\sqrt{\tau_e}$ during its active time. Its two endpoint vectors have inner product at most $\cos(\alpha\sqrt{\tau_e})$, by the fixed unit factors on this coordinate and Cauchy–Schwarz on the remaining coordinates. Spherical distance gives the length bound. Its normalized energy on that interval is consequently at least one by Cauchy–Schwarz in time.

In each chain the normalized energy thus bounds the maximum number of pairwise vertex-disjoint picked intervals. The same number of vertices suffices to meet every picked interval. Indeed choose an interval with earliest last vertex, mark that vertex, remove all intervals containing it and repeat. The intervals used to choose the marks are disjoint, since each surviving interval must start after the last mark. This proves the needed statement including single-vertex intervals.

Across all chains these marked vertices cover every physical site, since each site picked one interval and is present at every vertex of that interval. Each vertex contains at most $k$ sites. Therefore every outcome has normalized energy at least $\lceil N/k\rceil$. Taking expectations and using (1), then letting $h$ tend to zero, proves the theorem.

The simultaneous rotations on any fixed partition into $\lceil N/k\rceil$ admissible groups attain the lower bound. The argument proves no rigidity claim at depth three for larger group counts. From size four onward, two distinct nonsingleton intersections can leave the same block, so the chain decomposition used here is no longer automatic.

## 6. Branching and the forest condition

For arbitrary $k$, form the graph in §3. An intersection of size at least two may also be split into smaller pure tensor factors at a junction whenever the actual state admits that split. In that case draw edges only for nonsingleton factors. Each physical site still has a well-defined directed path through the vertices for each occurrence, as its continuation at a junction is unique. Write $\mathcal I$ for these paths.

**Extension.** The same ceiling bound holds if, for arbitrarily small mesh sizes in §2, the undirected graph after forgetting parallel edges can be made a forest. In particular it suffices to have a finite list of consecutive time intervals with a prescribed admissible partition valid throughout each interval, for which that graph is a forest. In this case one may use whole intervals as steps, without a fine mesh. On each such interval the squared speeds of the product factors add to the squared speed of the full ray. In normalized arclength this bounds the sum of the squared block distances divided by duration by $L^2$ times that duration, by Cauchy–Schwarz. Constant portions may be retained using any positive durations and approximating arclength. More explicitly, replace normalized arclength by its convex combination with normalized original time, with a weight $\varepsilon>0$ on the latter. The speed is then at most $L/(1-\varepsilon)$, and one can let $\varepsilon$ decrease to zero. The product speed identity follows by taking local unit lifts, cancelling each factor's parallel part, and observing that the differentiated tensor terms are mutually orthogonal. Local lifts can be obtained by contracting all other factors against fixed vectors with nonzero overlap on a neighborhood of any given time.

Here are the changes needed in the proof. Store the entire finite array in one tensor product on the occurrences. At each positive-duration step use the product of the active block motions at all vertices of that step and the inactive factors as before. The common factors at the junctions ensure continuity. Taking moduli preserves all the products. The resulting sum of the normalized squared-speed integrals of all block factors is at most (1).

The angular change in §4 preserves the product structure within every step. On the current active block, the entries of all other factors just multiply each amplitude pair by a common nonnegative scalar. Homogeneity therefore makes the change act on the current block alone. The other changes for the same physical site act on fixed factors. The expected energy bound follows exactly as in §4 with the sum over all vertices.

For a picked occurrence $e$, consider the angle

$$
 \beta_e=\arcsin\|\Pi_{1,e} f\|,
$$

where $f$ is the nonnegative real unit vector in the full array and $\Pi_{1,e}$ projects onto label one of this coordinate. Within each step of its active interval the same angle is obtained from the current block vector alone, since all other factors are normalized. It is the spherical distance of that block vector to the unit sphere in the subspace with label zero on $e$, so its change is bounded by that block's length. Across steps the angle is continuous. Its total change is $\alpha\sqrt{\tau_e}$, so the sum of normalized energies of the vertices on the path of $e$ is at least one.

For any graph this bounds the total normalized energy below by the maximum number of vertex-disjoint picked paths. For a forest, root each component. Every picked path in it has a unique vertex closest to the root. Choose a path whose closest vertex is as deep as possible, mark that vertex, and delete all paths containing the mark. Any path meeting the chosen one must contain the mark. Indeed at a common vertex the two closest vertices lie on the same route to the root, and the one for the chosen path is at least as deep. Thus the chosen paths are disjoint. Continuing gives a set of marks meeting every picked path. As in §5 the marked vertices cover all physical sites, proving the extension.

A graph with a cycle can lose this property. For example three pairs may successively meet two at a time in four-site blocks, while the third pair stays by itself. The three continuing paths then intersect pairwise and have no common vertex. This is an obstruction to the covering argument alone.

## 7. Projecting selected paths, even in the presence of cycles

Here is a further bound on the finite graph in §6. Let $S$ be any subset of physical sites. Suppose that each vertex contains at most $r$ sites of $S$, where $1\le r\le3$. The normalized energy on the vertices that meet $S$ is at least $\lceil |S|/r\rceil$. In particular this gives the desired ceiling when $|S|>r(\lceil N/k\rceil-1)$. One may add such estimates on subsets whose incident vertex sets are disjoint.

For this assertion one can simply retain the computational-basis distribution on $S$ and take its componentwise square root along the original finite motions. At each vertex the retaining map replaces every vector of discarded coordinates by its Euclidean norm. It is contractive by the reverse triangle inequality, preserves normalized product factors and commutes with tensoring independent blocks. The projected motions on the nonempty intersections with $S$ thus have total normalized energy no greater than the original energy on vertices meeting $S$. They give continuous matching rays at the cuts. The argument of §§3–5 applies directly to these motions, using $r$ as the block bound. It required only absolutely continuous block arcs, their energy and matching endpoint data.

One can also project **after** the random choice, with a different subset for each outcome. Fix one outcome in §6 and let $S'$ consist of any picked occurrences such that at most $r\le3$ of their paths visit any given vertex. Then

$$
 \sum_{v\text{ visited by }S'} \mathcal E_v
 \ \ge\ \left\lceil |S'|/r\right\rceil,              \tag{9}
$$

where $\mathcal E_v$ is the normalized energy of the final block motion at $v$. In particular three picked paths with no common vertex cost at least two on their union, even if every two paths intersect.

To prove (9), retain only the active coordinates of $S'$ at each vertex by the same norm projection. Each retained coordinate has a pure entrance and exit, separated by $\alpha\sqrt{\tau_e}$ over its original active duration $\tau_e$. On shared intersections the projected factors still match, since we retained the same continuing coordinates from both sides. Departures and arrivals are distinguished even when they represent different occurrences of the same physical site. Now cut the retained motions at singleton intersections as in §3. The smaller graph consists of chains because each projected vertex has size at most $r$. For a retained occurrence $e$ the new pieces have durations $\tau_f$ summing to $\tau_e$. Their normalized angular displacements $u_f$ sum to at least $\sqrt{\tau_e}$ by the triangle inequality. Thus

$$
 \sum_{f\text{ in }e} u_f^2/\tau_f\ge1.
$$

This is exactly the inequality needed for a fresh application of §§4–5, this time selecting one piece per retained occurrence. Each new chain needs only pure endpoints for each piece, and each duration is still at most one. The first projection did not increase the energy on these vertices. Taking expectations in the second selection proves (9) conditionally on the first outcome.
