# Cap-band conservation and the large-weight tail

Use the separated original-leaf words of height h, with B=2^h leaves and B increasing chronological runs in the final permutation. All weights below come from the full successor rule on the final word, including outside queries. G(k) retains the edges of positive integer weight at least k. We use the [upper-run census](upper-run-populations-and-owner-transfers.md), [unique surviving owner list](visible-predecessor-far-routing.md), [disjoint cap triples](independent-original-leaf-cuts.md) and [threshold rank-span theorem](owner-cycle-rank-spans.md).

## Inventory on a whole cap band

At a construction node X of height d≥1 put R=2^d. Each cap c_i in its band, in chronological and rank order, is permanently preceded by the last left entry l_i and followed by the first right entry r_i. Its only possible incoming owner gates are c_(i−1) and l_i, and its only outgoing gates are c_(i+1) and r_i, omitting missing end caps. The family has no increasing rank edge across a band boundary and every increasing empty rectangle is adjacent in rank or time. Missing gates have weight zero.

For one c_i the total outgoing weight is at most the total incoming weight plus an absolute constant. At birth its owner list has the paid children supplied by incoming gates and at most two free endpoint children. Subsequently only its near copy survives. At a visit the off-path children remain intact, and an issued off-path child leaves its old owner's list. Only the single selected path child can split. Counting retained and issued children together, its replacement by two nonempty daughters raises this inventory by at most one. Deletions and branches unused for an outgoing paid card only reduce the count. A missed owner acquires no new child. The owner is visited at most twice, since such a visit requires the old cap to be an increasing visible predecessor of the query, and a cap has at most two such successors. Summing over the caps cancels every internal rank-chain weight exactly once on both sides, giving

    sum_i w(c_i,r_i) ≤ sum_i w(l_i,c_i) + O(R).

This prices actual transfers and allows a card to travel through arbitrarily many internal caps.

## A chronological bound on left spokes

Every paid upper episode at c_i with donor l_i lies after c_(i−1) and before l_i, using the beginning of the full word for i=1. Otherwise the larger lower query c_(i−1) after the episode would prevent l_i being its collector. A final increasing chronological run meets at most one such episode within a window, since its ranks cross c_i at most once from below. These chronological windows are disjoint. Their total incidences with final runs are at most B+R: count one per nonempty window and one more per crossed run boundary. Thus

    sum_i w(l_i,c_i) ≤ B+R,
    sum_i [w(l_i,c_i)+w(c_i,r_i)] = O(B+R).

At the root a consecutive-cap window contains only the previous right packet followed by the current left packet. There is at most one upper episode, and the initial left packet before the first cap has none. Every root left spoke has weight at most one. All root spokes together, including the heavier right spokes, carry O(B) total paid weight.

## Actual threshold-cycle increments

Induce G_X(k) on X's full rank interval, with its original global weights. Beyond its two child-induced subgraphs and its cap spine (a forest), the only internal edges are the two sets of cap spokes. Ancestor cap vertices are outside X and each ancestral time edge has its cap as one endpoint. Consequently

    0 ≤ β(G_X(k))−β(G_left(k))−β(G_right(k)) ≤ C min(R,B/k).

Indeed adding the spine first adds no cycles, then every spoke adds at most one. At most 2R spokes exist and O(B/k) have weight at least k. The child cycle spaces are independent. The increment is zero if X contains fewer than k bands, by the minimum-rank witness theorem. X contains exactly 2R−1 bands.

Leaf chains are forests. Summing the actual increments over all nodes gives

    β(G(k)) ≤ C sum over 1≤d≤h with 2^(d+1)−1≥k of min(B, B²/(k 2^d)).

In particular β(G(k))=O(B²/k²) for k≥sqrt(B), by summing the decreasing geometric series from 2^d≥(k+1)/2. Hence

    ∫_[sqrt(B),∞) β(G_{>t}) dt/(1+t) = O(B).

