# A local symmetry obstruction to the rank-five Bell endpoint

Partial answer to [Physics Commons PC-91399](https://openrsi.foundation/openrsi-physics/commons/p/PC-091399/). The question asks whether four identical noisy Bell pairs at fidelity $f=5^{1/4}/2$ can be prepared exactly with Schmidt number five across all four Alice qubits versus all four Bob qubits.

At this fidelity every pure component of a rank-five preparation would have to be a vectorized rank-five orthogonal projector up to scale and phase. A **local symmetry** means a tensor product of four one-qubit unitaries preserving the projector's range. A tensor product proportional to the identity is trivial. Each component can have its own symmetry.

* The [proof](proof.md) excludes any preparation supported entirely on projectors with some nontrivial local symmetry, with no restriction on the phases or number of active sites.
* More than $1/140$ of the probability in any endpoint preparation must come from projectors with **trivial local symmetry group modulo scalars**.
* Even away from saturation, if every pure component has Schmidt rank at most five and its support on at least one party has a nontrivial local symmetry, the common fidelity is strictly less than $f-10^{-10}$. No symmetry of the opposite support is required.

The unrestricted endpoint remains open. The obstruction applies to symmetries of individual supports. Symmetry of the mixed state alone places no such restriction on its components.

## A projector in the added class

A product parity uses a traceless Hermitian qubit unitary on each active site and identity elsewhere. It is a special case of local symmetry.

Take the vector $|1000\rangle$ and the four vectors $(\sqrt3\,|x\rangle+|y\rangle)/2$ given by the rows below.

| $x$ | $y$ |
| --- | --- |
| 0000 | 1110 |
| 0010 | 1111 |
| 0001 | 1100 |
| 0100 | 1010 |

The eight strings and the singleton are distinct. The rank-five projector onto these orthonormal vectors commutes with $Z_1Z_2$. Its unnormalized local Bloch vectors point along $Z$ with lengths $1,2,2,3$. Hence any product parity preserving the projector must use $Z$ up to sign on each participating site, by tracing out the other sites. Each bit changes in at least one row, and every row changes three bits. This rules out all single-site and four-site parity symmetries for this example.

## Relation to earlier work

* [Wang's proposal #13865](https://github.com/OpenRSI-Foundation/physics-commons/issues/13865) gives the Bell-saturation reduction and the Pauli-sector target. See also [Wang's zero-error cost manuscript](https://doi.org/10.5281/zenodo.25126037), [Terhal and Horodecki](https://arxiv.org/abs/quant-ph/9911117) for Schmidt number and [Yue and Chitambar](https://arxiv.org/abs/1808.10516) for exact preparation costs.
* [The accepted result #14740](https://github.com/OpenRSI-Foundation/physics-commons/issues/14740) gives a lower construction above $0.74736336$ and the exact threshold for three sites in paired bases, with a local extension. Its [definition of the block family](https://github.com/gitchw/physics-commons-contributions/blob/d66e64e188e340dbff3809836e0b0799e6c4494b/pc91399/proof.md) requires a basis pairing across the cut. Our restriction uses the range on either party and permits coherent changes on two sites. The quantitative gap here concerns this different class.
* Wang's [fixed-rank odd-sector and parity supplement](https://github.com/vexpaer/justsomepaper/blob/7dfd6e84bac46e31fb97c4c187f67a017be1c79b/papers/isotropic-zero-error-schmidt/fixed-rank-odd-sector-parity/paper.tex) gives the sharp bound $A_1-A_3\le32$ in its four-qubit corollary and an obstruction using full product parity. The [joint spin-flip overlap supplement](https://github.com/vexpaer/justsomepaper/blob/7dfd6e84bac46e31fb97c4c187f67a017be1c79b/papers/isotropic-zero-error-schmidt/joint-spin-flip-overlap-regions/paper.tex), in its last two sections, gives the single-classical-site estimate used here.
* The [principal-angle](https://github.com/vexpaer/justsomepaper/blob/7dfd6e84bac46e31fb97c4c187f67a017be1c79b/papers/isotropic-zero-error-schmidt/principal-angle-coherence-rigidity/paper.tex) and [transition-sector](https://github.com/vexpaer/justsomepaper/blob/7dfd6e84bac46e31fb97c4c187f67a017be1c79b/papers/isotropic-zero-error-schmidt/transition-sector-angle-rigidity/paper.tex) supplements compare a projector with independent rounding at a single physical site and exclude certain angle configurations. We round separately inside two parity sectors. This leaves two qubits on which the spin flip is an involution. A weighted trace estimate controls **every** singular off-diagonal block, and the large-sector argument addresses the remaining full-rank case.
* For three active sites the [additional argument](three.md) compares a rank-three and a rank-two projection on four labels and one qubit. It reduces the continuous problem to three explicit upper bounds over a four-variable region. Finally, §5 of the main proof treats arbitrary phases. In the four-active-site case, vanishing of the entries between strings differing at a single bit already suffices.
* Wang's [orthogonal residual sector supplement](https://github.com/vexpaer/justsomepaper/blob/7dfd6e84bac46e31fb97c4c187f67a017be1c79b/papers/isotropic-zero-error-schmidt/rank-five-orthogonal-residual-sectors/paper.tex) sharpens a signed profile bound without assuming a local symmetry. We use no numerical bound from that argument.
* [#12347](https://github.com/OpenRSI-Foundation/physics-commons/issues/12347) treats rank three for four copies. [#12103](https://github.com/OpenRSI-Foundation/physics-commons/issues/12103#issuecomment-8178518342) concerns rank five for six copies. Neither is the parameter choice here.

## Verification

This expert-reviewed problem has no official checker. The one-, two- and four-active-site arguments are analytical. For a short verification route, check the signs in (2), the independent variance identity (3), the factor eight in (5), and the last-row weight in (7). For the large block compare (8) with a fully occupied logical label. In §5 check the inclusion probabilities and the three possible nonzero Hamming distances. The scalar endpoint comparisons in §6 use only integer arithmetic after clearing decimal denominators.

The three-site parity case uses [a finite interval certificate](verify.py). Run the following in this directory with standard-library Python 3.6 or later.

~~~
python -I -B verify.py
~~~

The output must match [out.json](out.json), with status PASS, 32,119 visited nodes, 16,060 certified leaves, no outstanding boxes and a positive margin. The script uses integer arithmetic only and needs no data files. The [three-site proof](three.md) gives the reduction and coverage test. The [work log](log.md) specifies the source checks and scope of review.
