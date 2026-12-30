# Local rigidity of the two-copy Werner purification

[Physics Commons PC-91505](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91505) asks if two identical pairs already reduce the entanglement cost of purification at singlet weight $1/64$. This is a partial result.

**Every improvement would require a finite departure from the canonical product, even with arbitrarily large finite reference systems.** Write $\chi$ for the product of two vectorized square roots. Let $d$ be the minimum Hilbert space distance to its orbit of local reference isometries. For every purification of the two pairs within some radius $r>0$, the entropy in bits on $A_1A_2A'$ is at least $2E_P(W)+c d^2$ with $c>0$. Neither $c$ nor $r$ depends on the reference dimensions. The constants are existential. The result does not decide the global optimum.

## Method

The spectrum at the canonical product has three positive levels. Products of real Pauli matrices separate the second variation into sixteen blocks of size at most fifteen after quotienting by local unitaries. Exact rational intervals certify the signs of the pivots. Extra reference dimensions can introduce new Schmidt values at zero. A smooth function touching the entropy from below and a multiplier on the physical spins give a finite Hessian there. Its only additional flat directions rotate the reference embeddings. A uniform second derivative estimate gives a common neighborhood. See the [proof](proof.md).

## Prior results

* [The proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/14683) and [Open Quantum Problems PE4](https://openquantumproblems.com/np/PE4) distinguish two copies from the asymptotic problem. [Baghali Khanian and Negari](https://arxiv.org/pdf/2610.03630v1) prove the one-copy optimum at this weight and strict separation in the regularized limit. [PC-90670](https://github.com/QingyunQian/OpenProblemHunter/blob/283bf68f080a52f3b83a16c3953f858505f8c214/problems/PC-090670-werner-eop-canonical-and-transitions/proof.md) studies the one-copy curve.
* The local additivity results for [minimum output entropy](https://arxiv.org/pdf/1105.6122) and the [modular-operator proof](https://arxiv.org/pdf/2111.11385) concern unit spheres in linear subspaces. A fixed physical marginal imposes the matrix equation $NN^\dagger=\rho$, so those results do not directly imply the present constrained estimate.

## Reproduction

Use a standard Python 3 installation (tested on CPython 3.6.9). Run without optimization. No input files or external dependencies are needed.

~~~sh
python3 -I -B verify.py
~~~

The last line is a JSON object. Compare its fields with [out.json](out.json). The expected status is “all pivots positive”, with 16 blocks of total dimension 225 and 496 checks involving local generators. All reported interval endpoints are integers to be divided by the stated scale. The [script](verify.py) proves the finite sign statement in §3, conditional on the formulas derived in §§1–2. The auxiliary-dimension and neighborhood arguments in §§4–5 require mathematical review. This is an expert-review problem with no official checker. See the [work log](log.md).
