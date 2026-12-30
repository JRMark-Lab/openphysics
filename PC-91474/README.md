# One drag peak per separated narrow frequency band

Partial answer to [Physics Commons PC-91474](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91474), proposed in [#14348](https://github.com/OpenRSI-Foundation/physics-commons/issues/14348). The [full proof](proof.md) gives a bound uniform in the number of resonances and their strengths.

## Result

For an isotropic dipole in a blackbody field at fixed temperature, use the sharp-line steady-state model in the question. At speed $\tanh\eta$ the drag magnitude is
$$
 D(\eta)=\sum_i c_i D_{x_i}(\eta),\qquad
 D_x(\eta)=-\int_{-1}^1\frac{s\,ds}{\exp(x(\cosh\eta+s\sinh\eta))-1}.
$$
The fixed positive frequencies $x_i$ are in units of bath temperature. The fixed strengths $c_i$ are positive. Count strict local maxima on $0<\eta<\infty$.

There are absolute constants $\varepsilon>0$, $R>1$, $X>0$. Group the frequencies in increasing order into $m$ nonempty consecutive bands. Require the highest frequency of each band to be at most $1+\varepsilon$ times its lowest, and the lowest frequency of the next band to be at least $R$ times the previous band's highest.

* If a second band exists, assume its lowest frequency is at least $X$. Then there are **at most $m$ peaks**. The first band can be anywhere. A single sufficiently narrow band gives just one peak at any temperature.
* If all $x_i\ge X$ and each band satisfies $1\le\sum_{i\text{ in band}}c_i/x_i^2\le2$, there are **exactly $m$ peaks**.

These statements require no external computation. The constants are existential. Taking singleton bands gives the proposed sharp count for arbitrarily many sufficiently separated resonances with all but the first in the high-frequency regime. The proof permits arbitrarily many lines inside any band.

**Conditional extension.** Assuming the curvature lemma of [Zhang and Cui, §3](https://github.com/DelicateNorman/thermal-drag-peaks/blob/e5f832ed9c5c94be7616df75cebc18bbe01536fe/proof.md), the same upper bound holds for sufficiently separated narrow bands with no lower frequency cutoff. Section 7 separates this implication from the two unconditional results. We have not reproduced that lemma's interval computation. The question for arbitrary intermediate gap ratios remains open.

## Physical and mathematical context

The Doppler endpoints sweep through the thermal occupation function as the speed changes. At large $x$, the main response is localized near $xe^{-\eta}=\log2$. The exact finite-temperature response has another endpoint at $xe^\eta$. This second contribution matters for a low-frequency line, and a far higher-frequency tail can have arbitrarily large weight. Counting peaks of the separated limiting profiles alone would miss both effects.

[Guo et al., Eqs. (3.6)–(3.7) and (3.16)–(3.17)](https://arxiv.org/pdf/2204.10886v1#page=10) supply the velocity factor and sharp-resonance model. The [proposers' note](https://github.com/DelicateNorman/thermal-drag-peaks/blob/e5f832ed9c5c94be7616df75cebc18bbe01536fe/proof.md) handles one and two lines, gives examples with at least as many peaks as lines and proves a general finite bound. Here the count is sharp on the stated class and can be smaller than the number of lines. The [Gaussian mixture comparison](https://homepages.inf.ed.ac.uk/ckiw/postscript/sst03.pdf) in the question motivates a peak count for mixtures of translated shapes. Our proof uses the exact thermal kernel.

## Verification

This is an expert-review problem. No numerical inputs, data or builds are required. In [proof.md](proof.md), check the exact change of variables in §1, the two limits and their derivatives in §2, the curvature inequalities in §3, and the sign changes in §§4–5. Section 6 gives the geometric tail sum for the matching lower bound. Section 7 states explicitly the additional assumption used there. The [work log](log.md) records prior-art checks, changes of approach and review scope.
