# How often does a change of deadline produce a corner?

**Partial solution of [PC-91430](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91430).** Two free rods must reach rest after a unit translation driven by a single common force. Let $0<A<B$ be the two round trips, with $A/B$ irrational. The question concerns the minimum squared force integral as the deadline $T=A+B+mA+nB$ changes. Can its slope jump vanish at any of these deadlines for $T\ge3B$, even when the two integer coefficients have opposite signs?

* **A whole interval.** For $3B<T<3B+\operatorname{dist}(B,A\mathbb Z)$ every such deadline gives a corner. The sign of the normalized slope jump is $(-1)^n$.
* **Late windows.** In any window of fixed positive length at large $T$, among combinations with $(m+1)A/T$ in a fixed compact interval, at most a bounded number can be exceptions. The bound is independent of the window location.
* **All signed coefficients.** Among $|m|,|n|\le M$ with $T\ge3B$, at most $O_{A,B}(M^{3/2})$ can be exceptions. Their fraction is $O_{A,B}(M^{-1/2})$. This includes nearly cancelling travel times.

Whether there is even one exception remains open here.

## Reading and verification

The starting point is [Zhang and Cui's proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/14120), specifically §§4, 8, 10–12 of their [fixed source note](https://github.com/DelicateNorman/common-force-rods/blob/8bec70b80c0f3aaca8d736f57cf94e2498de1f4c/proof.md). They established the extreme-edge current criterion and a limiting profile. In the earlier dense interval their proof ends at $T<3B$.

1. [The interval](proof.md) uses consecutive voltage differences. Eliminating the center of each isolated long row gives a chain with strict signs.
2. [The profile](profile.md) keeps the two jumps at their exact locations when passing from row averages to integrals. A Fourier estimate gives an $O(T^{-1})$ error after rescaling. The exterior zeros of the profile are simple. A residue estimate handles the tails and a rational calculation checks the two remaining cells.
3. [The box estimate](boxes.md) retains exponential decay up to a loss of $O(T^{-1})$ in the exponent. This makes the profile usable even when the two signed contributions are much larger than the deadline.

For the sole finite check use Python 3.6 or later, standard library only. Run `python3 -I -B verify.py` and compare with [out.json](out.json). The expected result is PASS, with 7 and 9 nodes respectively and maximum depth 3. Section 3 of the profile argument specifies every bound and coefficient used by the [verifier](verify.py). It checks polynomial inequalities for the profile. The problem has no official checking program.

See the [research summary](log.md) for the scope of the derivation and review.
