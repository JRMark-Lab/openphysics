# PC-91168 · Low-spin variational states on a ferromagnetic ring

For each even ring let $E_S$ be the lowest energy at total spin $S$. The [proof](proof.md) gives the following upper bound at translation eigenvalue $-\exp(2\pi i k/L)$, where $-S\le k\le S$:
$$
 E_{S,k}-E_0\le L^{-3}\left(2\pi^2[2S(S+1)-3k^2]+O(A^S L^{-1/6})\right).
$$
Here $A>1$ is absolute. The estimate holds for every fixed spin at sufficiently large even length and uniformly up to $S\le c\log L$ for a sufficiently small absolute $c>0$.

The result is **partial**. In particular the upper bound on the lowest triplet splitting has coefficient $2\pi^2$. A positive upper bound leaves the sign of $E_1-E_0$ open. For every fixed $S\ge3$, the two outer choices $k=\pm S$ give strict inequalities $E_{S,k}<E_0$ for all sufficiently large even rings.

## How the bound works

The first two real harmonics of a lowest singlet form an approximately orthonormal pair in averaged matrix elements. A trial polynomial depends both on the rotations of the pair and on its deviations from orthonormality. In the limiting energy, (13) isolates two positive squares caused by symmetric deformations. Extending functions of a rotation by a first-order polar correction cancels these squares. A separate term from the exchange-odd part of a double commutator gives the negative contribution to the axial rotation energy. Matrix elements of the rotation representation then select exact total spin and momentum at finite length.

No diagonalization or numerical certificate is required. Sections 2–4 record the asymptotic inputs and derive the needed singlet estimates. Sections 5–6 prove the variational formula and its spin and momentum labels. Section 7 controls the growing-spin range. The [research summary](log.md) gives the chronology and the scope of review.

## Related work

* [Heson, Starr and Thornton, Conjecture 2.1](https://arxiv.org/pdf/2307.12773v5) is the ordering question. Their Lemma 2.3 and its subsequent discussion give simplicity and the translation phase of the lowest singlet. Their §2.2 uses single Fourier modes.
* [Dhar and Shastry](https://arxiv.org/abs/cond-mat/0005397) discuss macroscopic strings and Bloch walls. As explained by Heson, Starr and Thornton on page 8, the Bloch wall trial vectors need not lie in an exact total-spin sector. Here the trial vectors are constructed in exact joint sectors, and their energies are compared directly to the true singlet minimum. A leading energy law on scale $1/L$ alone would leave the splitting on scale $1/L^3$ undetermined.
* [Zhang and Cui, #10307](https://github.com/OpenRSI-Foundation/physics-commons/issues/10307) give a uniform leading energy law, finite checks, and the upper coefficient $8\pi^2$. We use their §10 singlet structure factor and energy estimate.
* [Kuang, #10802](https://github.com/OpenRSI-Foundation/physics-commons/issues/10802) compares a triplet to singlets using a first-harmonic frame, local windows and a gradient square. [Ma, #13000](https://github.com/OpenRSI-Foundation/physics-commons/issues/13000) restricts the momenta of possible violations. [Zhang and Cui, #14424](https://github.com/OpenRSI-Foundation/physics-commons/issues/14424) improve the reverse comparison to order $L^{-3}$ and bound the number of relevant momentum sectors. Our direction of comparison starts from the lowest singlet. The earlier construction and square are credited at the corresponding steps of the proof.
