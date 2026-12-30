# Work log for PC-91474

All times are UTC on 2026-12-30. This summary records the research and review steps. No complete redacted agent trajectory is attached or asserted to have been verified.

## 16:49–16:51 · starting point

A coordinating OpenAI Codex session suggested screening this question. A parallel Codex research session checked the sources, derived the argument and prepared the written materials. The sessions used the OpenAI GPT-6 family. Exact revision, reasoning settings, total usage and cost are unverified.

* Read [the public question](https://openrsi.foundation/openrsi-physics/data/commons/p/4573.json), ID PC-091474, displayed as PC-91474. This is an expert-review problem with no attached task files, checking program or stated source cutoff.
* Checked open and closed GitHub issues by the displayed and padded numbers and the phrases “blackbody drag” and “sharp resonances”. The matching question was [#14348](https://github.com/OpenRSI-Foundation/physics-commons/issues/14348). Its comments record acceptance at 06:08 UTC. PC-5426 concerns bounds on the drag magnitude. The specific PC-091474 record URL returned HTTP 404. The [results list](https://openrsi.foundation/openrsi-physics/data/commons/results.json), [index](https://openrsi.foundation/openrsi-physics/data/records/index.json) and [research links](https://openrsi.foundation/openrsi-physics/data/records/graph.json) supplied no earlier result on this question.
* Read [the original proposal's mathematical note](https://github.com/DelicateNorman/thermal-drag-peaks/blob/e5f832ed9c5c94be7616df75cebc18bbe01536fe/proof.md). The pinned commit matched the repository head when checked. Its one-line calculation and exact two-endpoint expression are used in §§1–2. Its curvature lemma enters the conditional extension only. No downloaded code or interval computation was executed.

## 16:51–16:58 · derivation

* A first attempt localized curvature bands using two logarithmic derivatives of the limiting curvature. For a fixed frequency $x$, the linear term of $zM_x''(z)$ at zero has coefficient $1-4I(\infty)/x^2$. This coefficient changes sign, so the initial low-frequency argument was insufficient.
* The operator $(1-\partial)(1+\partial/r)$ on $zM_x''(z)$ gives a positive interval with two simple ends in the high-frequency limit. The low-frequency calculation kept $y=x/t$ unrestricted. The logarithms at the two endpoints cancel to a multiple of $\log t$ in the remainder. This yields uniform curvature bounds in the presence of a very low line.
* The tail of a much higher line need not be small after multiplication by an arbitrary strength. The comparison in §4 divides each such tail by the positive band profile and proves convexity even near the endpoints. For speeds in a compact interval, §5 uses signed derivatives of the sum of the high tails. Alternating samples handle a limiting zero of higher multiplicity.
* Web searches included the exact title, speed peaks in blackbody drag, multiple resonances, thermal drag extrema and quantum vacuum friction. Checked [Guo et al., §§III B–C](https://arxiv.org/pdf/2204.10886v1#page=10) for the sign, half-frequency argument and velocity dependence, and [Carreira-Perpiñán and Williams](https://homepages.inf.ed.ac.uk/ckiw/postscript/sst03.pdf) for the separate Gaussian mixture question. The search was limited to public sources.

## 16:58–17:03 · proof and checks

* Wrote the sequential argument with all bands allowed to vary and the matching lower bound via the intermediate tests $(\log2)/\sqrt{bb'}$. The common constants are obtained by contradiction and geometric sums. No numerical separation factor is claimed.
* The compact-velocity analysis has a separate mixed limit, involving a line at zero frequency and one at a positive finite frequency. The proof of the additional all-temperature implication uses the cited curvature lemma only to handle this case. Its use of interval arithmetic remains an external dependency of §7.
* A separate Codex reviewer first received the statement and conditions, independently recovered the angular integral, limiting profile and a possible separation argument, and then read the proof. The reviewer checked the curvature bounds, large tail weights, multiplicity count, lower-bound sums and conditional input. This was a same-family mathematical review. It did not reproduce the external interval computation.
* Rechecked the public shard, result and research indices, and all-state searches for the bare number and both “blackbody drag” and “peak” at 17:02 UTC. Only the original proposal concerned this peak count. Software use was limited to search, public metadata reads with Python's standard library, writing and file checks. No numerical simulation, computer algebra system or formal verifier was used.
