# Exact free ranks for a chain of permutation colours

Let (k\ge2), let (w=2a+1\ge3), and choose (w-2) arbitrary permutations of (k) numbered sheets. The construction gives a marked compact orientable donor with connected boundary, (O(kw)) tetrahedra and an explicit free fundamental group. It retains the whole list of permutations. Write the list in order between (P_0=1) and (P_{w-1}=C^{-1}), where (C=(0,1,\dots,k-1)). Let (c(P)) be the number of cycles including fixed points and (o(P,Q)) the number of joint orbits. Its free rank and its boundary genus are both

\[
 b=\sum_{j=1}^{w-2}(k-c(P_j))-
   \sum_{j=0}^{w-2}\left[c(P_{j+1}P_j)-o(P_j,P_{j+1})\right]. \tag{1}
\]

The subtraction counts individually realizable, independent relations. The rank by itself also bounds the entropy of this particular inventory, as shown below. [Native signed-word and simultaneous-turn verifier](verify_free_ranks_of_permutation_colour_chains.py)

## Put the end colours on the exceptional return

Use the [root-free banded-surface product](the-interval-product-donor-for-the-signed-mirror.md) with the [independent chunk half-turns](simultaneous-half-turn-returns-in-ordered-chunks.md). Denote the within-chunk increment by (U). Physical roles occur in the order (r_j=j(a+1)\pmod w), so (r_0=0) and (r_{w-1}=a). At role (r_j) use (B=P_j^{-1}). The recovered mirror matching gives (p=U^a B^{-1}), and the numbered chunk origin then recovers all (P_j). Mark that original chart behind the collars. Its size and the added curve and cap sizes are linear in (kw).

Keep all upper pairing rows, all even lower rows, and one odd lower pin at the fixed role 0 of each chunk. In the odd pin the odd slot is reindexed by (p^{-1}). The even fixed-point return and its odd pin set that letter and the chunk gate to one. Each other even return is the product of the increments in one (B)-cycle. It uses its own set of letters once. These operations, starting with (2kw) free band letters and (k) chunk gates, leave the free group of rank (kw-c(B)). Label a directed edge (i\to P_j i) by the inverse of the increment at ((i,r_j)). In these directions the even lower laws are precisely the monochrome polygons of the respective permutations.

For the [upper gaps](the-upper-gap-words-of-imprimitive-interval-roots.md), the two successive edge letters on a positive alternating step are the inverse increments at (z) and (Spz), and the successor is (pSpz), where (S) is the full numerical cycle on (kw) positions. From role (r_j) the second letter lies at (r_{j+1}). For (j<w-1) its sheet is (P_j i), followed by the sheet (P_{j+1}P_j i). The physical wrap occurs only at (r_{w-1}=a), when the second letter is at sheet (CP_{w-1}i=i), role 0. Its successor is again (i). Thus each exceptional closed gap gives the single last-colour letter, since its role-0 letter is trivial. Exactly one exceptional gap is opened by splitting the exterior numerical gap. Indeed the gap ending the original numerical list corresponds before that split to the (p^{-1}(kw-1)) start, whose role is (a). All (k-1) other exceptional singleton curves are present. The one remaining last-colour letter follows from its monochrome (k)-cycle.

Within each ordinary joint orbit of (P_j,P_{j+1}), omit one upper circuit and attach all the others. Keep the (k-1) exceptional curves. These curves run in distinct actual upper alternating components after the first pairing cuts. They avoid the lower rows, and their total number of traversals is (O(kw)) by the disjoint upper-gap strip description. In the verifier all these representatives are checked in the cut boundary after the initial upper and the selected lower fillings.

## Compute the full group before taking its rank

Temporarily keep all (k) sheet vertices distinct. For a pair (P,Q) put the two directed sets of edges (i\to Pi) and (i\to Qi) on these vertices. Cap each monochrome cycle, and cap the alternating polygons indexed by the cycles of (QP). There is one orientable closed surface per joint orbit. At each sheet the two monochrome and two alternating corners make one circle. Orient the alternating polygons in their forward direction and the monochrome polygons in the reverse direction. The total genus (h(P,Q)) satisfies

\[
 2h(P,Q)=k-c(P)-c(Q)-c(QP)+2o(P,Q).
\]

Remove the interior of the one omitted alternating face in each component. Each resulting surface has one boundary circle and its fundamental group is free of rank twice its genus. Consecutive pairs share exactly the monochrome disks of their common colour in this iterated union. The copies of the (k) sheet vertices have already been identified through these disks. All disks of each single colour are disjoint. The incidence graph has one vertex per punctured surface, one edge per shared disk, and is connected because the final colour is a full cycle. Joining along a spanning tree of disks gives the free product of the surface groups. Each other disk gluing adds one free letter. Finally contract the entire monochrome disk of the last colour. This identifies all sheet vertices and erases all last-colour edges, just as the exceptional returns do, and preserves fundamental group. Thus the resulting one-vertex presentation is exactly the native presentation. With (o_j=o(P_j,P_{j+1})) the free rank is

\[
  2\sum_j h(P_j,P_{j+1})+\sum_{j=1}^{w-2}c(P_j)-\sum_j o_j+1.
\]

Substituting the Euler equations gives (1). Exactly (kw-c(B)-b) further 2-handles were used. Their attaching classes are therefore independent in the abelianization of the group existing before these handles. The same equality between row count and abelian rank drop holds in the earlier upper and lower batches. Each successive curve has nonzero homology class in the donor at the time of attachment, hence is nonseparating on its connected boundary. Starting from the connected boundary of the banded-surface product, boundary stays connected and its genus drops by one at each such filling.

## What the abstract rank already pays for

For fixed (k,w), the number of lists giving rank at most (b) in (1) is at most

\[
                              e^{O(kw)} b! . \tag{2}
\]

To encode a list take the compact maps of the ordinary two-colour pieces with their missing polygons marked. A genus-(h) rooted piece with (t) incidences has at most (e^{O(t)}(2h)!) marked charts by the [primal and dual tree encoding](multicurve-piece-registration-and-the-refined-genus-budget.md). Use constant marks to distinguish the two edge colours, orientations, and the puncture. Choose a root corner and traversal of each such map to enumerate its shared monochrome disks. Put that order on the half-edges of its vertex of the incidence graph. This produces a rooted ribbon graph of excess (b_0), the number of edges outside a spanning tree. Encode a rooted spanning tree, the extra half-edge positions on its contour and the pairing of (2b_0) positions. This costs (e^{O(kw)}(2b_0-1)!!\le e^{O(kw)}b_0!). Mark the two directions of progress through the chain. The connected graph with one marked end fixes all levels. Cyclic origins matching each vertex rotation to its local list of disks have (e^{O(kw)}) total possibilities. Upon joining a pair of disks of perimeter (l) there are at most (2l) cyclic registrations. Their product is again (e^{O(kw)}).

Read the (k) sheets at the known last-colour cycle, from its marked origin, then follow the shared disk identifications through the chain. This recovers all the permutations on the same sheets. The local and graph factorials multiply to at most (b!), by the preceding free-product computation. Summing choices of list lengths, component sizes, genera, and graph excess uses (e^{O(kw)}) further possibilities. This proves (2) uniformly for variable widths. It explains why increasing the number of ordinary two-colour circuits alone does not beat the full-rank factorial charge. A smaller common boundary patch could still discard some of the registrations used in this encoding.
