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

## The same junctions before the substitution

For increasing packets the [southwest rectangle recurrence](southwest-rectangles-and-the-cost-of-donor-prefixes.md) describes the literal inclusive basis. A strict left query is its old query. At the first cap its predecessor ideal is dominated by the final point of \(L_1\). At cap \(C_i\) with \(i>1\), the maxima are \(C_{i-1}\) and the final point \(b_i\) of \(L_i\). Their common ideal is the left-child rectangle up to the end of \(L_{i-1}\) at inclusive rank \(b_i\). Hence the first cap query has length one and every other cap query has length two plus the length of that rectangle.

At a right temporal cut inside packet \(i\) after its cap, the maxima are exactly the child maxima, together with \(C_i\) if no right point selected since \(C_i\). For an empty child rectangle this gives one letter. Otherwise, if \(C_i\) is visible, let \(w\) be the temporally last child maximum and \(j<i\) its packet. The common ideal of \(w,C_i\) is principal at \(C_j\). All left and cap events through \(w\) are below \(C_j\), and the cap rank excludes the right child. Thus the newly visible cap adds two letters after counting the lifted intersections between adjacent right maxima. Each such intersection is again a right rectangle at the time of its earlier maximum, including that time in its upper temporal bound. This is an exact transfer even when a middle right rectangle is empty.

In word form the visible extension ends in \(H_w H_{C_j}^{-1}H_{C_i}\). The simultaneous assignment above changes this to \(H_w^R B_i\). An intervening lifted right rectangle ending in \(B_j\) similarly cancels against the preceding right maximum once that rectangle is inverted. This accounts for common cap junctions regardless of how frequently the same intersection is requested.

Completing *all* adjacent intersections by principal lower corners would impose a different restriction on any stock with a joint time-and-rank maximum, including this balanced stock. Add a bottom for empty intersections. If every successive pair of lower covers of every point has a principal intersection, each principal ideal is a meet-semilattice by induction. For covers \(u_i,u_j\) in temporal order, their intersection equals the intersection of *all* intermediate cover ideals, by the opposite monotonicity of their ranks. Intersect consecutive principal meets inside the already treated ideal of their common intervening cover. For arbitrary lower points below two covers, first meet one with the meet of the covers and then meet with the other lower point in its cover ideal. The ideal of the original joint maximum, containing every original point, is therefore a finite lattice.

The straight dominance cover edges of this lattice cannot cross. A crossing of \(a\to b,c\to d\) would put both lower endpoints below both upper endpoints, and their upper endpoints' meet would contradict the cover relations. Its plane directed diagram with the top and bottom on its outer face recovers both coordinate orders. In coordinates of height \(x+y\) and horizontal position \(x-y\), a point incomparable with \(v\) lies to the left of a directed bottom-to-top path through \(v\) precisely when its \(x\)-coordinate is smaller. At the equal-height point of the path this follows from \(y\le y_v\) below \(v\) or \(x\ge x_v\) above it. An exterior return edge marks the side. Comparable points are ordered by reachability. Plane maps on \(N\) vertices with simple planar underlying graphs have \(\exp(O(N))\) rooted possibilities, by a spanning-tree and complementary noncrossing-chord encoding. Marking the vertices to keep also costs \(\exp(O(N))\). Thus complete principal padding with \(O(n)\) points cannot retain \(\exp(\Omega(n\log d))\) distinct originals. The cap substitution only targets the specific junctions in the identities above.

The [checker](verify_donor_cap_rectangle_transfer.py) verifies the literal left, cap and right recurrences in 109 increasing-packet merges. It also checks all cap-crossing subintervals, the right and cap endpoints, and the exact physical price under nontrivial child substitutions in 313 merges with arbitrary packets.
