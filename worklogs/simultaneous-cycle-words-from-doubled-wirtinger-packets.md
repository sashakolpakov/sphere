# Two simultaneous cycle-word tests for one registered permutation

Fix a directed circle of \(n\) slots with successor \(w\). Let \(R\) cycle each block of a noncrossing partition in the induced circular order. Write \([e]\) for the block of \(e\), let \(g\) count the blocks, and take any \(T\) such that \(TRT^{-1}\) is also oriented noncrossing in \(w\). Set
\[
                         L=wR^{-1},\qquad D=T^{-1}L.
\]
A two-plane-chart registration of linear size has an exact residual group with one generator \(z_B\) per block and both of the following families of relators:
\[
 \prod_{e\text{ in a }T\text{-cycle}} z_{[e]},\qquad
 \prod_{e\text{ in a }D\text{-cycle}} z_{[e]}^{-1}.
\]
The products use the displayed permutation's cyclic order. Equivalently the second family consists of positive words from \(L^{-1}T\). A trivial joint presentation gives \(S^3\). For fixed rooted \(w,R\), every successful \(T\) gives an unmarked sphere at exactly \(24n\) tetrahedra, with at most \(576n\) readings per output. Thus every candidate in the [one-family test](two-noncrossing-triple-partitions.md) is available with both sets of words at once, including for unequal degrees.

## The two choices of order in a doubled slot

Use the [alternating polygon construction](alternating-word-presentations-as-two-colour-rectangle-states.md). Besides the root \(o\) and the block names \(z_B\), use two separate tips \(t_{e,+},t_{e,-}\) at each slot. For each \(e\) and sheet \(s=+,-\) install a hexagon and a digon. Their cyclic names are
\[
 (t_{e,s},o,z_{[e]},t_{Te,s},o,z_{[e]}),\qquad (t_{e,s},o).
\]
Positions starting at zero are positive when even and negative when odd. The hexagon expresses conjugacy of successive tips by the block name once the root is one. The digons set each tip to one, so the prescribed polygons together leave precisely the free group on the \(g\) hubs. The other polygon sides supply the two claimed cycle families.

Call the six positions \(b_e,A_e,C_e,c_e,B_e,D_e\), suppressing the sheet when clear. The digon positions are \(p_e,E_e\). In a slot \(e\), put \(j=T^{-1}e\). In the positive sheet the local lists at root, tip and red hub, respectively, are
\[
 (A_e,E_e,B_j),\qquad(c_j,p_e,b_e),\qquad(C_e,D_e).
\]
Reverse each of the three local lists in the negative sheet. At the root concatenate the lists in \(w\)-order, positive sheet before negative at each slot. Each tip has exactly its indicated three occurrences. At a hub concatenate its lists in the induced \(w\)-order of its red slots with positive sheet first, and then reverse the **whole** list. These are the common occurrence rotations for the two monochromatic maps.

To see planarity in red, each slot contributes spokes joining its root and hub, with a path by way of its tip and a pair of parallel root-to-tip edges. The red root ends for one sheet of \(e\) are \(A_e,E_e,B_j\). The direct spoke uses \(A_e\). The two parallel root-to-tip edges use the other two. After removing the parallel edge and suppressing the tip the root and hub orders are opposite on all spokes of each red block. The parallel edges bound a digon by the stated order at the tip. The separate red blocks are noncrossing at the root. This gives the plane red map. In blue the direct spoke uses \(B_j\), and \(A_e,E_e\) give the parallel edges by the tip. The hub at the other end represents the red block of \(j\). The hub's two orders agree since \(T\) transports the red cyclic orders to the blue ones and preserves the order of the two sheets. The blue partition is noncrossing as well. Both maps are connected through the root. The construction uses \(16n\) polygon sides in total.

## Reading the other side of every polygon

At each occurrence order its incoming half-edge immediately before its outgoing half-edge. The prescribed polygons are then entire faces. On the other side, a walk arriving backward along the outgoing side at an occurrence turns to the incoming side of the **next** occurrence there and traverses that side backward. At a hub a positive-to-positive step contributes \(z_B^{-1}\), and a negative-to-negative step contributes \(z_B\). The other two steps stay in one colour. The same rule holds at root and tips, whose letters are already one.