Equivalently, capping each rejected weight of a maximum forest at sqrt(B) loses only O(B) of its total logarithmic cost. This controls the high tail uniformly in the leaf priorities. The estimates still permit order B h² cost at intermediate thresholds; the full subentropy bound sought is o(B h log h).

Root independently checked the owner inventory, cancellation, disjoint chronological windows, exact relative cycle-rank increments and geometric summation. The uniform O(B) high-tail estimate and the remaining intermediate-threshold limitation passed that review.

## External-target forests across one boundary

Write F_X for the graph on X consisting of internal arrows that carry at least one pending target above max X. It has outdegree at most one: after an internal recipient has popped the source from the paths to targets above X, the same source cannot issue another internal arrow with such targets. The time orientation is acyclic. In fact F_left ∪ F_right ∪ F_X is still a forest, for each single construction node X. Inside a child the parent's external-arrow condition implies the child's. Among new cross arrows, only a left entry l_i can acquire a second outgoing arrow, namely l_i→c_i. This cap is its immediate chronological successor. All targets of any later arrow from l_i have rank below c_i, and the only ranks strictly between max(left) and c_i are the earlier caps of X, already queried. Therefore its later child-internal arrows carry no target above max(left). Right-child entries have no cross arrow directed to a cap, while the caps themselves use just the F_X arrows. The whole directed union thus has outdegree at most one and is a forest.

This one-step compatibility does not immediately iterate. A backup rank edge of l_i can carry targets inside left but above the maximum of a smaller descendant. A deeper external forest can use that edge despite the parent's cross arrow. Distinct thresholds on number or weight of external targets only pass to subgraphs of this same one-step forest.

Root independently reviewed the two-scale forest union. The left spoke source is the only potential conflict and its later targets all lie below the spent cap inside the left child.

## Internal weight and age of a right spoke

For X of height d call the age of a first-right original entry q the difference between d and the first height j where its original predecessor gap was cut. Exclude a first-ever entry of an original leaf from this definition. At a new optional cut in the right child (age zero), q−1 is last(D_(i−1)) and q is first(D_i). In the X projection only L_i and c_i lie between their times, and all of these entries are below q. A paid population with collector c_i must have an upper pivot after q−1: that rank exceeds c_i and would otherwise block collection. Thus such a pivot can only be outside X above its maximum. Every pending target in the paid population is even larger. In particular the actual restricted internal weight w_X(c_i,q) is zero. Outside high-target transfers themselves need not vanish.

The exact distribution over the R=2^d right packet starts is R/2^(s+1) at each age s=0,...,d−1, and one additional initial original-leaf entry. To see this follow an original gap cut at j=d−s. If its leaf is on the right at j, its upper endpoint becomes a first-right entry there. If on the left, the upper endpoint starts its new left packet and hence a new parent run. Its exposed beginning persists at every subsequent left step until a right step uses the entry permanently in a cap triple. Thus the relevant leaves in X.right have a prescribed run of s left-side spatial bits at j,...,d−1. There are R/2^(s+1) such leaves, each with exactly one gap assigned level j. The extra first-ever entry in an X right packet can only be the leftmost leaf of X.right, which has had no earlier right step at which that first entry bound to a cap. This counts original gap events even though the literal descent between two current packets can have different endpoints from that original gap.

The deterministic age distribution cannot price individual inherited internal weights. Use the [fixed-tree heavy-cycle construction](balanced-leaf-priority-entropy.md) at its rightmost height-j node P, j≥4, with m=2^(j−1) leaves on either side. In its one-based packet indices put q=first(L_3). Its rank predecessor is last(L_2), and this original gap in P.left is cut at level j. In X=P.parent the node P is the right child, so q is an age-one right-packet start. Write c for the X cap immediately before q. The whole subword between q−1 and q in P consists of P's second cap and its increasing right packet D_2; every one of these ranks exceeds q.

