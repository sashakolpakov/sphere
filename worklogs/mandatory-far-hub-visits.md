# Ascending empty rectangles force far-hub visits

In the [complete far-bank star](one-sided-material-hub-refunds.md), a pair of write times \(i<j\) forces a historical visit whenever \(x_i<x_j\) and no intervening queried rank lies strictly between these two ranks. The statistic uses distinct ordinary right keys and the smaller-rank bank as near.

At birth \(i\) the route to every larger unspent key uses the new private hub \(P_i\), in particular the route to \(x_j\). A pivot larger than \(x_j\) leaves that near route unchanged. A pivot smaller than \(x_i\) never had \(P_i\) on its route: it missed the original far side, and subsequent writes only prepend fresh names before an inherited suffix. Its last common station with the route to \(x_j\) is therefore strictly above \(P_i\). The far update retains that common station and its old suffix, so \(x_j\) retains \(P_i\). This covers every intervening write under the stated condition. At time \(j\) the return therefore traverses this hub. Each such pair charges a distinct combination of birth and visit. Other hub visits may occur.

For a uniform permutation of \(n\) ordinary keys, endpoints at temporal distance \(d\) form such an ascending empty rectangle with probability \(1/(d+1)\): among the \(d+1\) relative ranks they must be adjacent and increasing. Hence the number of historical hub visits satisfies

\[
 \mathbb E H\ \ge\ \sum_{d=1}^{n-1}\frac{n-d}{d+1}
 = (n+1)\sum_{s=1}^{n}\frac1s-2n .
\]

Thus retaining all the nonmixed cells and asking for a uniform mean \(H=o(n\log n)\) cannot complete this counting argument. This bound concerns that distribution and that residual inventory. A nonuniform family has its own visibility counts, and a relative replacement of the nonmixed cells could price a visit differently.

## An entropy bound for every query distribution

Recursively split the ordered ranks into nearly equal consecutive halves. For each internal interval record the binary word of left and right memberships in the query order restricted to that interval. The interval sizes fix all word lengths. The words recover the permutation uniquely by recursively interleaving the two child lists. There are at most \(n-1\) such words, with at most \(N=n\lceil\log_2 n\rceil\) bit positions altogether.

Every consecutive left-to-right transition in one word yields an ascending empty rectangle. Its two endpoint queries are consecutive amongst all ranks in that interval, which contains their entire intervening rank range. Its endpoint ranks have that interval as their unique splitting node, so different transitions charge distinct pairs. Let \(h\) bound the total old private-hub visits. The preceding forced-visit lemma bounds the number of these transitions by \(h\). In each binary word right-to-left transitions number at most one more than left-to-right transitions. Consequently all words together have at most \(2h+n\) changes of bit. It suffices to give their first bits and the positions of those changes. When \(h=o(n\log n)\), the binomial tail estimate gives
\[
 \log \#\{\pi:H(\pi)\le h\}
 \le O\!\left(n+(n+h)\log\!\left(1+\frac{N}{n+h}\right)\right)
 =o(n\log n).
\]
Here each first bit and each possible change position belongs to its specified word; no concatenation ambiguity is involved. Thus even a nonuniform distribution cannot realize factorial logarithmic entropy and sub-\(n\log n\) total private-hub visits simultaneously with this one-sided rule. The bound allows thinner entropy scales, and addresses neither partial refunds nor relative simplification of the red cells.

## Keeping selected private hubs blue

Let \(d_j\) be the sector count of birth \(j\) and \(h_j\) the number of later station visits to that particular \(P_j\). After the entire native construction, choose any set \(C\) of hubs to collapse and keep both birth half-fans of the others as fixed material. Process \(C\) in decreasing birth order. The proof of the [one-sided contraction](one-sided-material-hub-refunds.md) still applies. The reserved radial edge of an older hub was never used by a younger write. A skipped younger contraction leaves its original cells and edge classes untouched. Each performed younger contraction matches old used radial directions to separate private blue spokes, without identifying two older radial directions. When the older hub appears in that younger star, it appears on its used side. The older reserved edge keeps precisely its original near half-star, its two contraction graphs keep their matching form, and its marked native exterior survives. This argument concerns the edge and face occurrences of the supplied full-sector construction.

For a kept hub charge all \(2d_j\) birth cells as fixed, including the far half. All its spokes in the lookup tree have a fixed incident sector there. In a collapsed birth row its surviving upper cell is mixed whenever both old route endpoints are still blue. If either is a collapsed older hub, retain that cell as fixed: over all rows there are at most \(2\sum_{j\in C}h_j\) such sectors. Each visit to a collapsed hub can split its available radial direction at most once, so the red cores on active rows, and their pieces after removing fixed sectors, number \(O(n+\sum_{j\in C}h_j)\). Native and reset material costs \(O(n)\). Put
\[
 A_C=n+\sum_{j\notin C} d_j+\sum_{j\in C}h_j.
\]

The remaining mixed pieces inherit their complementary bank intervals from the original rims. On the old far bank, distinct ordinary radial stations of a birth row are distinct from the outset and can split later. On the bank that originally met its hub, each surviving spoke to a blue station is identified to its distinct old near radial direction by that hub's contraction. A younger collapse never merges two pre-existing radial directions, and an older collapse never merges two existing directions from the true red vertex to surviving blue vertices. Pieces end before a row station which itself becomes red. Thus the active end arcs retain distinct radial stations, including ordinary digons with distinct pages, and their branching incidences in the spherical link are \(O(A_C)\) by the [interface count](sampled-fan-archive-rectangles.md). Every surviving ordinary blue edge retains a fixed sector from the native bank, the reset, or a kept hub's birth fan. A contraction identifies a fresh spoke of a collapsed hub with an older radial direction; it never identifies two edges whose endpoints remain blue. The original bound of four uses of any such physical label per row therefore persists.

The [recursive shortening theorem](recursive-shortening-of-native-fan-turns.md) applies with bounded multiplicity, \(O(A_C)\) initial overhead and at most the original \(Q=\sum_jd_j\) active sectors. This supplies a relative sphere mesh of size
\[
 O\!\left(A_C\left[1+\log(2+Q/A_C)\right]\right).
\]
In particular choose the cheaper charge at each birth, giving \(A_C=n+\sum_j\min(d_j,h_j)\). A large mandatory rectangle count for all hubs does not by itself lower-bound this offline charge. A matching-family estimate for the joint birth sizes and future visits remains open.
