# The spin-pair concurrence gap is strictly below one third

**Answer to [PC-91290](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91290).** Yes. In one kinematic bin, take any two complex two-qubit density matrices of ranks at most three. Give each explanation its own two analyzing powers in $[1/3,2/3]$. If the angular distributions are identical, then
$$
                      |C(\rho)-C(\rho')|<1/3 .
$$
Neither a production model nor additional angular data enter the proof. The result bounds the ambiguity in concurrence. The exact largest possible gap remains undetermined.

## Proof and verification

The argument in [proof.md](proof.md) has two parts.

1. §§1–6 compare the two Pauli matrices after rescaling the local polarizations. A rank-one comparison on each side of a Lorentz matrix pencil bounds an intermediate spin-flip factor. The two rank conditions then give an identity with three directional quadratic forms. Completing the square bounds all three forms at once, including in the limit of repeated Lorentz values. A hypothetical gap of at least one third would have to satisfy the resulting scalar inequalities.
2. §7 and [verify3.py](verify3.py) exclude those inequalities on their full domain. The three variables are the product of the analyzing-power ratios, the ratio of the two concurrences and the square of the smaller analyzing-power ratio. A fourth scalar is minimized analytically. Closed interval bisection with outward integer rounding covers the continuum.

For a normalization check, take a pure input in Schmidt form. Then $u=v=w=\epsilon=0$ in (6), and its right side is $(K-V)^2-E^2$. The parity blocks here are the two blocks of $4\rho'$. The product of their determinants is $256\det\rho'=s^4((K-V)^2-E^2)$.

From this directory run

```sh
python3 -I -B -u verify3.py
```

The verifier uses Python 3.6 or later and only the standard library. It has no input data, file access, randomness or floating-point operations. Compare its single JSON object with [out3.json](out3.json). The recorded run used CPython 3.6.9 and visited 18,937 boxes, with 9,469 terminal exclusions, no unresolved box and an empty stack. The result should be `PASS`. Each used exclusion class must have a positive integer margin, the unused one a null margin, and the leaf counts must sum to half of one plus the number of visits. The proof explains these tests and their different scales. An incomplete run gives no certificate.

The program verifies the last step of this proof. Physics Commons lists this as an expert-reviewed problem with no official checking program. The [work log](log.md) gives the development and review history.

## Prior work and scope

* The [original proposal, #11535](https://github.com/OpenRSI-Foundation/physics-commons/issues/11535) by Zhang and Cui gives the determinant factorization, solves the pure and parity-block cases, and constructs a mixed example with gap above 0.32967. See the [pinned proof](https://github.com/DelicateNorman/rank-three-spin-gap/blob/5894230ef884c866bd3653ea3cc3bf748addbe32/proof.md), especially §§2–5. We use its starting invariants.
* [#12446](https://github.com/OpenRSI-Foundation/physics-commons/issues/12446) obtains a global upper bound of $53/125$ through a [spectral envelope](https://github.com/yuema137/physics-commons-tasks/blob/f4442d045baff2c38e2078ca56cc11fae32a3bc7/results/pc-091290-concurrence-gap/PC-91290.md).
* [#13258](https://github.com/OpenRSI-Foundation/physics-commons/issues/13258) gives a global bound of $69/200$ and a bound below $1/3$ when $p\ge27/50$. Our inequality (1) is a consequence of [Titov's compression lemma, (4)](https://github.com/DTitovAI/physics-commons-research/blob/d372a92c2ec999b44c971460aef006d3f4c1144b/pc-91290/proof.md). We include its short derivation in §1.
* [#13490](https://github.com/OpenRSI-Foundation/physics-commons/issues/13490) reaches $43/125=0.344$ for the original rank cap by a [two-column test](https://github.com/vxtL/openrsi-solutions/blob/77c1775e0bd3b1ceeaaebaf2f4c4da80d574af2d/PC-91290/PROOF.md). The present comparison of the two spectra and the joint treatment of the three directional forms establish the strict one-third result throughout the permitted range.
* The two-qubit Lorentz normal form and its relation to the spin-flip roots are classical. See Verstraete, Dehaene and De Moor, [quant-ph/0108043, pp. 1–3](https://arxiv.org/pdf/quant-ph/0108043). Section 2 derives the needed full-rank form and compares the pencils before passing to the singular limit.
