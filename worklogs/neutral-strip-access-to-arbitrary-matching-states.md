# Neutral strip access to arbitrary matching states

Fix a full numerical clock \(t\) on \(n\) sites in the pairwise comparison mother. Every partial matching \(x\) is reachable from a two-cap passing state by a finite path of neutral single transpositions provided either \(x\) has a fixed site or \(\delta=t^{-1}x\) has more than one cycle. In particular a prescribed perfect matching with at least two \(\delta\)-vertices can be inserted as a terminal of a passing strip on the same sites, regardless of its internal wiring or genus. A one-vertex perfect matching becomes accessible with two extra sites: place two adjacent sites in the full clock and match them to one another. One new site is then a singleton of the new \(\delta\), and the other is inserted in an old \(\delta\)-cycle.

The setup length can depend on the whole input state. Each use of a certified batch at the resulting terminal still costs only two extra positions, so repeated independent batches amortize that setup. The [neutral strip theorem](neutral-matching-batches-on-a-passing-strip-of-unbounded-genus.md) gives the relative group isomorphisms and recovers the inserted batch data.

## Reducing to a one-vertex matching with a spare site

For any terminal permutation \(z\), switching \(z\mapsto z(i\,j)\) splits or merges a cycle in each of \(z,t^{-1}z\). If the sum of their cycle counts is unchanged, precisely one splits and the other merges, so the switch is neutral. A singleton batch automatically has planar sides, since a rotation with just one band is planar on each component. For a matching \(x\), give the old pair \((a,c)\) an edge between its two \(\delta\)-vertices. This graph is connected, because \(x,\delta\) generate a group containing \(t\). Delete a spanning tree of its nonloop edges by switching at the ends of each such pair. The switch turns the two ends into fixed sites and merges the two vertices. Choosing edge pairs from a tree keeps the endpoints on distinct vertices until their switch. This produces a matching with one \(\delta\)-vertex and at least one vacant (fixed) site under the stated hypothesis.

Read its nontrivial matching pairs as chords in the fixed cyclic order \(t\). Their binary interlacement matrix \(A\) has a 1 for each pair of chords whose endpoints alternate. Here
\[
                          \dim\ker A=c(t^{-1}x)-1.
\]
Indeed, for values \(z_e\) on the chords, let successive differences of a cyclic site potential \(P_i\) be \(z_e\) at both ends of chord \(e\), and zero at vacancies. This defines \(P\) up to a common constant. For chord \((a,b)\), its row of \(Az\) vanishes exactly when the differences strictly between \(a,b\) sum to zero. That is \(P_a=P_{b-1}\); equality of the two endpoint differences also gives \(P_b=P_{a-1}\). At a vacancy \(P_i=P_{i-1}\). These equations say that \(P\) is constant on \(t^{-1}x\)-cycles. Conversely such a \(P\) has equal differences at the two endpoints of every chord, proving the formula. The reduced chord matrix is nonsingular.

## Two switches move an endpoint

Suppose \(x\) pairs \(a,c\) and the destination \(b\) is vacant. Replacing \((a,c)\) by \((b,c)\) is exactly right multiplication by \((a,b)(a,c)\). The first switch merges the two \(x\)-cycles and splits the unique \(\delta\)-cycle. If the new chord matrix is nonsingular, the target again has one \(\delta\)-cycle and the same number of \(x\)-cycles as the source. Consequently the second switch is neutral too. Moving an endpoint into a neighbouring vacancy preserves active cyclic order, so one can move a vacancy to any prescribed gap one site at a time.

A second allowed move takes an endpoint of chord \(e\) immediately after the first end of another chord \(f\) to immediately before the second end of \(f\). The inverse move and the directions with reversed cyclic order are also allowed. The endpoint stays on the same open arc cut off by \(f\). For every third chord its crossing with \(e\) toggles exactly when it crosses \(f\). The new matrix is obtained by adding the row and the column of \(f\) to the row and the column of \(e\), respectively. This simultaneous basis operation preserves rank. Supply a vacancy at the destination gap and perform the two switches.

## Isolating all handles

In any nonempty nonsingular chord matrix choose a crossing pair with endpoints in order
\[
             \alpha_1\ I_1\ \beta_1\ I_2\ \alpha_2\ I_3\ \beta_2\ I_4.
\]
Slide the last endpoint of \(I_1\) past \(\beta\) into \(I_4\) until \(I_1\) is empty. Slide the first endpoint of \(I_2\) past \(\beta\) into \(I_3\) until \(I_2\) is empty. Finally slide the first endpoint of \(I_3\) past \(\alpha\) into \(I_4\) until \(I_3\) is empty. The four chosen endpoints now form an isolated consecutive crossing block. Its matrix is a nonsingular two-by-two block, so the remaining chords also have nonsingular matrix.

Keep previously isolated blocks in a single consecutive interval. Choose the next crossing pair in linear order on the complementary arc, so the old interval lies in \(I_4\) and remains intact during the three clearings. The new four-end block can pass any adjacent unrelated endpoint: move that endpoint directly from one side of the block to the other with a vacancy. It passes both ends of each isolated chord, preserving all interlacements. This puts the new block beside the old interval. Induct until the active cyclic word consists entirely of disjoint consecutive crossing blocks, ignoring vacancies.

The resulting matching is the disjoint union of two noncrossing submatchings \(x_-,x_+\), by taking one chord per block on each side. In the three-terminal strip \(x_-,x,x_+\) the outside interfaces \((1,t,x_\pm)\) have trivial filled groups by noncrossing. Each nontrivial \(x\)-arrow occurs unchanged in one of those two caps and is identified by its native comparison digon. A fixed \(x\)-arrow already has a singleton return. Thus the strip passes. Follow the neutral switches in reverse from its central terminal to the target state, then back along their inverses. The resulting strip passes and contains the prescribed target. The [direct path verifier](verify_arbitrary_matching_strip_access.py) performs the actual switches, checking both cycle counts after every one, on three target states.