D_2 contains at least m/4−1 complete level-one leaf pairs of P.right with their left-subtree-root gap cut at level j+1, as proved in that construction. For each pair take the first point y after the root gap of its left leaf. Its preceding point T is present in D_2, y has not been queried and no later point of D_2 lies below y. The level-(j+1) gap cuts in successive complete pairs insert X-low separators between their T's, yielding distinct paid populations. After such a T until q all P pivots are upper, the latest X cap c is larger than the other X-level low insertions, and higher ancestors of the rightmost X insert only ranks below X. Thus c is the largest lower collector after this episode. We have w_X(c,q)≥m/4−1 already at age one. On the j=5 instance the exact paid-run census gives 8 internal children (guaranteed at least 3), with time donor rank 5314 and rank donor 5373 in the active projection.

This does not concern the frequency of such an input under random balanced heap orders or establish that this additional spoke creates an independent cycle. It rules out a deterministic price f(age) times a fixed power of log h for all internal right spokes.

Root independently checked the new-cut collector argument and the exact
age count using original leaf-gap labels and the left/right spatial
bits. It also checked the age-one construction against the previously
audited D_2 witness families: the next-level low cuts separate their
upper episodes, the latest X cap is the largest subsequent lower query,
and all selected targets remain internal to X. This review establishes
the stated structural obstruction, not an average cycle-density bound.

## External cards pass through a cap

Fix one cap c_i of X. For a gate e write w_out(e;X) for its number of paid b children carrying at least one pending target above max X. At the cap's birth the rank donor c_(i−1), if present, cannot contribute such a child. Its immediate chronological successor r_(i−1) has already clipped every target surviving on that old owner to below r_(i−1)≤max X. Thus every external-support child on the newborn list is supplied by the left time spoke l_i→c_i, apart from at most two free endpoint children. The paid children on that left spoke and their copies in the new inventory have the same target subsets.

The next query is r_i. Its path uses c_i (the just-born smaller frame) and selects one child on that owner's list. A different child with an external target is on the higher off-path side, because its target directions form an ordered rank interval and r_i≤max X. This entire child passes unchanged on the far bank from c_i to r_i. It is a paid transfer: the query and those targets diverge at c_i, and the complete-successor policy bypasses that old owner with the actual higher siblings. Conversely an external-support transfer from c_i at r_i is one of these pre-existing children or the bounded path-child fringe. Only the selected child can be cut, with at most two daughters. There is no intervening write. The ordered target intervals make the external-support children a suffix, with at most one child also carrying internal targets.

It follows that the lists counted by w_out(l_i→c_i;X) and w_out(c_i→r_i;X) correspond in order as the SAME intact card lineages except for O(1) free-end or path-child exceptions. In particular the difference of these two actual counts is O(1) for each cap individually. This is stronger than telescoping the whole cap chain when restricted to these targets; it does not assign zero cost to the two traversals or remove a crossing cycle. An external through-passage can meet an unrelated heavy internal rank transfer at that cap.

Root independently checked the clipping of the previous cap's remaining
targets, the lack of any query between c_i and r_i, and the ordered
off-path transfer of the external suffix. Only the bounded free and
selected-path children can fail the unchanged-lineage correspondence.
This validates the local flux statement, without a geometric saving
or a cancellation of threshold cycles.

## Applying the material two-sweep trade at disjoint cap triples

Start with the actual full-successor materialization using individual, coherently ordered radial peels for the two spokes. In the birth list at c_i the incoming contribution from l_i is one spatial block. Among it take the external-support suffix, restricting to off-path intact children at the next r_i visit; omit the bounded selected or fresh fringe if necessary. The ordered clipping at r_i leaves a consecutive portion, with all internal adjacent pairs of cards unaffected. For a length-D such portion the two actual successive transfer gates are l_i→c_i and c_i→r_i. The same cards occur consecutively in both peel sweeps.

