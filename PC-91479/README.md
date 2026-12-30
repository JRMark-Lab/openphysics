# The optimal decay prefactor for four traps on an odd quantum ring

Proposed full solution of [Physics Commons PC-91479](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91479). The [proof](proof.md) is analytic and includes the construction for every sufficiently large odd ring.

## Result

Let $N\ge5$ be odd, with nearest-neighbor hopping one, $i\dot\psi=H\psi$ and
$$
 (H\psi)_x=\psi_{x-1}+\psi_{x+1}
 -i\sum_{j=0}^3\gamma_j\mathbf1_{\{x=x_j\}}\psi_x .
$$
At each $N$ we may choose four distinct sites on $\mathbb Z/N\mathbb Z$ and independently choose all four time-independent strengths $\gamma_j>0$ without a budget. Write $G_4(N)$ for the supremum of the minimum of $-\Im\lambda$ over the spectrum. This is a decay rate in amplitude. Then
$$
 \lim_{\substack{N\to\infty\\N\ {\rm odd}}} N^{15/7}G_4(N)
 =2\pi^2 T,\qquad T=(16384/35)^{1/7}.
$$
In the proof **$N$ counts sites** and $n=N^{1/7}$ is a real scaling variable. A sequence attaining the limit has two strong sites close together, a third site at a smaller loss scale, and a weakest site separating two arcs of nearly equal lengths. With $b=8/T$, the latter two strengths are asymptotic to $16b\,n^{-4}/(7T^2)$ and $b n^{-6}$. The absolute difference of the two long arc lengths is asymptotic to $2n^6/b$. Section 8 gives the precise necessary conditions, including the permitted translation and reflection. The construction in §§5–7 imposes additional arithmetic conditions.

## Why the first two modes matter

The slowest waves nearly vanish at the traps. Three families of test waves measure this avoidance on successively longer paths. Their phase errors and endpoint costs form two- and three-dimensional lattice vectors. The nearly equal long arcs can have two modes close enough to share the spectral weight of one trial wave. This halves the necessary squared length for an exceptional vector. Section 4 puts all bounded-harmonic exceptions on one line in each test. At the optimum these exceptions all come from $q=\pm2$. The construction keeps this shared harmonic while arranging the other lattice vectors to have the required longer lengths.

## Verification

There is no official checking program for this expert problem. The proof requires no external data, numerical run or auxiliary code.

1. Sections 1–3 use dissipativity, spectral multiplicity and a scalar resolvent limit to control true eigenvalues. The argument allows the largest loss to diverge and covers resonances in the two short arcs.
2. Section 4 gives the necessary cost bounds and the elementary lattice packing calculation. The squared covolume constants are $7/16$ in two dimensions and $5/16$ in three.
3. Sections 5–6 construct sites for each sufficiently large odd $N$. The residue estimates work also for composite $N$. Two shear actions give the required joint support in the limit. The proof is existential and supplies no finite onset size.
4. Section 7 tests all spectral ranges, including the double root at the first long-arc harmonic. Section 8 derives the necessary equalities. The [work log](log.md) summarizes research and review.

## Earlier work

* [Zhang and Cui's proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/14371) and [pinned proof](https://github.com/DelicateNorman/slowest-quantum-ring-mode/blob/ea26cbd25eb1378fb8d082e5305556edfc1796bb/proof.md) give the order $N^{-15/7}$ and a resolvent estimate up to an unspecified factor.
* [Xie's submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/15390) and [pinned proof](https://github.com/zqxie77/physics-commons/blob/9e74f9cb451c251d2895cc50944304d6cf7751cb/solutions/zqxie77/PC-91479/submission/proof.md) give exact prefactors with a sufficiently large minimum strength or sufficiently small adjacent gap difference. That work resolves the long-arc pair and introduces two useful arithmetic tests. The present proof optimizes the unrestricted problem and chooses sites to attain three sharp packing bounds jointly.
* For physical background see [Krapivsky, Luck and Mallick](https://arxiv.org/abs/1311.6298), [Agliari, Mülken and Blumen](https://arxiv.org/abs/0903.3288) and the question's [single-loss SSH chain reference](https://arxiv.org/abs/2607.10218). The [time-dependent detector on an infinite line](https://github.com/OpenRSI-Foundation/physics-commons/issues/14253) uses a different geometry and observable.