Let \(r=R^{-1}\). From \(D_e^-\), the superscript denoting the negative sheet, the next hub occurrence is \(D_e^+\). Following the three successive backwards sides using the listed rotations gives the successive arriving occurrences
\[
                      D_e^-,\quad B_e^+,\quad c_e^-,\quad D_{Te}^- .
\]
The only hub switch here contributes \(z_{[e]}\). At the second kind of hub seam, \(C_e^+\) is followed in the hub rotation by \(C_{r(e)}^-\). The successive arrivals are
\[
             C_e^+,\quad A_{r(e)}^-,\quad b_{w r(e)}^+,\quad
                                  C_{T^{-1}w r(e)}^+ .
\]
This seam contributes \(z_{[e]}^{-1}\). These are all like-sign consecutive hub occurrences, including at degree one. The rest of the unused faces give empty words after root and tip erasure. This proves the exact presentation by the [two-colour elimination](three-return-families-after-eliminating-any-first-state.md).

## A fixed red template reads the actual permutation

In fact the loss on forgetting **all** markings is only polynomial. Fix \(w,R\) and root the red donor. Its radial graph at a slot \(e\) consists of the two-sheet spokes to the hub \([e]\) and the associated tips \(t_{e,s}\). Neither its rotations nor its root, spoke and tip identifications require \(T\). For instance the root occurrence designated \(B_{T^{-1}e}\) is the red half-edge to the tip of slot \(e\) in its recorded position. The signs of all root, tip and hub occurrences in red coordinates are fixed as well, so the interrupted red corners are fixed.

