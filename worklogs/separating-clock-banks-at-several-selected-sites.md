# Separating the two clock banks at several selected sites in one round

Consider two increasing runs in opposite block order on the two banks. At a clock insertion the untouched natural sites of the long run all precede the clock, while its untouched outer sites all follow it. A single new clock generator gives just two hubs for the old turns that cross these banks. A cohort with \(2k\) additional labels gives separate hubs for \(k+1\) consecutive segments on each bank instead. The extra inventory for the whole cohort is exactly \(20k+12\) plus its simultaneous cut price on the old turns, for \(k\ge1\).

Start in a chart with the [unit natural and outer anchors](permutation-matchings-from-cuts-of-an-expanding-path.md), first high suffix trivial and baseline \(x_H\). Use disjoint old anchors as follows. On the natural bank select \(u_1<\cdots<u_k<a<p\) in bank order, with \(a\) the clock's slot and \(p\) a parking slot. On the outer bank use the literal first gap and anchors \(b<v_1<\cdots<v_k\), with \(b\) the clock's other slot. Protect the final outer anchor as before. The old high natural gap at every selected natural slot has both endpoints equal to its anchor.

Use an increasing low cohort in the same order \(I_1,\ldots,I_k,B,J_1,\ldots,J_k\) on both banks, with active words \(y_{s-1}y_s^{-1}\), low conjugators one and \(y_0=1\). The \(I_i\) occupy natural slots \(u_i\) and all use the first outer gap. The \(J_i\) all occupy \(p\) naturally and use the respective outer slots \(v_i\). The real clock \(B\) occupies \((a,b)\). Apply the [two-bank insertion](two-bank-cohort-insertions-and-tree-pivots.md) with the identity pivots.

Give each old signed end a color in \(1,y_1,\ldots,y_{2k+1}\). Keep the old anchor left ends and the based endpoint color one. At a retained right end whose bank gap follows \(s\) new labels, pin color \(y_s\). Pin the right ends of \(u_i,v_i\) to \(y_i,y_{k+1+i}\), respectively, those of \(a,b\) to \(y_k\), and that of \(p\) to one. The signed-end substitution sends \(x\) to \(t_{\ell(x)}x't_{r(x)}^{-1}\), fixing the new letters. All retained bank coordinates are again single letters. Between helper insertions the long natural bank uses the colors \(1,y_1,\ldots,y_k\) while the long outer bank uses \(y_{k+1},\ldots,y_{2k+1}\).

Let \(E\) be the sum of \(w|t_g^{-1}t_{g'}|\) over the old weighted word turns \(gg'\), omitting the baseline. The old active words and every old internal neutral outside the selected empty gaps persist before the shear. Their length increment after it is precisely \(E\). Each crossing with distinct nonidentity colors introduces \(y_s^{-1}y_t\) between the old turns, with the orientation determined by the direction in which the turn is read. The two old endpoints now see separate right ends of their own colors. The turn joining the two new left ends can have both these ends fixed at the base in future rounds. A transition to color one uses just the nontrivial endpoint letter.

Each \(I_i\) has literal active \(y_{i-1}y_i^{-1}\) and its two natural neutrals become \(x_{u_i}'y_i^{-1}\) and the inverse. The active words (weight two) and neutral words (weight one) contribute \(8k-2\). The clock has active \(x_b' y_{k+1}^{-1}y_k(x_b')^{-1}\) and inverse neutral pair \(x_a'(x_b')^{-1},x_b'(x_a')^{-1}\), contributing 12. Each \(J_i\) has active \(x_{v_i}' y_{k+1+i}^{-1}y_{k+i}(x_{v_i}')^{-1}\), of weighted length eight. At the parking slot the raw neutrals are the successive differences of the old unit letters in the cyclic list \(p,v_1,\ldots,v_k,p\). After the shear their lengths are three at the ends and four in the interior, totaling \(4k+2\). The new unaltered baseline \(x_Hy_{2k+1}\) reduces to \(x_H'\). This proves the formula

\[
                             W'=W+E+20k+12.
\]

Only the clock and the two parking endpoints create exceptional connections outside the consecutive helper segments. The new active words also supply edges between successive segment ends, which can contribute to later cut prices. If each actual long-run write receives one helper on each of its two sides at the following clock, at most two extra labels per write are needed. Spare unit parking slots can be reserved one per clock and spare helper positions adjacent to each long-run site in the initial high order. A bound on \(\sum E\) and on the actual long-run writes across such a schedule remains necessary for a growth estimate.

## Two independent ordered partitions give different final orders

Take positive batch sizes \(k_1,\ldots,k_m\) summing to \(R\) and use only the displayed cohort operations. In an identity host let \(n=R+2m\) and \(H=2n+2\). Reserve the first \(R\) sites for the natural selections, the next \(m\) for the natural clocks and the following \(m\) for the natural parking slots. The outer clocks use positions \(n+1,\ldots,n+m\); the outer selections use \(n+m+1,\ldots,n+m+R\). At stage \(t\) use the \(t\)-th clock slots and the \(t\)-th parking slot, then choose \(k_t\) previously unused sites in each selection bank. All these choices are independent.

In natural order every original natural selection site acquires one \(I\) label, every clock one \(B\), and parking slot \(t\) exactly \(k_t\) consecutive \(J\)'s. The final natural ranks of all old entries and the ranks assigned to each of these roles are therefore known in advance. The first \(R\) entries in outer order are the \(I\)'s of the batches in reverse chronological order. Within one batch they appear in the chosen natural-site order. Reading them gives the first ordered partition. For each original outer selection site, inspect the entry immediately after that high label. Its natural rank gives its \(J\) batch, recovering the second ordered partition. This reads both from the final permutation without labels for time or a disk-filling kernel.

The count of different orders, the final rank, and the exact inventory along a play are consequently

\[
     \left(\frac{R!}{\prod_t k_t!}\right)^2,\qquad
     H+2R+m,\qquad
     4H-1+20R+12m+\sum_t E_t.
\]

For equal batches the logarithm of the count is at least \(2R(\log m-1)\). The established [native compiler and inverse](permutation-matchings-from-cuts-of-an-expanding-path.md) apply to distinct final orders with polynomial ambiguity at a common budget. For this stock the unresolved estimate is on \(\sum E_t\) for the actual successive multiway cuts. Each \(E_t\) can be computed before the step on its old turn graph with the indicated unit pins by the [isolating-cut formula](renewing-selected-portal-prefixes-by-cuts-of-the-word-turn-graph.md).

The [checker](verify_localized_clock_guard.py) independently assembles the cohorts, reads the actual natural and outer slots after the basis change, prices the literal words and compiles the physical disk system. It covers 19 independent placements, three consecutive rounds with overlapping spatial ranges and decoding of all nine variable orders for batch sizes one and two.
