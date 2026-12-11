# Permanent access to both sides of a portal and renewal after every batch

In a paired register, append one batch of natural labels, with arbitrary placements of its outer ends. Each gap just after one of its outer ends is accessible from a *single* positive disk region at cost at most three in the resulting diagram. This is a statement about the updated disk chords. It holds after arbitrarily many earlier batches and gives a choice of outer placements at every stage with a uniform linear total cost. The accessible gaps in this result follow the most recently installed labels. Controlling gaps of many different ages would give a larger stock.

## Both sides of every old site

Use the two physical disk rotations and the lane cost of the [paired portal](paired-registers-with-a-planar-portal-model-for-the-second-cut.md). For natural label \(i\), let \(p\) denote its predecessor in the *current* natural order, putting \(b_p=0\) for the first label. Let \(C_i\) be the region of the positive disk incident to the interval between \(b_p\) and \(b_i\). Write \(O^-_i,O^+_i\) for the positive regions incident to the gaps immediately before and after \(a_i\) in outer order, using the boundary of the outer block at its ends. Disk-region vertices can coincide. Whatever the green diagram, there are two directed descriptions of undirected paths
\[
                   C_i\longrightarrow O^+_i,\qquad
                   C_i\longrightarrow O^-_i
\]
of weight three each, or less after pruning.

For the first, leave by the outermost lane just before positive \(b_i\). The physical rotation reverses lane order, so this arrives immediately after negative \(b_i\), hence immediately before negative \(a_i\). That extreme lane of \(a_i\) leads to the gap immediately after positive \(a_i\). For the second, leave just after positive \(b_p\), arriving just before negative \(b_p\), hence just after negative \(a_i\). This time the active lane ends immediately before positive \(a_i\). The consecutive negative order is \(b_i,a_i,b_p\), including the cyclic turn to band zero when \(i\) is first. The two steps have weights one and two. Later green strands can divide the interior of either band arbitrarily many times. There is always an extreme lane on each specified side.

In particular one may form a smaller graph on the **actual** positive disk regions with weight-three edges from \(C_i\) to each \(O_i^\pm\). Any connected subtree lifts to old lanes of weight at most the sum of its edge weights. This also joins consecutive outer gaps for weight at most six per step. The chronological regions \(C_i\) need not all coincide.

## An arbitrary number of batches

Start from the reverse seed on \(h\ge1\) sites of cost \(3h\). Fix positive batch sizes \(k_1,\ldots,k_t\) and append each batch after the last natural label. Use only old lanes in its routing tree. The first batch may use any of the \(h+1\) outer gaps. For \(j\ge2\), it may use any of the \(k_{j-1}\) distinct gaps immediately following a label of the preceding batch, with repetition. If \(s_j\) gaps are occupied, the required tree weight is at most
\[
                     w_1\le s_1,\qquad w_j\le 1+3s_j\quad(j\ge2).
\]

Indeed, all the positive neutral feet of the previous batch are consecutive at the end of the chronological block. Their bands have no green strands, since the installation used only old lanes and fresh *active* bands. A disk chord ends at a strand, so the intervals before, between, and after this string of neutral feet belong to a single positive region \(U\). Thus \(C_i=U\) for each of its fresh labels. The positive gap just after the last neutral foot belongs to \(U\) as well. Its last lane leads to the negative append gap just before that foot in the opposite rotation. From \(U\), use the permanent paths to the \(s_j\) occupied outer gaps. The union connects all terminals and costs at most \(1+3s_j\). Repeated terminals in a single region require no further lane. Prune to a tree. The first bound is the separate neutral-star argument for the reverse seed. In fact, at later stages both sides of each fresh outer site are accessible, so that the union of the distinct adjacent gaps can replace the one-sided set. [Batch installation and reverse seed](batched-portal-insertions-along-a-shared-tree.md)

