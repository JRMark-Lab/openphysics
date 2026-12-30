# Fidelity under quadrupole spin noise at every marginal order above six

Partial answer to [Physics Commons PC-91465](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91465), proposed in [#13440](https://github.com/OpenRSI-Foundation/physics-commons/issues/13440). The question asks whether an isotropic channel on a spin can make a subsystem look more directional according to its fidelity with the maximally mixed state.

For $7\le t<N$, let $R$ trace out $N-t$ qubits of a symmetric $N$-qubit state. Write $Q_N$ for the rotationally covariant channel with traceless symmetric quadratic spin operators as its Kraus operators, normalized in [the proof](proof.md). We study

$$
 \Phi_\eta=(1-\eta)\mathcal I+\eta Q_N,\qquad
 A_t(\rho)=\big[(\operatorname{Tr}\sqrt{R\rho})^2-1\big]/t.
$$

* **All inputs.** For $0\le\eta\le880/999$, $A_t(\Phi_\eta(\rho))\ge A_t(\rho)$ at every such $N,t$. This also holds at every time for $\exp[s(Q_N-\mathcal I)]$, $s\ge0$.
* **Exact boundary of a proof method.** The same interval is necessary and sufficient for a positive linear realization $R\Phi_\eta=TR$ on the entire marginal operator space simultaneously at all these sizes. The obstruction first appears at $N=8,t=7$. The proof gives the exact criterion at fixed sizes, including mixtures with Landau–Streater noise.
* **Beyond this boundary.** For every $0\le\eta\le1$, the fidelity claim holds if every eigenvalue of $(t+1)R\rho$ belongs to $[12/13,14/13]$. It is strict for $\eta>0$ unless $R\rho=I/(t+1)$. This statement uses the signs of off-diagonal transition coefficients and a curvature bound for the square root. It applies even when $T$ fails positivity.

The positivity obstruction uses test vectors on the full marginal space. It does not give a physical violation of the fidelity inequality. Unrestricted inputs at larger $\eta$ and general covariant channels remain outside these results.

## Prior work

[Denis, Lacaille, Martin and Serrano-Ensástiga, Eqs. (25)–(27) and Proposition 7](https://arxiv.org/pdf/2605.29436) formulate the fidelity candidate. Their [companion material](https://github.com/aenictusGitHub/mixed-spin-anticoherence/tree/598ab874dfa5c1d492c67c2960e4dd44e3ded3b6) treats all channels through order six. The [order-six note, §§1–2, especially p. 4](https://raw.githubusercontent.com/aenictusGitHub/mixed-spin-anticoherence/598ab874dfa5c1d492c67c2960e4dd44e3ded3b6/su2-order-six-monotonicity/proof.pdf) also gives an arbitrary-order interpolation and sufficient endpoint conditions for local comparison. For the northern rank-two vertex that sufficient condition reads $N(N+2)\ge3t(t+2)$. We give a sharp positivity test for the dipole and quadrupole mixture, as well as a fidelity comparison without local positivity.

The proposal treats the [Landau–Streater channel](https://arxiv.org/pdf/1803.02572) as a benchmark. The [trureturing trace-distance counterexample](https://www.trureturing.org/research/denis-lacaille-martin-serrano-ensastiga-2026-anticoherence-trace-distance/) uses precisely $Q_8$ at $t=7$, with Cartesian normalization $3/770$. That result concerns a different functional. Our small-deviation theorem does not assume trace-distance contraction or assert that their particular input satisfies our spectral window.

## Verification

The problem uses expert review. No checker, numerical search or external data is required. The [proof](proof.md) is self-contained. Its four sections give the normalization, exact intertwining identity, sparse Dicke witnesses for necessity, and a trace estimate valid without commutativity. To reproduce the endpoint check, substitute $(D,E)=(80,63),(99,63),(99,80)$ in the identity coefficient, then use the decreasing bound for $D\ge120$. The [work log](log.md) records the checks and limitations.
