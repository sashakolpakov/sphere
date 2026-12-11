# One common cap coordinate per right packet

Let two donor permutations have disjoint alphabets. Partition their temporal sequences into nonempty packets \(L_1,\ldots,L_q\) and \(R_1,\ldots,R_q\), retaining both internal orders. Put all left ranks below \(q\) new cap ranks \(C_1<\cdots<C_q\), followed by all right ranks. Merge in temporal order \(L_i,C_i,R_i\) for \(i=1,\ldots,q\). A single invertible assignment to the caps and right letters cancels every internal cap junction in a right-child rectangle. It works with arbitrary packet lengths and arbitrary orders inside the packets. The [one-shot hierarchy](single_ancestral_cut_family.py) is one application.

## A simultaneous substitution that also prices partial packets

Use any private free basis in each child, and write \(y_x\) for the image of its chronological donor letter. Let \(V_i\) be the chronological product of the left letters in \(L_i\). Take \(q\) independent coordinates \(B_i\) and set \(B_0=1\). Assign the new chronological letters as follows.

| Event | Image |
|---|---|
| Left event \(x\) | \(y_x\) |
| Cap \(C_i\) | \(V_i^{-1}B_{i-1}^{-1}B_i\) |
| Right event \(x\in R_i\) | \(B_i^{-1}y_x B_i\) |

This is a free basis. The left images recover their free factor, the cap images then recover the \(B_i\) in order, and the right images recover the remaining factor by undoing their conjugations.

On the left the inclusive and strict predecessor products \(H_x,G_x\) are unchanged. For a right event in packet \(i\), or an arbitrary right rank threshold at a time inside that packet after the cap, the parent chronological product is precisely the same right-child product followed by \(B_i\). Indeed all of \(L_j C_j\) is included and reads \(B_{j-1}^{-1}B_j\). The selected letters of \(R_j\) multiply to the child subproduct conjugated by \(B_j\). The \(B\)'s therefore telescope for every possible subset selected by the threshold, including an empty right rectangle. In particular
\[
 G'_x=G_x B_i,\qquad H'_x=H_x B_i \quad(x\in R_i).
\]
The two cap endpoints are \(G'_{C_i}=B_{i-1}V_i\) and \(H'_{C_i}=B_i\). Only the full left packet subtotal is needed there.

Write \(Y(S)\) for the chronological product over a subinterval of one child packet. In a subinterval of \(L_i C_i R_i\) containing the cap, let \(A\) be the omitted left prefix and \(D\) the included right prefix. The literal parent subproduct is
\[
                 Y(A)^{-1}B_{i-1}^{-1}Y(D)B_i .
\]
Indeed the included left suffix times \(V_i^{-1}\) is \(Y(A)^{-1}\). If the entire packet survives a later cut, its subtotal is simply \(B_{i-1}^{-1}Y(R_i)B_i\). An interval entirely in \(L_i\) keeps its child word, and one entirely in \(R_i\) acquires the common conjugation by \(B_i\). These identities hold in the free group before measuring any lengths, so a higher-level change of basis can still exploit their cancellations.

