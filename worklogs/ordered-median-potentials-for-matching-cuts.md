# Simultaneous median updates for matching cuts

In the [sorted-natural cut game](alternation-and-gap-renewal-in-the-matching-cut-game.md), all the auxiliary cut minima at a given write can be realized by one placement on an ordered line. The same placement exhibits the majority discount simultaneously at every remaining query. There is also an interval-tree version with an exact account of which scales can gain boundary edges.

## One placement for all the auxiliary cuts

Write \(p\) for the current outer pivot and \(q\ne p\) for a future query. Use the switchable-train convention: for the \(q\)-test all current natural sites have the same bit as \(p\), which is zero if \(p<q\). At the current \(p\)-test use the ordinary demands of the game. As the test rank increases, the required-zero sets increase and the required-one sets decrease, including at \(p\). In particular the tests use the same augmented graph, and the new pair edge costs zero in every auxiliary test.

On a chain of such terminal problems the inclusion-smallest optimal zero shores form a nested chain. Indeed, for a lower and a higher test the intersection and union of their optimal shores are feasible for the lower and higher test, respectively. Submodularity makes both optimal, giving the nesting for the smallest choices. One may prescribe **any** current optimal shore \(S_p\): intersect each smaller-rank member with \(S_p\) and take the union of each larger-rank member with \(S_p\). The same argument preserves all optima. A vertex enters these nested shores at one level, giving the claimed ordered placement.

At every \(q\ne p\) both selected vertices \(u,v\) have the bit of \(p\). Record the endpoints of each of the \(k\) edges crossing the actual cut in two lists, one for each actual side, with multiplicity. After the split, place each of the two hubs at a median of its list together with one copy of \(v\). This optimizes its updated incident cost simultaneously at every threshold. In fact the bit chosen by a median is a majority of the \(k+1\) bits. Ties at a threshold have equal cost. An even list permits either consistent middle choice.

Let \(b_p(q)\) count the actual crossing edges whose endpoint on the opposing actual side has \(q\)-bit opposite to that of \(p\); the other actual side is uniformly the bit of \(p\) by nesting. The two new hubs with their spoke to \(v\) replace the former cost \(b_p(q)\) with \(\min(b_p(q),k+1-b_p(q))\). Thus the **same** new placement saves
\[
                    D_p(q)=(2b_p(q)-k-1)_+
\]
at all future thresholds. Reoptimizing the old vertices can reduce their costs further. Along each side away from \(p\), \(b_p(q)\) is a nonincreasing tail count of the corresponding ordered endpoint list. The discount is supported between the two medians and the pivot.

For any nonnegative fixed weights \(w_q\) on the original queries, let \(\Phi\) denote the weighted sum of the auxiliary capacities on the live queries in the convention of the last pivot. Removing the current query pays at least \(w_p(k-3)\): to turn its old auxiliary test into an actual test one can change the whole remaining train to one at cost two, release the selected sites, and add the pair edge at cost one. Updating the train convention for all other queries can increase \(\Phi\) by at most twice the weight of still-live queries strictly between the old pivot and \(p\). Hence for an entire play, starting its convention at the first pivot for all other queries,
\[
 \sum_j w_{p_j}(c_j-3)
 +\sum_j\sum_{q\text{ live after }j}w_q D_{p_j}(q)
 \ \le\ 3\sum_q w_q+
    2\sum_{j\ge2}\sum_{\substack{q\text{ live after }j\\
                     q\text{ strictly between }p_{j-1},p_j}} w_q.
\]
The initial path costs at most three at every threshold. This inequality retains every subsequent majority discount with its sign and weight.

## Ordered interval hierarchies

A second choice uses a fixed rooted ordered interval tree on the outer ranks, with a definite inorder position for each internal node. For example, take a full binary interval tree and place each internal node at the gap splitting its two child intervals. Bank ranks occupy leaves; endpoint sentinels can be placed at extra extreme leaves. Give each edge of the hierarchy any positive length. A placement of graph vertices on the tree determines ordinary binary cuts by inorder position. At an actual write place the remaining natural train and the two selected vertices at its leaf and give equality side one; this is an available, possibly nonminimal, play. Repositioning the train between writes changes the tree energy by at most twice its tree distance moved, since the train has only two external incidences. Here the energy sums the tree distances of endpoints of graph edges.

