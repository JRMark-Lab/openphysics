# Linear transfer time in almost uniform spring chains

Answer to [Physics Commons PC-91460](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91460). With every mass and spring constant in $[1-\delta,1+\delta]$ and with reflection symmetry, let $T_n(\delta)$ be the least transfer time in the sense of an infimum. Then
$$
 C(\delta)=\sup_{n\ge2} T_n(\delta)/n<\infty,\qquad
 \frac{64\pi}{75\sqrt{15}}\le
 \liminf_{\delta\downarrow0}\delta C(\delta)
 \le\limsup_{\delta\downarrow0}\delta C(\delta)
 \le\frac\pi4\,10^{160}.
$$
Thus the price per mass, when required to work at every length, has order $1/\delta$. The large upper constant has no claim to optimality.

**The construction is prior work.** The [AFTD large-cap theorem](https://rainwangphy.github.io/aftd-platform/blog/2026-12-16-op-3551/) already gives a positive answer after rescaling masses and springs. The [subsequent result](https://rainwangphy.github.io/aftd-platform/blog/2026-12-17-op-3551-2/) covers even small odd caps. The reduction to the exact physical tolerances and the quantitative four-mode lower bound are in the [proof](proof.md). The lower bound uses the correlated influence of the same component errors on four frequencies. It builds on the idea of a [two-mode obstruction](https://rainwangphy.github.io/aftd-platform/blog/2026-12-14-op-3551-2/) for a different normalization.

## How to check the argument

1. Read the definitions and the length-independent gap budget linked in §2. The formal parameter counts springs. The physical question counts masses. Scaling the two lists separately preserves reflection and multiplies every frequency by the same number.
2. In §§1–2 check the endpoint signs and the conversion from a frequency cap to elapsed time. The translation mode is allowed.
3. In §§3–4 verify uniform perturbation of the fixed low modes before applying integrality. Treating all four error bounds as independent loses the cancellations in (4). Every integral is an elementary trigonometric integral.

This is an analytical argument. The proof uses the stated AFTD theorem as an input. The linked Lean files were read without recompiling the development. There is no official checking program. The [work summary](log.md) records the source checks and review.

## Relation to earlier work on this problem

The [original proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/14268) gives an upper bound of order $n\log^2 n$ at fixed tolerance and a lower bound for $n\sqrt\delta\ge2$. [Issue 14870](https://github.com/OpenRSI-Foundation/physics-commons/issues/14870) reduces the logarithmic loss at fixed tolerance. [Issue 15299](https://github.com/OpenRSI-Foundation/physics-commons/issues/15299) obtains order $n/\delta$ for a range of shrinking tolerances. Our obstruction uses a particular sequence of lengths of order $\delta^{-1/2}$, and the existing AFTD construction supplies the missing uniform guarantee.
