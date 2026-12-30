# Thermal fermionic toric order throughout the strict dual-Ising subcritical window

For [Physics Commons PC-10557](https://openrsi.foundation/openrsi-physics/#commons/p/PC-10557) we extend the proven temperature range by comparing the flux gas to subcritical Ising clusters. The key step estimates how much a vertex deletion changes the mean of the perturbative weight, using a common exterior sample. The result uses the quantum lemmas of [#3123](https://github.com/OpenRSI-Foundation/physics-commons/issues/3123) and the many-patch measurement of [#15068](https://github.com/OpenRSI-Foundation/physics-commons/issues/15068).

## Result and inputs

Use the side-$L$ cubic torus, one spin per edge, $H_0=-\sum_v A_v-\sum_p B_p$, with the fermionic toric-code checks of [Qian, #3123, §1, pinned proof](https://github.com/QingyunQian/OpenProblemHunter/blob/64591e5c83950a1e5bee6afc4cf66a2c729d6d80/problems/PC-010557-3d-fermionic-toric-code-thermal-lre/proof.md), denoted P. Let $K_c$ be the critical coupling of the simple-cubic Ising model with spin weight $\exp(K\sum_{\langle uv\rangle}\sigma_u\sigma_v)$. Set $k_B=1$ and
$$
\beta_*=-\tfrac12\log(\tanh K_c).
$$
For each **fixed** $\beta>\beta_*$ and fixed integer range $r$, there exists $\epsilon(\beta,r)>0$ independent of $L$. Allow any Hermitian $V=\sum_X V_X$ with edge-midpoint $\ell_\infty$ diameters at most $r$ and $\max_e\sum_{X\ni e}\|V_X\|\le\epsilon$. Before defining unnormalized weights, drop empty-support scalar terms, replace each summand by $(V_X+V_X^\dagger)/2$ and combine repeated supports. This leaves the Gibbs state unchanged and cannot increase local strength. No commutation, symmetry or translation invariance of $V$ is needed. Write $\rho=e^{-\beta(H_0+V)}/Z$ and let $\mathcal S_R$ be mixtures of preparations from site product states by unitaries of causal radius $\le R$, allowing co-located product ancillas and final discard.

For each $R=o(L)$, there is a binary measurement $G$ (the event called acceptance below) and positive constants $c_i$ independent of $L,R,V$ such that, for sufficiently large $L$,
$$
\Pr_\rho(G^c)\le e^{-c_1 L^3/(1+R)^2},\qquad
\sup_{\sigma\in\mathcal S_R}\Pr_\sigma(G)\le e^{-c_2 L^3/(1+R)^3}. \tag{P1}
$$
In particular the half trace distance tends uniformly to one. The same limit holds in place of $\rho$ for every $\omega$ with
$$
D(\omega\Vert\rho)=o\big(L^3/(1+R)^2\big), \tag{P2}
$$
including its Gibbs perturbation by any further Hermitian operator of norm $o(L^3/(1+R)^2)$. Also
$$
\inf_{\sigma\in\mathcal S_R} D(\sigma\Vert\rho)\ge
(1-e^{-c_2 L^3/(1+R)^3})\frac{c_1 L^3}{(1+R)^2}-\log 2. \tag{P3}
$$
For bounded $R$ this is an extensive variational free-energy penalty, by $D(\sigma\Vert\rho)=\beta(F_\beta(\sigma)-F_\beta(\rho))$ with the same Hamiltonian.

The new input is the [even-graph estimate (2)](lemma.md) at **all** $e^{-2\beta}<\tanh K_c$. We use P's stabilizer algebra, polymer bounds and local exchange obstruction as cited results, and [Kuang, #15068, pinned note](https://github.com/fykuang02/open-problem/blob/26ebf48284f1624944fe0d79337dfe2edbf09308/problems/PC-10557/README.md), denoted Q, for the multipatch test and entropy transfer. Their respective sufficient inverse-temperature conditions were $\beta>\log 10$ and $\beta>(\log621)/8$. The improvement is strict by §4 of the lemma. This is an extension of accepted results, with quantum inputs explicitly imported. The unperturbed threshold corresponds to [Zhou et al., p. 3 following Eq. (7)](https://arxiv.org/pdf/2503.02928). No assertion about the perturbed transition location, the equality case, or the absence of order at higher temperatures is needed.

## 1. Physical versus auxiliary closed loops

Write $x=e^{-2\beta}$. In P Lemma 1(3) and §2, the allowed joint syndromes consist of an even set of vertex defects $s_A$ and a null-homologous even dual edge set $E$ of violated plaquettes. Each sector has dimension eight. At fixed $s_A$ the measured conditional weights of $\rho$ are $x^{|E|}\mathcal W(s_A,E)$ on these physical graphs. This is a measurement law for a possibly noncommuting Gibbs state. It requires no diagonal-state approximation.

For orientation, at $V=0$ write $N=L^3$. Then
$$
Z_0=8 e^{4\beta N}\frac{(1+x)^N+(1-x)^N}{2}
\sum_{E\ {\rm even},\, [E]=0}x^{|E|}. \tag{P4}
$$
The unrestricted even sum equals $Z_{\rm Ising}(\operatorname{arctanh}x)/[2^N(\cosh(\operatorname{arctanh}x))^{3N}]$ by the bond expansion. The ratio of the restricted sum to the unrestricted sum lies in $[1/8,1]$ at every $x\in(0,1)$. Indeed, given the FK sample in §1 of the lemma, the even graph is uniform in its cycle space. Homology is a linear map from that space into $\mathbb F_2^3$. Its kernel has fraction at least $1/8$. Thus the sector restriction does not change the bulk pressure. This identifies the unperturbed dual point without fitting a numerical critical temperature.

For nonzero $V$, use P's constants
$$
M(0)=12,\quad M(r)=36(r+2)^3\ (r\ge1),\quad H=r+4,\quad N_r=3(4H+6)^3,
$$
$$
K_0=2(H+2)+4,\quad M_*=\sum_{m\ge1}3(2K_0m+2)^3e^{-2m},
\quad \lambda=\beta\epsilon e^{2\beta M(r)},\quad c=2e^4N_r\lambda.
$$
Choose $\lambda\le1$, $c\le1$ and $2M_*c\le\delta_*(x)$, with $\delta_*$ from §2 of the lemma. All bounds permit positive $\epsilon$ at each fixed $\beta>\beta_*$, without uniformity as $\beta\downarrow\beta_*$. P Lemma 4 explicitly assumes only the first two smallness conditions. Its later Peierls counting hypothesis is unnecessary here.

At fixed $s_A$, P Lemma 3(3) already defines the **small-polymer** weights on every closed graph, including winding graphs, by matching each contractible polymer box to a physical syndrome. These weights are real and bounded by $b_{\mathcal A}=\prod_{X\in\mathcal A}(e^{\beta\|V_X\|e^{2\beta M(r)}}-1)$. The compatible-polymer partition function $W(E)=\mathcal W_{\rm loc}(s_A,E)$ is positive by P Lemma 4(1)–(3). The exact $\mathcal W$ is needed only on the physical subset. There P Lemma 4(4) gives $\mathcal W=(1+\xi)W$, $|\xi|\le1/4$ for large $L$, uniformly.

For a whole connected component $D$ of an even graph $E$, P Lemma 4(3) gives

$$
|\log W(E)-\log W(E\setminus D)|\le 2M_* c\, |D| . \tag{P5}
$$

This is exactly the assumption (1) of the [even-graph lemma](lemma.md). Fixing missing edges to zero retains the same deletion estimate. No estimate on the ratio for partial component deletions is necessary.

Apply (2) to this auxiliary law, writing $Y_b$ for the total number of edges in components with at least $b$ edges. Nonzero total homology implies some component contains a winding cycle of length at least $L$. The auxiliary probability is at most $CL^3e^{-aL}$ by a union bound on roots. Conditioning on null total homology consequently costs at most a factor two for large $L$. Restoring the exact weights costs at most $(1+1/4)/(1-1/4)<2$ in any nonnegative expectation including normalization. Averaging over the **actual** $s_A$ distribution yields
$$
\mathbb E_\rho\exp(aY_b/2)\le 4\exp(CL^3e^{-ab/2}). \tag{P6}
$$
We have conditioned only on total homology zero. A configuration containing a cancelling pair of winding loops is still allowed.

## 2. From loop tails to the quantum test

We spell out the use of Q §§2–3 because it permits a fixed multiple of $1+R$ for the cleaning cutoff. Let $b=\lceil B(1+R)\rceil$ for a sufficiently large constant $B\ge1$ chosen below. Then $b=o(L)$. In P Lemma 5 take block width $w=2(b+5)$. The two shifted grids on each axis have cuts separated by at least $w/2$ across grids even with the final remainder block. Their eight product tilings ensure every connected component of fewer than $b$ edges lies strictly inside some block. The measured-syndrome Kraus construction deletes whole interior components and leaves other components intact. Any surviving edge thus belonged to a component counted by $Y_b$ in the original measurement. The product-ancilla dilation has causal radius at most $C_0 b$, with $C_0\ge1$, because each of eight rounds acts within disjoint blocks of side $<2w$ plus a bounded neighborhood.

Let $u=\lceil R+C_0 b\rceil+2$. Place $m=\lfloor L/(40u)\rfloor^3$ patches of side $28u$ on a periodic grid of spacing $40u$, putting the remainder in the last gap along each axis. In each patch after cleaning require $B_p=+1$ on every plaquette of the six rectangular surfaces of P Lemma 6, in its translated $[9u,20u]^3$ box. No vertex operator $A_v$ is tested. Let $q=(10^{-7})^2/4$ and define $G$ as fewer than $qm/2$ failures.

For each pure preparation, include all ancillas in the combined unitary. If the local success probability is $z>0$, the normalized projected vector pulled back by that unitary has reduced trace-norm distance at most $2\sqrt{1-z}$ from the original patch product. The local exchange contradiction in P Lemma 6, Steps 1–3, requires only the plaquette checks on those six surfaces to be positive and the dressed strings supported in the patch. It forces that distance above $10^{-7}$. Hence $1-z\ge q$, also when $z=0$. The pulled-back test supports are disjoint, so their outcomes on the product input are independent. The lower-tail Chernoff bound yields $\Pr_\sigma(G)\le e^{-qm/8}$ for each preparation, and by linearity for their mixtures.

For $\rho$, each failed patch contains a surviving defect. Split an Euler tour of an original connected even component of $j\ge b$ edges into at most $\lceil j/b\rceil\le2j/b$ pieces. Each piece can meet at most one tested patch by their separation, allowing a unit shift from plaquette to dual edge. Thus $G^c$ implies $Y_b\ge qmb/4$. By (P6),
$$
\Pr_\rho(G^c)\le4\exp(CL^3e^{-ab/2}-aqmb/8).
$$
For $L$ sufficiently large, $u\le(C_0+4)b$ and $m\ge d L^3/b^3$ with $d=[80(C_0+4)]^{-3}$. Choose $B$ so $Cb^2e^{-ab/2}\le aqd/16$ for all $b\ge B$. The remaining negative exponent dominates $\log4$ since $L^3/b^2\to\infty$. This proves (P1), using also $b\le(B+1)(1+R)$.

## 3. Relative entropy is applied after the complete measurement

For any state $\omega$, quantum data processing for the channel followed by the binary test and the entropy bound on a bit give
$$
D(\omega\Vert\rho)+\log 2
\ge \Pr_\omega(G^c)\log(1/\Pr_\rho(G^c)).
$$
With (P1) this proves (P2)'s conclusion by lower bounding half trace distance by the difference in test acceptance. With $\omega=\sigma\in\mathcal S_R$ it proves (P3). For a further perturbation $U$, the Gibbs variational principle gives $D(\rho_{\beta,V+U}\Vert\rho)\le2\beta\|U\|$. No diagonal hypothesis on $\omega$ or $U$ is involved. No homology conditioning is applied to either $\omega$ or a candidate circuit output.


## Reproduction and scope

This is a written proof. Read [the lemma](lemma.md) first, then use P Lemmas 1, 3 and 4 for the measured law and P Lemmas 5 and 6 with Q §§2–3 for the test. All coupling and size constants are specified by inequalities. The proof requires neither a simulation nor a numerical value of the critical coupling. The comparison of the two explicit inverse-temperature bounds reduces to the integer inequality at the end of the lemma. This problem has no checking program.

We use the explicitly identified prior results as mathematical inputs. We do not assume stability under local erasure for arbitrary channels. The new content concerns the component reweighting estimate and its consequences in the extended temperature interval. Our [work log](log.md) describes the development and the limits of the checks.
