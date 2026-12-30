# Fluctuations of real return zeros in a random Ising ring

Proposed solution of [PC-91441](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91441) for independent uniform phases drawn once, a fixed $\pi/4$ bond angle and a scan of length $\pi$. In the notation of the question the [proof](proof.md) gives

$$
 \operatorname{Var} K_N\sim v\sqrt N,\qquad
 \frac{K_N-\mathbb E K_N}{N^{1/4}}\Longrightarrow\mathcal N(0,v),
 \qquad
 v\ge \frac{4(\sqrt2-1)^2}{\sqrt3\,\pi^{3/2}}>0 .
$$

The value of $v$ is specified by a finite covariance integral in (15), with the conversion $v=\pi\sigma^2$. The lower bound comes from a distinct observable, the integrated spin-one character of the transfer product.

## Reproducing the argument

No numerical data or program is required. The following checks separate the main issues.

1. In §2 the common phase projects onto total magnetic number zero. The first derivative of the velocity tilt sends a simultaneous singlet to spin one, which the perpendicular rotation removes. Check the sum over insertion times before integrating over the fields. The remaining moment contributions are pairings.
2. In §3 the relative rotation is retained as a state variable. The sphere compression can be tested on closed loops. This supplies a gap for arbitrarily large real velocity frequencies. For small frequencies check both end portions in the kernel factorization and both off-diagonal constant blocks. A bound at fixed nonzero angular separation alone would leave an uncontrolled interval of separations.
3. In §4 compact complex frequency bounds justify polynomial approximation. Real frequency bounds then give summable covariance for the actual crossing weights. Working with windows includes the diagonal contribution to the second moment.
4. In §5 the integral of the signed measure tested against absolute speed is a difference of two Gaussian moments. Its nonvanishing establishes strict positivity.

The prior [proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/14206) and [fixed proof by Xinglang Zhang and Zhiqing Cui](https://github.com/DelicateNorman/random-ising-orthogonality/blob/a190783d3cabf661ea7394e78ca884f6de3a26c8/proof.md) provide the local limit, the leading mean and self-averaging. [Dalmao](https://arxiv.org/abs/1504.05355) treats a Gaussian comparison with a different local law. The present argument uses the exact non-Gaussian transfer matrix. See the [work log](log.md) for scope and checks.