The physical middle pages V c_i b of its interior cards have no ordinary use between the two peels. The only subsequent ordinary route before the second peel is precisely the write of r_i. At c_i this follows the entrance and the single selected path child, outside the off-path portion. Neither its entrance nor exit cuts an internal gap between consecutive cards of this portion. Nor does it pass through the spent donor l_i: c_i, newer and strictly between l_i and r_i in rank, blocks l_i as a visible predecessor. Thus each internal V c_i l_i inter-card face left by the first sweep survives on this same circular sector at c_i. The second ordered sweep isolates the same intervening sector on V c_i r_i. Taking the peels in their consecutive native orders gives the two physical inter-column pairings of the [relative two-sweep theorem](consecutive-successor-bypass-blocks.md#the-relative-two-sweep-trade). All remaining lateral face maps are deferred exactly as there; later uses of outer V r_i b pages can be arbitrary.

Replace the 4D cells by the 2D+2 edge-join cells. The net card cells now run directly from l_i to r_i over one actual new edge, and just two end cells also involve the retained cap c_i. If the selected fringe splits the intact portion into two portions, do this for each. The bounded exceptional cards stay in the ordinary material chart. Cap triples are vertex-disjoint in this word, so raw peel cells selected for different such trades are disjoint. Shared exterior faces, where present, retain their literal boundary maps. The old query return, target pages and readout remain present outside these parameter replacements.

This gives an actual reduction for the external material in the raw all-peel archive. It does not price every new l_i–r_i edge by a whole-owner merger: the hybrid inverse and its physical bank proof would require separate verification on any altered gate graph. In particular the relative operation alone does not prove a smaller full logarithmic cost.

## Transferring the pure external suffix online at constant cost

Here is a separate policy for the actual lookup, before building individual peel tetrahedra. Apply it at any or all disjoint cap triples, using normal child peels on other gates. At c_i consider its requested far donor occurrence of l_i. In its live far-child list the children with every target above max X form a suffix. Any one straddling child is handled individually. Use ordinary radial peels to transfer just the preceding children onto c_i. Leave the actual V c_i l_i page and the intact far l_i occurrence as the parent of the pure external suffix. Skip this operation if the suffix is empty. Its list has no payload besides these children. The old owner name has not been merged.

Both ends of a linear segment of active child pages are available for a peel. In the cyclic link of the actual middle radial the parent page separates the last and first active child in the rooted plane order. The unspent subtrees lie in boundary rank order, and peeling the next adjacent child at either end leaves all other active pages on one of the two radial daughters. Choosing the lower end, with either physical orientation, therefore exposes the desired prefix. This is the same two-page construction as the [adjacent radial peel](radial_branch_transfer.py); inactive sectors on the chosen side do not change the order of active pages. A whole retained wrapper at the next peel is also a legal child: the move uses its one actual incoming page and transports its entire subtree, without using the true b name. The four vertices there are V and the three distinct owner names of the cap triple.

At the immediate next query r_i, no ordinarily accessed target path enters this wrapper since r_i belongs to X. The native return and its actual fan length are unchanged. The retained wrapper is now one far off-path child of c_i, with every target above r_i. Other off-path children can be peeled in their usual order. A single radial peel at c_i with this child creates an actual V r_i l_i page and promotes the whole wrapper. The [two-cell spent-owner merge](spent-owner-far-frame-merges.md) at that page now identifies the given r_i and far-l_i directions, directly attaching all its individual children to the fresh r_i. All ordinary tree routes then have the same logical owner word as full successor routing. The other occurrences of the old owner retain their radial directions. Between the two writes the extra wrapper was used only by targets above max X and the only intervening return queried r_i. Each pair of owners merged by this policy is the two original leaf endpoints of a different cap triple. Their disjointness makes every required true merger legal when the other gates are realized by individual peels.

Thus every intact pure external suffix costs just one wrapper peel and one spent-owner merger, independently of its width, in place of two full sweeps of that suffix. Native free ends and the possible straddling child cost O(1) per cap. The operation preserves the marked native station edges and centre incidence; it does not require the two merged leaf owners to remain different true vertices. Quantitatively, if all remaining gates use individual peels, the total size bound is O(n+Λ) plus twice the sum of all rank-arrow weights and the two sets of time-spoke weights counting children with at least one target in their own cap interval X. This expression still needs a subentropy estimate or compatible further compression; in particular arbitrary whole-owner mergers on top of the disjoint leaf pairs may encounter an already identified pair.

The [native replay](verify_external_cap_wrapper.py) uses the standardized subword (3,5,0,7,1,9,2,4,6,8,10) of a height-three separated leaf word. At 2,4,6 it transfers one internal child and keeps two external children behind the actual old owner. It tests both peels, the subsequent whole-owner merge, every remaining material route, standard fan lengths through completion, native pair readout and sphere recognition. The resulting 516 tetrahedra include 82 ordinary fan sectors. This fixture tests the new physical wrapper move, not the asymptotic cost of the whole family.

### A compatible geometric forest and fully localized residual widths

In the external-wrapper policy also use the standard whole-owner merger on every occupied cap-band rank successor and every occupied original-leaf rank successor inside an intact designated chunk. The latter entries are successive query times. The extra wrapper merges l_i with r_i. On the leaf vertices both kinds of identifications are edges of the linear chronological word AFTER deleting cap entries: each intact chunk pair stays successive there, and so do l_i,r_i. All these edges form a forest. Cap-rank edges form a disjoint union of paths on cap vertices only. Thus every geometrically requested true-owner merger joins previously distinct classes.

At the partially peeled l_i→c_i no cap owner has been identified with an original-leaf owner. At the wrapper peel on V r_i c_i and V c_i l_i the two leaf classes remain distinct since their scheduled edge has not yet been used and the preceding union is a forest. All three owner tips are distinct there. Accepting a whole cap-rank gate at c_i transports the other old owner's far list and leaves the separately designated l_i far occurrence available. The collision-free leaf-chunk gates never coincide with the two cap spokes. The previous standard far-merger rule preserves every other working radial and all protected station pair readings. This justifies these additional gates without assuming that an arbitrary forest on the residual input can be used.

Let I(e) be the full rank interval of the pre-split child for a designated original-leaf rank gap, and the full rank interval of the cap's own construction node X for a spoke. Write w_I(e) for actual child cards of e supporting an internal target, with one possible straddler counted once. The raw online mesh now satisfies

    N ≤ C(n+Λ) + 2 sum_designated-leaf-gaps w_(I(e))(e)
                 + 2 sum_cap-spokes w_(I(e))(e).

Indeed the cap-rank and intact-chunk rank weights have been transferred wholly at constant cost per gate. Every remaining rank gate has all targets inside its pre-split child: apply the [original split range](localizing-cycle-witnesses-at-a-cap-seam.md#all-targets-not-just-representative-frames-lie-at-the-original-cut-scale). If no upper-time left ancestor exists, this pre-split child has the same maximum rank as the full construction, giving the same conclusion immediately. On each spoke all but the internal-support cards and bounded exceptions were in the constant-cost through-wrapper. This estimate counts genuine raw peels. The input cap and leaf data, temporal order and actual global owner weights are unchanged.

There is a deterministic aggregate estimate for the entire spoke term. At X, an internal witness for l_i→c_i must occur after c_(i−1) and before l_i, and must be an upper pivot inside X. It therefore belongs to the one preceding D_(i−1), with no such witness in the initial window. The number of its sections after all possible ancestor interruptions is at most one plus the number of still uncut original-leaf gaps in that packet. Thus all internal-support left spokes at X carry total at most R+R(h−d). The one-owner list conservation now restricted to cards supporting some y inside X has the same O(1) gain per visit: only a selected child can split, while clipped or emptied internal supports disappear. All internal cap-rank terms again cancel from the sum. Consequently the right spokes' internal-support total obeys the same bound up to O(R). Summing over all heights gives O(B h²) for the complete raw internal-spoke term. Inherited age-one spikes can still occur.

The localized objective is a different completed material upper bound. The raw designated rank-gap term can still be large. The displayed cost by itself does not prove a subentropy mesh, and no further whole-owner mergers have been assumed.

### Independent review of the external policy and compatible forest

Root read the new endpoint-choice branch of the radial peel and the
complete native wrapper checker. It independently replayed the wrapper
to exit zero: one internal child, two retained external children, one
whole-wrapper merge, 82 unchanged ordinary fan sectors and a 516-cell
sphere with the original matching. It also replayed the existing
six-query default far-merger check after the API extension.

The all-size review checked that the external wrapper is absent from
the only next ordinary query path, that the wrapper's three owner tips
are distinct, and that the final merge restores the full-successor
logical words. Root separately checked the leaf-path and cap-chain
forest, the separation of cap and leaf true classes at each wrapper
peel, and the restricted internal inventory telescope. This establishes
the displayed localized raw bound and O(Bh^2) spoke estimate. It does
not authorize arbitrary additional cap-to-leaf mergers: such a merger
could identify the wrapper tips prematurely even if a proposed final
quotient has an appealing graph description.

The full genuine 88-query height-three, seed-4 word was also run with the compatible forest and the original max-X threshold, via verify_external_cap_wrapper.py --full. It completed with 6 whole external-wrapper mergers for 7 external children, 3 cap-rank mergers and 22 intact-chunk mergers, with all 660 ordinary fan sectors unchanged. All target paths, final matching and sphere tests passed at 4,214 tetrahedra. The independently [sharpened packet-start threshold](cap-spoke-cost-as-packet-start-variation.md) uses r_i in place of max X and gives a one-sided residual interval.

### Keeping both banks of an interior radial cut

A single 0→2 at V L between the actual incoming V C L and an interior active child page V L b gives three available outgoing choices at C. The selected b has the new shortcut V C b. Keep BOTH original incoming-page banks instead of pruning one. Their two physical V L daughters retain precisely the child lists on the two complementary arcs of the cyclic link between the two cut pages. Each old off-path triangle stays in its actual arc. The resulting rooted lookup graph replaces the old child L by the two L daughters and the direct b, with every other subtree unchanged. Both L copies have the same true owner even when their lists and incoming physical radials differ.

Assume C and L have distinct true owners and the desired threshold leaves a strictly low, a pivot and a strictly high portion. Use the two-cell whole merge on the LOW V C L page. Only that V L daughter and the chosen V C edge are identified; the high radial stays distinct though its true owner is now C. If the next query r misses that high group, it can move it as one child by the radial peel on V r C and V C L. At this instant C and L are the SAME true owner and their radial edges are different. The common edge used by 0→2 is the actual, valid V C edge, and the two opposite tips r and L are distinct. The old C L loop is a different local edge from the common radial; it causes no folding of the active radial occurrences. The new V r L page retains the chosen high V L edge, and r can now be merged into it by the whole-owner primitive when r's true class is different. Endpoint-only, all-high and all-low cases omit empty bank copies.

The [native interior-cut replay](verify_interior_radial_owner_split.py) checks both actual V L daughters against every old retained child page in an interior split, then audits the whole low merger, the next peel with true middle and child equal, the high merger, all remaining routes, the marked matching and all sphere components. The result has 520 tetrahedra. This is an additional local option; merging low C with L can spend a true-owner identification unavailable under the forest that also contracts intact chunks. The previously established all-cap-spokes-plus-cap-chains strategy already gives a forest omitting only leaf-rank edges, without this interior split.
