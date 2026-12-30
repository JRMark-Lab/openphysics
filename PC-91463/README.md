# PC-91463 · Analytic force law and uniform control of the critical points

[Problem](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91463) · Partial result · Expert review

For the minimal graph on a disk with heights $\pm H$ on the semicircles, write $F$ for the force across the diameter, $D=2-F$ and $R_s(H)=D(H+s)/D(H)$. We obtain a compact interval independent of $s>0$ containing all critical points and a uniform finite bound on their number, counted with multiplicity. The ratio has positive derivative below that interval and negative derivative above it. The exact single-peak property remains open.

## Reading order

1. [proof.md](proof.md) proves analyticity at every positive height and in the parameter $\exp(-2\pi H/F)$ through zero. This implies the common terminal interval by differentiating a convergent expansion. Check the lower flux bound in §2, the two ground states in §4 and the strong convergence in §5.
2. [small.md](small.md) constructs a conformal graph in a wide rectangle. It gives $F(H)=(4/\pi)H\log(2\pi/H)+o(H)$ and $F''(H)\sim-4/(\pi H)$ as $H\downarrow0$. Check the image kernel, limit on the strip, uniform invertibility by the disk Steklov problem and the two derivative bounds. Section 6 combines the results to prove the uniform critical point bound.
3. [log.md](log.md) records how the two arguments were developed and checked. Neither argument needs numerical data.

## Earlier work

The [proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/14279) and [Zhang and Cui, §§1–7](https://github.com/DelicateNorman/split-circle-film/blob/97bdae05e9227d4c3df16a3caca5068554296b7a/proof.md) prove flux ordering and give the conformal rectangle, two endpoint asymptotics and initial and terminal monotonicity for each fixed step. Their diagnostic in §7 motivates the logarithmic Gauss variable. We use the analytic portions and do not rely on the numerical checks. For existence and uniqueness see also [Mazet, Rodríguez and Rosenberg, Theorem 3.3 and Remark 3.4](https://arxiv.org/pdf/0806.0498v1). The separate-frame experiments and theory of [Walzel et al.](https://arxiv.org/pdf/2203.16140v3) concern a different geometry.
