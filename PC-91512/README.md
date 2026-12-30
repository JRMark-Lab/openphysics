# Odd phase alphabets in nine-level purification

This is a partial result for [PC-91512](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91512). The physical question is whether arbitrarily fast unbiased feedback can achieve a full-rank impurity exponent of $80/3$ in units of the measurement strength. Restricting the available phases gives a test of how strongly the answer depends on the measurement basis.

## Main results

For odd orders the best possible rate, allowing unbounded phase resolution, is $8(151+12\sqrt{93})/81$. Every bounded set of odd orders has a strict gap below this value. The proof gives the sharp single-edge value at each admissible odd order, matching rates at orders three, nine and infinitely many larger orders, and a constructive rate bound at every admissible odd order above 104.

For a general complex basis, the first and last column pairs of a ceiling mixture must each have a positive mean absolute second moment of the entrywise phase quotients. In any dimension above five, vanishing second moments on all edges force a strict deficit, with limiting rate ratio at most $507/512$.

The unrestricted bounds $26.407\le S(9)\le80/3$ from [Yu's accepted result](https://github.com/OpenRSI-Foundation/physics-commons/issues/13703) remain unchanged. The paper makes no claim that the odd phase classes exhaust a known family or contain matrices outside it.

## Reproduction

The [proof](proof.md) is analytic. No source code, data set, installation, numerical solver or checking program is required. The following checks suffice.

1. In §3 apply Newton's identities and reciprocal conjugation to a degree-nine polynomial. Check the triple partition bound by hand for sums zero and for sums $0,1,-1$.
2. In §4 fix the middle triple orientation and reduce the two outer angles modulo $2\pi/q$. Verify that both single angles and their difference attain their least circular distances together. Verify the column products of (3) by two three-term geometric sums.
3. In §5 check the first and last chains of lengths two, three and four. In the nine-phase example use $\ell=1$ and $r=-\varepsilon/3$. Equation (1) then checks every remaining prefix. Apply the cited finite-switching theorem to convert this certificate to a rate supremum.
4. In §6 separate the two outermost levels and apply Jensen's inequality to each end. For the large-dimension bound integrate the clipped linear function on the two intervals split at $3/4$.

All decimal inequalities in the proof are rational comparisons. Square positive quantities to check the radical estimates. The [research log](log.md) identifies prior inputs, derivation stages, limitations and AI involvement. It is a summary of work and does not substitute for a timestamped agent transcript.