Writing \(H=h+\sum k_j\), the resulting group of diagrams has at least
\[
 M=\binom{h+k_1}{k_1}\prod_{j=2}^t\binom{k_{j-1}+k_j-1}{k_j}
\]
distinct registered permutations and gives at least \(M/(6144L^4)\) unmarked sphere triangulations of size at most
\[
 L=8\left[6H+1+3h+2s_1+4k_1
                 +\sum_{j=2}^t(2+6s_j+4k_j)\right]
\]
when \(s_j\) are uniform *upper bounds* over the counted stock, for instance \(s_j=k_j\). For exact occupied-gap counts replace the binomial factor at that stage by \(\binom{g_j}{s_j}\binom{k_j-1}{s_j-1}\), with \(g_1=h+1\), \(g_j=k_{j-1}\) thereafter. Each weak distribution can be realized by a noncrossing active matching on the routing disk. Peeling off the known consecutive natural labels recovers the distribution from the final permutation at every stage. Each new batch pays at most \(2w_j+4k_j\) weighted green passages. These estimates have no stage-dependent constants. [Native sphere count and unmarking](geometric-normal-generation-for-paired-block-registers.md)

The logarithm of this particular guaranteed count is \(O(H)\), by \(\binom{u+v}{u}\le2^{u+v}\). Even using both adjacent gaps only doubles the number of eligible gaps from the previous batch. The permanent paths also apply to earlier labels whenever their actual \(C_i\) are cheaply connected to the append region. This separates the price of reaching their chronological regions from the bounded price of reaching their outer gaps.

## What the fresh neutral bands reconnect

Suppose a batch installs \(k\) active bands along an old-lane routing disk and omits any one of the \(k+1\) peripheral curves. Temporarily withhold the fresh neutral bands. Cutting along the other \(k\) curves leaves precisely \(k+1\) components. The \(k\) fresh neutral bands give a tree on these components. If their natural terminals lie in a single gap, this tree is a star centred on the component containing all their positive feet. This concerns components and counts of fresh neutral passages. Travel inside one such component can still require older band passages.

To see planarity before the new curves are cut, cut the old genus-\(h\), one-boundary surface along its complete green system. The result is connected and planar, and all the new sites lie on its original boundary circle. Cap only the other boundary circles. This embeds the routing disk inside a disk whose outer boundary meets it at the active terminal intervals. Their cyclic orders agree up to reversal: disjoint arcs in the intervening regions cannot interchange the positions. More explicitly, the segments of the routing disk's boundary between consecutive contacts are pairwise disjoint arcs in the capped disk. Two nonadjacent ones cannot have alternating endpoints on the outer circle. A noncrossing simple polygon through all boundary contacts visits them in their boundary order, since a diagonal between nonconsecutive contacts separates the remaining vertices into two nonempty sets. The cases with two contacts have the same conclusion. A compatible noncrossing active matching thus attaches the new orientable bands outside that circle without adding genus. A planar connected surface splits into \(k+1\) components upon cutting any \(k\) disjoint interior two-sided circles, even if some are parallel.

The full cut with neutrals put back is connected. Indeed the old and new green words together normally generate the free group of rank \(h+k\), so their \(h+k\) actual curves have independent binary homology classes in the one-boundary surface. A separating union of such disjoint curves would give a nonempty vanishing binary sum of their classes, by taking a union of complementary regions. Thus the \(k\) neutral attachments connect \(k+1\) components and form a tree. In the single-gap case their positive feet are consecutive and free of strands, hence lie in the very same positive region. All edges are incident to its component. More generally, if the fresh natural sites occupy \(d\) gaps, the neutral tree has a vertex cover of size at most \(d\) and hence diameter at most \(2d\).

The independent checker reads the extreme lanes in the two ordered disk chord tables, removes the new neutral bands, reconstructs the components, and checks the star in the single-gap cases. It also reads back the weak distribution and verifies the old-lane connecting paths over eight successive batches. Run from the repository root with `python3 -B worklogs/verify_permanent_portal_lanes.py`. [Checker](verify_permanent_portal_lanes.py)