For an actual cut on this placement, choose the two new hubs as tree medians of their respective side endpoints, each with the extra copy of \(v\). A tree median minimizes weighted distance by choosing a majority bit for *each* tree-edge split simultaneously. This follows by walking across an edge when more than half the multiset lies beyond it. At a minimizer all outgoing components contain at most half, and every edge strictly separating a majority from the minimizer would give an outgoing component containing that majority.

Consider the subtree interval \(I\) at one hierarchy edge. If it excludes the pivot, all its nodes lie on one side of the actual inorder cut. Assigning both new hubs outside \(I\) would preserve the contribution from the actual crossing edges, so optimizing can only decrease it. If \(I\) contains the pivot, classify the actual crossing pairs, writing first their left end and then their right end. Let \(a,b,c,d\) respectively be the multiplicities with both endpoints outside \(I\), only the left inside, only the right inside, and both inside. Before the move this tree edge charges \(b+c\) on those pairs. The two medians and their spokes to \(v\) now charge
\[
                 \min(b+d+1,a+c)+\min(c+d+1,a+b).
\]
Subtracting the old charge gives, before multiplying by the hierarchy edge length,
\[
    \Delta_I\le
        \min\{2a,\ 2(d+1),\ a+d+1-|b-c|\}.
\]
Thus positive growth is confined to the pivot's ancestor path. A scale with many crossing edges having just one endpoint inside can lose energy if their left and right counts are unbalanced. The formula is an exact local potential estimate. Controlling its aggregate strongly enough to improve the uniform square-root sweep cost remains open.

## Increasing guards in a reversed pair of blocks

Use the [sparse chronology clocks](chronology-in-the-kernel-of-a-sphere-matching.md). The natural bank is \(A\) followed by \(B\), and the outer bank is \(B\) followed by \(A\); both internal orders increase. Write the \(m\) guards in \(B\) in increasing order, distributing the \(r\) members of \(A\) into their prescribed time bins. Within each bin their chronology is free. The sum of the costs of minimum guard cuts obeys
\[
                    \sum_{j\in B} c_j
                  \ \le\ m+\sum_{i\in A\text{ before last guard}}(c_i+2).
\]
The \(A\)-writes themselves may use any legal cuts including nonminimal ones.

For a future guard keep all live natural \(A\)-sites zero, all live outer \(A\)-sites one, all live \(B\)-sites on either bank one, and the ordinary sentinel bits. Initially these assignments need just one crossing on the original path. Immediately after a minimum guard cut, the new bridge gives the same test at capacity one: subsequent guards have the same demands on every other live site. Keep the test through each intervening \(A\)-write. Its augmented pair edge crosses the test once. Among the \(c_i\) actual crossing edges of this augmented graph let \(a,b\) count those with both ends test-zero and both ends test-one, respectively. Assigning both new hubs test-one adds \(2a\) to the augmented test, while assigning both zero adds \(2b+2\), including the two new spokes from the retiring outer site. Thus the increase from before augmentation is at most \(1+2\min(a,b+1)\le c_i+2\). At the next guard the selected pair is already test-one on both ends. The maintained test bounds its minimum, and its actual cut supplies a fresh bridge. Summing proves the inequality.

During an \(A\)-only phase, every other \(A\)-threshold has a nonincreasing optimal auxiliary capacity. Use the ordinary \(A\)-threshold on both copies of \(A\), putting the remaining natural guards one and the outer guards zero. The current pair has equal bits in each future test, and the entire chain of tests, including the current optimum, has nested demands. The ordered-median proof applies with no train flip, even for an arbitrary order of the \(A\)-writes, provided these writes use minimum cuts. At a guard the two copies of every live \(A\)-rank are instead forced onto opposite sides. This transverse change is the remaining source of growth in the \(A\)-threshold profile.

The [checker](verify_matching_gap_renewal.py) verifies that the median shores are nested on every future threshold, along with their exact capacities, for all permutations through five pairs. It also checks both sides of each guard-potential update for all 243 assignments of five sites to the bins of two guards.