Use the native [connected port template](perfect-arc-matchings-on-one-plane-map-for-the-sphere-count.md#the-signed-presentation-and-its-native-size) on these marked corners. For clarity the argument for arbitrary cycle lengths is as follows. Let \(\sigma\) be the marked predecessor at vertices, \(P\) the next marked corner along each red face, and \(B\) the analogous blue return in red-to-blue coordinates. The mixed facial successor on ending red ports is \(J=P\sigma B\). Its words take the factors \(x_{[i]}x_{[Bi]}^{-1}\) in orbit order, where square brackets here mean *port vertex*. The native four matchings
\[
                  I,\quad \sigma^{-1},\quad (P\sigma)^{-1},\quad B
\]
have the same group. Indeed the native disk words have factors \(x_{[Bi]} x_{[Ji]}^{-1}\) around these same \(J\)-orbits. Inverting every site generator and shifting the cyclic start gives the first words. Success gives connected port maps in each colour by the incidence rank argument, and the maps are planar. This uses no assumption on the cycle lengths of \(J\).

There are exactly \(s=12n\) red ports. The prescribed polygons contribute \(8n\) positive switches. Additional red-to-blue switches occur precisely at successive negative occurrences at one vertex. The root contributes \(3n\), the hubs contribute \(n\), and the tips contribute none. In particular every successful \(T\) gives a native sphere with \(2s=24n\) tetrahedra.

At the hub \([e]\) use the end mark of the **positive-sheet red spoke** from \(A_e^+\) to \(C_e^+\), known from the fixed red donor. The prescribed hexagon then goes along a single blue edge to the tip \(t_{Te,+}\), where it switches to red. Consequently the vertex containing the \(B\)-image of this mark is the red template's named tip \(t_{Te,+}\). This reads \(T(e)\) for every \(e\) directly from the fourth matching. A native unmarked output has at most \(24\) propagated colourings and two choices of shore. For each, identification with the fixed transitive red template has at most \(s\) choices. Hence for the number \(H(w,R)\) passing the joint group test,
\[
                          S_{24n}\ \ge\ H(w,R)/(576n).
\]
The same counting bound holds for a fixed subset of the successful registrations.

## The test for a full orbit

The vectors of the two relator families sum to opposites. More precisely there is one such row dependence per joint orbit of \(T,L\). Thus full rank on \(g\) columns requires
\[
                 c(T)+c(D)\ \ge\ g+\#\operatorname{Orb}(T,L).
\]
For a full cycle \(T\), this implies \(c(D)\ge g\). Noncrossing of \(R\) gives \(c(L)=n+1-g\), so the transposition triangle inequality gives \(c(D)\le g\). Equality says \(L\) is oriented noncrossing in the circle \(T\). The remaining words have to generate the group normally.

In particular suppose the red blocks are contiguous. In each block take its first slot in the circular block order as anchor, with an arbitrary starting point for a single block. Then \(L\) is the circle of anchors in block order and fixes the other slots. Full-cycle success requires the anchors to occur in this order in \(T\). In that case the cycles of \(L^{-1}T\) are precisely the segments of this \(T\)-circle from one anchor inclusive to its successor anchor exclusive. Their positive words already imply the full \(T\)-word by concatenation. Hence the entire sphere test is the list of \(g\) gap products, each set equal to one, together with the candidate requirement \(TRT^{-1}\) oriented noncrossing in \(w\). Conversely any full circle satisfying that registration condition, the anchor order, and triviality of the gap presentation yields the claimed sphere. The gap words can have different lengths.

## Multiple anchor orbits and extra relation cycles

For contiguous red blocks the same gap equations can be enforced on **several** orbits at once. Write \(a_i\) for the anchor at block \(i\), let \(c\) cycle the blocks in their prescribed order, and let \(\phi\) be the first return of \(T\) to the anchor set. Write \(U_i\) for the positive word read from \(a_i\) inclusive to \(a_{\phi(i)}\) exclusive. Retain also the positive word of every \(T\)-cycle avoiding all anchors. Then the exact presentation on the \(z_B\)'s consists of these avoiding words and the two families of products of \(U_i\)'s around the cycles of \(\phi\) and \(c^{-1}\phi\). Indeed \(L\) changes only anchors. The last step returning to \(a_{\phi(i)}\) under \(T\) returns to \(a_{c^{-1}\phi(i)}\) under \(L^{-1}T\), with the same complete segment of letters before that return. The cycles with no anchor appear identically in both families.

Whenever \(\phi\) is oriented noncrossing in \(c\), the two families on *formal* letters \(u_i\) normally generate their free group. This is the one-vertex surface calculation below with circle \(c\) and rotation \(\phi\). Substituting \(U_i\) for \(u_i\) shows that the corresponding actual relators impose **exactly** \(U_i=1\) for every \(i\). Thus for every such anchor permutation, the complete sphere test is triviality of the positive presentation with the individual \(U_i\) and the independent complete words on the avoiding cycles. In particular cycles free of anchors can carry further relations on hub names at one occurrence per slot. The oriented noncrossing condition on \(TRT^{-1}\) still applies to all slots, including those in the avoiding cycles.

The second family can make a strict difference for arbitrarily large systems. For singleton blocks \(L=w\). Every noncrossing \(T\) gives a sphere. Take one oriented polygon per \(T\)-cycle and an oppositely traversed polygon per \(D\)-cycle and glue their equally named edges in opposite directions. The initial vertices are identified along \(TD=w\), so their common link is one circle. The glued surface is connected with Euler characteristic \(1-n+c(T)+c(D)=2\). Its edge presentation is the joint group. The \(T\)-words by themselves leave a free group of rank \(n-c(T)\). There are Catalan many such rotations. Unbounded entropy per slot would require a larger inventory with repeated block names.

## A weighted pairing that passes both tests

Take \(2p\) contiguous blocks indexed in cyclic order with successor \(c\). Odd blocks have slots \(A_i,B_i\); even blocks have slots \(A_j,C_j,B_j\) in that order. The \(A\)'s are anchors. For each perfect matching \(h\) pairing odd and even indices, construct the full \(T\)-circle by listing the anchors in order and placing all nonanchors of block \(h(i)\) between \(A_i\) and \(A_{c(i)}\). Within this gap list \(B_{h(i)}\) first and then the optional \(C_{h(i)}\). For a matched odd \(i\) and even \(j\) the two gap relations are \(z_i z_j^2=1\) and \(z_j z_i=1\). Their joint group is trivial on that pair. Distinct pairs are independent.

The transported block of \(i\) is the pair \((B_j,A_{c(j)})\), consecutive on \(w\). Transporting the three slots \(A_j,C_j,B_j\) of its mate gives \((B_i,A_{c(i)},C_j)\) in positive circular order. The first two points of this triple are consecutive. Deleting the consecutive pairs and contracting the consecutive two points in each triple leaves one edge between the corresponding odd and even index, in the original circular index order. These local deletions and contractions preserve and reflect noncrossing. Thus the successful inputs in this family are exactly the noncrossing perfect matchings. Every noncrossing perfect matching pairs indices of opposite parity, so the count is exactly \(\operatorname{Cat}_p\). Distinct matchings give distinct \(T\) since \(T(A_i)=B_{h(i)}\). There are \(n=5p\) slots and the fixed red template gives at least \(\operatorname{Cat}_p/(2880p)\) unmarked spheres at \(120p\) tetrahedra. The underlying algebraic pairing pool before the transport test has \(p!\) elements.

The [dart checker](verify_doubled_wirtinger_cycle_rows.py) constructs the monochromatic maps, traverses the reverse polygon sides, checks the exact port count and the two native Euler equalities, compares the fixed red template across all transports and reads every transported slot from its indicated blue return. It tests all 45,415 eligible pairs through six slots. The independent weighted test checks each gap word and compares the noncrossing test on the original index matching with the full transported rotation on all 46,233 bipartite matchings through eight pairs.

    python3 -B worklogs/verify_doubled_wirtinger_cycle_rows.py --max-edges 6 --weighted-pairs 8
