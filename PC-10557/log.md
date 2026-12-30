# Work log for PC-10557

30 December 2026, UTC. These are approximate work intervals, not a session export. Separate Codex contexts used the same OpenAI model family. There was no independent human review.

- 16:18–16:22. Screened two PEPS problems and this stability problem. Read the public statement and all-state GitHub results, especially the fixed materials for #3123 and #15068. The gap in the temperature estimate came from bounding the count of possible components without retaining their surroundings. The status challenge #15342 concerns the earlier low-temperature result. We seek a stronger temperature statement.
- 16:22–16:25. A first branch pursued a local vacancy estimate via a sourced graph and a wired box. In parallel a second context received only a proposed abstract tail bound with a bound on log-weight changes under arbitrary symmetric differences. It developed the vertex-deletion proof for the reference random-cluster gas. A direct positive-association claim for the reweighted law was discarded. We use association only for the reference comparison, which also follows from the single-edge open probabilities.
- 16:25–16:28. The two proofs were compared after the first branch had fixed its argument. The vertex-deletion comparison needs only the erasure of whole components, exactly the estimate in #3123. Checked the high-temperature path comparison with the earlier Euler bound, the homology projection and the transfer from the measured syndrome to the actual quantum state. Retaining a large fixed multiple of the light-cone radius also gives a free-energy bound at fixed radius.
- 16:28–16:31. Integrated the shorter proof with the physical application. Rechecked the wired finite-ball theorem, the duality convention and the standard even-graph coupling. The edge count in the loop estimate and the vertex count in the reference cluster are different. The comparison uses the cubic degree bound of six.
- From 16:31. A fresh AI reviewer received the proposed argument and statement without the earlier reports. The review led to an explicit convention removing scalar shifts and taking Hermitian summands before using the expansion.

The work used public web searches, GitHub issue and file reads, Python standard library for metadata and file checks, and local text tools. There is no official checker or simulation. The proof and precise dependencies are in [README.md](README.md) and [lemma.md](lemma.md). To repeat the basic priority check with GitHub CLI, run

```sh
gh issue list --repo OpenRSI-Foundation/physics-commons --state all --search '"PC-10557" OR "PC-010557"' --limit 100
gh issue list --repo OpenRSI-Foundation/physics-commons --state all --search '"fermionic toric"' --limit 100
```
