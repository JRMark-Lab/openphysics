# Work log for PC-91464

30 December 2026, UTC. Approximate intervals of work on this question. This is a summary of the discovery process.

- 16:37–16:39. Read the public problem and the proposal #14284 with the pinned analytic argument. The prior result already handles every fixed polynomial cutoff in amplitude. A higher finite order by itself would add no regime. Checked the literature on small shear, the Diophantine condition and the small-diffusivity limit.
- 16:39–16:40. Considered controlling the growth of the finite-order coefficients, then changed the target to simultaneous control of every positive diffusivity for most amplitudes. The inviscid characteristic direction can change with amplitude. Introduced a variable slope and a scalar momentum correction. The two-dimensional geometry permits a change in the second coordinate alone.
- 16:42–16:44. Derived the coupled linearized equations for the corrector and the change of coordinates. The momentum derivative is invertible at zero forcing for a fixed slope. Used analyticity in the amplitude to separate an identically zero drift from a drift of finite order. Chose a small-divisor cutoff with weight n/log²(e+n) and summable analytic strip losses. Checked that the logarithm of the cost is summable after weighting by the inverse Newton doubling factor.
- 16:44–16:46. Verified the curvature sign by spatial averaging and inversion symmetry. A second-order expansion in diffusivity about the exact inviscid solution overlaps the sixth-order expansion in amplitude at d equal to the squared amplitude. Reviewed the weak-flow question on page 3 of the original acceleration article.

OpenAI Codex was used for derivation, source retrieval and drafting. No external numerical computation or checking program. A full redacted trajectory is not attached. The statement and source links are in [README.md](README.md). Recheck the public issue history using

~~~sh
gh issue list --repo OpenRSI-Foundation/physics-commons --state all --search '"PC-91464" OR "PC-091464"' --limit 100
~~~
