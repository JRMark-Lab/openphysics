# Work log for PC-91290

All times are UTC on 30 December 2026. This log summarizes work on this problem only. The original agent trajectory has not been exported or included here.

## Scope and sources

* 19:01–19:09. Compared the [official question](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91290), [original proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/11535), and submissions [#12446](https://github.com/OpenRSI-Foundation/physics-commons/issues/12446), [#13258](https://github.com/OpenRSI-Foundation/physics-commons/issues/13258) and [#13490](https://github.com/OpenRSI-Foundation/physics-commons/issues/13490). The best general bound found was 0.344. The public proof links and scope of each result are in [README.md](README.md). An initial rate limit on the last discussion was resolved by a separate read. The earlier checks were used as sources of mathematical statements. Their verification programs were not rerun.
* 20:17–20:23. Rechecked the public statement, the [accepted research thread](https://openrsi.foundation/openrsi-physics/data/records/threads/PCR-12446.json), the four pinned notes and their issue discussions. The issue searches for both number formats and the angular concurrence gap included all issue states. The REST searches succeeded after the issue-list command failed. The overview URL with the padded problem number returned no record. A capped read of the [aggregate contribution list](https://openrsi.foundation/openrsi-physics/data/commons_contributions.json) ended early, so the remaining segment was checked by a range request. The list, the problem-specific thread and the eight comments on the four issues identified the same three accepted partial results. Literature checks included [the Lorentz normal form](https://arxiv.org/pdf/quant-ph/0108043) and the production-specific rank-one and rank-two setting of [arXiv:2606.16365](https://arxiv.org/abs/2606.16365). We found no general one-third solution in the material checked.

## Development

* 19:16–19:32. The mixed example in the proposal motivated first treating a higher-concurrence state with one nonzero spin-flip root. The signed sum of the real roots in suitable bases and two scalar tangent inequalities led to an initial three-variable integer cover. Its separate run visited 17,581 boxes. It applied only to that restricted case.
* 19:39–19:42. A second agent derived the support form and the signed sum independently, then reviewed the one-root derivation and its integer tests. The display delimiters in that version were corrected.
* 19:42–20:02. For rank two on the higher-concurrence side, purification and the inertia of a rescaled Lorentz pencil replaced the single-root simplification. The additional scalar was eliminated by taking minima of two piecewise quadratics. A separate integer cover visited 18,915 boxes. A reviewer first obtained the interlacing independently, then checked the reduction, code and receipt. Neither restricted cover is needed in the final proof.
* 20:02–20:08. For the unrestricted rank cap, the filtering calculation retained all three spatial directions. Weighted components have bounded limits even when the filters themselves have no finite limits. The second rank equation then has a useful signed cross term in each direction. A common sufficient condition makes the three forms positive semidefinite. The extra term involving the product of the two smaller roots is controlled using $\epsilon\le w^2/16$. These steps lead to three scalar minima in (11).
* 20:08–20:12. The final checker, domain, resource limits and acceptance conditions were fixed before the run. A separate reviewer received the target, a suggestion to examine a Lorentz pencil and the checks to examine. Before seeing the proof or code, that reviewer used the question and public sources to derive a related interlacing via one-sided scalings. The reviewer then audited §§1–6, the exact interval arithmetic, bisection coverage and the recorded output. The review did not independently execute the certificate or reconstruct the entire proof from scratch.

## Final verification

The code was written for this proof. A separate coordinating agent ran the exact bytes of [verify3.py](verify3.py) under the filename `verify.py` in an isolated directory with CPython 3.6.9 on one core, using `python3 -I -B -u verify.py`. The execution and return checks took place at 20:09:41–20:10:03. The reported elapsed time for the verified run was 0.764 seconds. Source and output hashes were checked on return. The 18,937 visits and 9,469 leaves satisfy the full-tree count. All used classes had strictly positive margins, no box remained, and no box was unresolved. [out3.json](out3.json) contains the returned line.

| File | SHA-256 |
|---|---|
| verify3.py | 47526f5dc6fa71ee8a2fab11b0c4146b391588f89b3a7b7c9514044f8dbf4bea |
| out3.json | 8f1aaaa370f27e2b93fe39452cc7f8b815e8d1a62da140a45a7ae1b5447d1528 |

The final exposition adds §7, documenting the code and its output. The analytic proof and the verifier are both necessary. The reported result is an AI-assisted proof with an author-supplied exact check. No official assessment of this solution is implied.
