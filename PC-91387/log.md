# PC-91387 work log

30 December 2026, UTC. Times refer to work intervals, with other tasks in between. This is a work summary. No full redacted discovery trajectory is attached.

- 16:20–16:24. Read the public question, original proposal #13624, #14616, its pinned proof, the C25 entry and the pinned candidate-list preprint. Only a partial result was warranted. In particular the case of two spectral values for the entire Gram matrix already had a proof.
- 16:31–16:33. Checked the simplex calculation and the comparison with optimal pair measurements. A proposed equal-prior pure-state route was already covered by Xie. Chose weighted signals with common nonzero eigenvalue and arbitrary ranks. The first quadratic bound lost sharpness at the simplex.
- 16:33–16:36. Wrote the Gram perturbation as the difference of its spectral parts. The useful quantities were the overlap between phase conjugates of the negative part and the diagonal square-root deficit. An approach interpolating only the off-diagonal block norm had an unjustified boundary estimate. Replaced it by a full block bound with subtraction of the diagonal. Kept the first pair term exactly, then controlled all higher moments by duality. Used a trace conjugate for the positive spectral cost.
- 16:36–16:40. A separate Codex context read the proof and source materials, checked the constants, rectangular blocks, stationary scale and prior art. It found no error in the inequality. Read Kolli and Xie to separate optimal measurements from PGMs and the high-error case from the unrestricted one.
- 16:40–16:44. The reviewer identified the equality mechanism and supplied a mixed example. An earlier proposed example was in a high-error regime covered by prior work. Replaced it with a three-label construction and checked it analytically. Integrated the equality argument using the orthogonal phase conjugates and Fourier inversion.

AI-assisted throughout with OpenAI Codex, including review by a separate context in the same model family. Public search and file checks used the web, Python standard library, curl, Poppler and local text tools. Two wider issue searches by the reviewer hit rate limits. The main context completed the topic searches. Basic reproduction of the all-state check with GitHub CLI:

```sh
gh issue list --repo OpenRSI-Foundation/physics-commons --state all --search '"PC-91387" OR "PC-091387"' --limit 100
gh issue list --repo OpenRSI-Foundation/physics-commons --state all --search 'candidate-list PGM' --limit 100
```

The analytical proof and sources are in [README.md](README.md).