Give each donor its own reservoir pair and let \(W_L,W_R,W'\) be the [physical donor inventories](one-use-pairs-in-sparse-portal-merges.md#exact-price-from-the-two-ends-of-one-prefix-per-donor). With \(n_R\) right donors and the independent coordinates above, the exact price is
\[
             W'=W_L+W_R+10n_R+5\sum_{i=1}^q |V_i|+19q-5.
\]
For a right letter the conjugation adds two letters, each charged four, and its two endpoints gain one letter apiece. A cap contributes \(5|V_i|+5+5\mathbf1_{i>1}\) in variable words, as well as nine from the linear base inventory. Thus a merged order of \(n\) donors is realized on \(8(24n+1+W')\) tetrahedra. On iterating the displayed independent charts along a tree, the additive debits sum over the internal nodes, with every \(V_i\) evaluated in the chart actually supplied by its left child. Reusing coordinates across levels must also control the suffixes attached to right events and the prices of the split subintervals.

## A simultaneous merge of any number of children

Take \(s\ge2\) children in increasing spatial rank bands, with \(q\ge1\) nonempty packets in each. Insert a cap band of size \(q\) between each successive pair of children. In temporal round \(i\) visit packets \(1,\ldots,s\) in order, inserting \(C_{j,i}\) immediately after packet \(j\) for \(j<s\). Write \(V_{j,i}\) for the chronological product of that child packet. Set \(B_{1,i}=B_{j,0}=1\) and give every other \(B_{j,i}\) a separate generator. Conjugate each data letter of packet \(j,i\) by \(B_{j,i}\), as \(B_{j,i}^{-1}y B_{j,i}\). Send its following cap letter to
\[
 B_{j,i}^{-1}V_{j,i}^{-1}B_{j,i-1}B_{j+1,i-1}^{-1}B_{j+1,i}.
\]
Writing \(T_{j,i}=B_{j,i-1}^{-1}B_{j,i}\), the whole block consisting of this packet and cap equals \(T_{j,i}^{-1}T_{j+1,i}\). The blocks before child \(k\) in a round telescope to \(T_{k,i}\). Between two visits to child \(k\), the later packets from the earlier round are above every rank threshold in \(k\). Hence its two endpoints are its native \(G,H\) followed by the *single* coordinate \(B_{k,i}\). The endpoints of cap \(C_{j,i}\) are
\[
 B_{j+1,i-1}B_{j,i-1}^{-1}V_{j,i}B_{j,i},
 \qquad B_{j+1,i}.
\]
These also prove invertibility. In chronological order the current packet letters recover the child data after removing their known conjugator, and its following cap recovers the fresh \(B_{j+1,i}\). Equivalently do this with the child donor letters as private bases, then apply the supplied independent basis changes. A whole round, including its uncapped final packet, reads \(B_{s,i-1}^{-1}V_{s,i}B_{s,i}\).

There are \((s-1)q\) caps. For \(n_j\) data in child \(j\) the exact donor inventory is
\[
 W'=\sum_j W_j+10\sum_{j=2}^s n_j+
 5\sum_{i=1}^q\sum_{j=1}^{s-1}|V_{j,i}|+(29s-39)q-10s+15 .
\]
Indeed one cap contributes \(14+5|G_{C_{j,i}}|\) including its linear base cost. Apart from \(V_{j,i}\), that strict endpoint has one letter if \(i>1\), one if \(j>1\), and one more if both hold. The inventory includes all of them along with the ten-letter surcharge at each data event outside the first child.

Put \(N=\sum_jn_j+(s-1)q\) and \(V=\sum_{i,j<s}|V_{j,i}|\). Uniformly in the arity,
\[
 W'\le \sum_j W_j+29N+5V,\qquad
 \#\text{tetrahedra}\le 8\bigl(53N+1+\sum_jW_j+5V\bigr).
\]
Each child letter occurs in at most one charged chronological subtotal and its length enters the donor inventory four times. Thus \(V\le\frac14\sum_j W_j\) also gives an arity-independent estimate from the supplied child inventories alone. The [checker](verify_donor_cap_rectangle_transfer.py) verifies all endpoints and the exact inventory in 146 further merges of up to four children, including unequal profile sizes. Eleven of these use the original two-bank donor assembly and compile the new disk system geometrically. The visitation order of the children is the same in every round.

## The same junctions before the substitution

For increasing packets the [southwest rectangle recurrence](southwest-rectangles-and-the-cost-of-donor-prefixes.md) describes the literal inclusive basis. A strict left query is its old query. At the first cap its predecessor ideal is dominated by the final point of \(L_1\). At cap \(C_i\) with \(i>1\), the maxima are \(C_{i-1}\) and the final point \(b_i\) of \(L_i\). Their common ideal is the left-child rectangle up to the end of \(L_{i-1}\) at inclusive rank \(b_i\). Hence the first cap query has length one and every other cap query has length two plus the length of that rectangle.

At a right temporal cut inside packet \(i\) after its cap, the maxima are exactly the child maxima, together with \(C_i\) if no right point selected since \(C_i\). For an empty child rectangle this gives one letter. Otherwise, if \(C_i\) is visible, let \(w\) be the temporally last child maximum and \(j<i\) its packet. The common ideal of \(w,C_i\) is principal at \(C_j\). All left and cap events through \(w\) are below \(C_j\), and the cap rank excludes the right child. Thus the newly visible cap adds two letters after counting the lifted intersections between adjacent right maxima. Each such intersection is again a right rectangle at the time of its earlier maximum, including that time in its upper temporal bound. This is an exact transfer even when a middle right rectangle is empty.

In word form the visible extension ends in \(H_w H_{C_j}^{-1}H_{C_i}\). The simultaneous assignment above changes this to \(H_w^R B_i\). An intervening lifted right rectangle ending in \(B_j\) similarly cancels against the preceding right maximum once that rectangle is inverted. This accounts for common cap junctions regardless of how frequently the same intersection is requested.

Completing *all* adjacent intersections by principal lower corners would impose a different restriction on any stock with a joint time-and-rank maximum, including this balanced stock. Add a bottom for empty intersections. If every successive pair of lower covers of every point has a principal intersection, each principal ideal is a meet-semilattice by induction. For covers \(u_i,u_j\) in temporal order, their intersection equals the intersection of *all* intermediate cover ideals, by the opposite monotonicity of their ranks. Intersect consecutive principal meets inside the already treated ideal of their common intervening cover. For arbitrary lower points below two covers, first meet one with the meet of the covers and then meet with the other lower point in its cover ideal. The ideal of the original joint maximum, containing every original point, is therefore a finite lattice.

The straight dominance cover edges of this lattice cannot cross. A crossing of \(a\to b,c\to d\) would put both lower endpoints below both upper endpoints, and their upper endpoints' meet would contradict the cover relations. Its plane directed diagram with the top and bottom on its outer face recovers both coordinate orders. In coordinates of height \(x+y\) and horizontal position \(x-y\), a point incomparable with \(v\) lies to the left of a directed bottom-to-top path through \(v\) precisely when its \(x\)-coordinate is smaller. At the equal-height point of the path this follows from \(y\le y_v\) below \(v\) or \(x\ge x_v\) above it. An exterior return edge marks the side. Comparable points are ordered by reachability. Plane maps on \(N\) vertices with simple planar underlying graphs have \(\exp(O(N))\) rooted possibilities, by a spanning-tree and complementary noncrossing-chord encoding. Marking the vertices to keep also costs \(\exp(O(N))\). Thus complete principal padding with \(O(n)\) points cannot retain \(\exp(\Omega(n\log d))\) distinct originals. The cap substitution only targets the specific junctions in the identities above.

The [checker](verify_donor_cap_rectangle_transfer.py) verifies the literal left, cap and right recurrences in 109 increasing-packet merges. It also checks all cap-crossing subintervals, the right and cap endpoints, and the exact physical price under nontrivial child substitutions in 313 merges with arbitrary packets.

## Successive caps throughout the hierarchy

Apply the substitution at every internal node of a binary merge tree. For an event \(t\), list the cap coordinate of each packet in which it lies on the right, from the lowest ancestor to the root. If \(t\) is itself a cap, prepend its own coordinate. Call the resulting positive word \(F(t)\). The next node after a coordinate \(e\) is the nearest strict ancestor whose right child contains the node of \(e\). Thus the next node, or termination, depends only on \(e\). The packet index at that node can still depend on \(t\).

There are linearly many different successive pairs even when a path traverses arbitrarily many levels. Write \(q_v\) for the number of packets on each side at node \(v\). At each event of a subtree paint the last coordinate that event has acquired so far, leaving the events without a coordinate blank. At a merge \(v\), the paint sequence is obtained from the left child's sequence by inserting the \(q_v\) monochromatic blocks \(C_i R_i\). A single insertion adds at most two runs of paint. Consequently the sequence at the right child of \(w\) has at most one plus twice the sum of \(q_v\) along that child's left spine. Overlaying the \(q_w\) right packets adds at most \(q_w-1\) runs. In each resulting run, every painted event supplies the same ordered pair of successive coordinates. The left spines starting at the different right children are disjoint. The total number of runs is therefore at most \(3\sum_v q_v\), including runs with blank paint. In particular all traffic weights on successive pairs are supported on a list of this size.

There is also a planar incidence graph for each fixed upper node \(w\). After deleting the blanks in its right child, the sets of positions of the different paint labels form a noncrossing partition. Inserting a block of a fresh label preserves this property. Draw arcs between successive equal labels above the chronological line and connect the positions of each outer packet below it. Contract the upper and lower trees separately, retaining one incidence edge for each position between its two copies. This gives a planar graph whose simple edges are precisely the observed pairs ending at node \(w\). The multiplicity of each such edge is its number of events.

For each coordinate \(e\) with an upper node, select a preferred next packet \(P(e)\) at that node. Use \(P(e)=0\) at terminal nodes. Put \(u_0=1\) and make the simultaneous substitution \(B_e=u_e u_{P(e)}^{-1}\). This is an invertible triangular change since parent coordinates are strictly higher. In every nonempty \(F(t)\), a matched pair cancels and a mismatch contributes exactly two letters in addition to the initial letter. Indeed, a mismatch leaves two distinct letters of the same node. The initial letter and each later mismatched pair belong to strictly ascending nodes, and the final coordinate is terminal. The same statement applies to any suffix reaching the end. If \(w_{ef}\) is the traffic weight on a successive pair, choosing a largest entry of each nonempty row gives the exact minimum in this class of substitutions,

\[
 D=\sum_{e:\,P(e)\ne0}\left(\sum_f w_{ef}-\max_f w_{ef}\right),
 \qquad \sum_t |F(t)|=\#\{t:F(t)\ne1\}+2D .
\]

For increasing leaves put their chronological prefixes in a private unit basis. Their strict and inclusive endpoint products each cost at most one before the common suffix. At cap \(e=(v,i)\), the inclusive endpoint is \(F(t)\) and the strict endpoint is \(B_{i-1}V_i\) followed by the suffix of \(F(t)\) after its first coordinate. The latter suffix has length at most \(|F(t)|\), and \(|B_{i-1}|\le2\). Write \(V=\sum_{v,i}|V_i|\), evaluating every left packet subtotal in the same final coordinates. With \(n\) total events this gives

\[
 \sum_t(|G_t|+|H_t|)\le4n+4D+V,
 \qquad T\le424n+160D+40V+8
\]

for the number \(T\) of sphere tetrahedra in the single-use realization. The last inequality uses \(y_t=G_t^{-1}H_t\) in the native inventory. The [balanced cut stock](stripped-single-cut-inputs.md) has log cardinality of order \(n\log d\) at depth \(d\). A substock retaining this order and satisfying \(D+V=o(n\log d)\) would suffice. The linear bound on distinct successive pairs controls their support. Establishing the required bound on their traffic weights and the packet subtotals remains open.

The [nested checker](verify_nested_cap_paths.py) compares the compressed counts, the noncrossing property and the geometric price against the flat donor words in 150 hierarchies of arbitrary packet splits through depth five.

### Charging a mismatch to the smaller side of a native cut

In the balanced increasing-packet stock, a source frame \(e=(v,i)\) is born on the consecutive increasing block \(C_i R_i\). Follow its tokens towards the first strict ancestor that takes this subtree on the right. Up to that receiving merge the subtree travels on the left, so those tokens keep the same last frame. Start with one fragment equal to the birth block. Whenever a child is partitioned into packets, intersect each current fragment with these packets and keep its nonempty pieces as the new fragments. Include the partition at the receiving merge, then retire the source. A source without a receiving merge contributes zero to \(D\).

Each live fragment is consecutive and increasing in the current child word. At birth this holds by the cap rank and the increasing right packet. After refinement a surviving fragment lies inside one packet; the merge transports that entire packet without an internal insertion. An inherited descent therefore never cuts the interior of a live fragment. Every interior cut must instead be the assigned gap between the second and third original data entries of one native four-entry leaf. At the instant of the cut both entries carry the same last frame. A native gap is assigned at only one merge, so over the whole hierarchy it can cut a fragment of at most one source. Both the mass of a fragment and its smaller-side charge count all its tokens, including any old caps.

Use temporal order to resolve several simultaneous cuts in one fragment. For resulting consecutive pieces of masses \(s_1,\ldots,s_k\), first split off \(s_1\), then \(s_2\) from the remaining suffix, and so on. Charge

\[
     \sum_{j=1}^{k-1}\min\left(s_j,\sum_{i=j+1}^{k}s_i\right).
\]

Let \(Q_e\) be the sum over the lifetime of \(e\) through its receiving partition, and \(Q=\sum_e Q_e\) over sources with a receiver. Its successive binary splits form a tree. Follow the larger child at each split, taking the earlier one in a tie. The mass outside the final retained fragment is the sum of the smaller-child masses along this path, at most \(Q_e\). All retained tokens go to one receiving packet, so that packet is a candidate for the preferred successor. Consequently

\[
 \sum_f w_{ef}-\max_f w_{ef}\le Q_e,\qquad D\le Q.
\]

There are at most as many charge terms as original four-entry leaves, although a term can grow with its fragment. In particular the sphere price is at most \(424n+160Q+40V+8\). A substock retaining log cardinality of order \(n\log d\) with \(Q+V=o(n\log d)\) would suffice. The [fragment checker](verify_cap_fragment_charges.py) compares the bound for every individual source to successor traffic obtained from the full event paths. Its 184 hierarchies include all 16 balanced depth-two assignments with one group per superleaf and samples through depth seven with up to three groups.
