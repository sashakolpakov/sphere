# A chronological sequence of single-spoke exchanges for every permutation

Use three spatial sites \(a_i,b_i,c_i\), in that order, for every \(0\le i<m\). Given an arbitrary permutation \(p_1,\ldots,p_m\) of those indices, visit

\[
 a_0,\ldots,a_{m-1},\quad b_0,\ldots,b_{m-1},\quad
 c_{p_1},\ldots,c_{p_m}.
\]

The order of the last third recovers \(p\). The [native slit](native-slit-disk-for-the-rectilinear-donor-chart.md) for this order admits two explicit spanning trees on \(m+1\) cuffs after \(O(m)\) initial work. There is an exchange sequence of length \(m\) from one to the other. Each inserted arc meets at most one arc in the current tree. Bounding the three-dimensional cost of the changes to the cut-open disk is a further condition for obtaining a counting result.

## Guard chain and payload spokes

In the [spatial cuff construction](spatial-cuff-buckets-in-the-native-slit-chart.md) discard just the \(a_i,b_i\) separators. In the indicator defining such a separator the true times are the single visit to \(a_i\) and the consecutive visits to \(b_0,\ldots,b_{i-1}\). This gives at most four letters, including the cases of an empty second run or two adjacent runs. The resulting cuffs are \(B_i\) containing \(a_i,b_i\), and \(C_i\) containing \(c_i\). No retained separator is empty. The strip \(b_i,c_i\) sees \(b_i\) itself. For \(i<m-1\) the strip \(c_i,a_{i+1}\) sees \(b_0\) after the visit to \(a_{i+1}\).

For \(0\le i<m-1\) the horizontal from \(a_i\) to \(a_{i+1}\) has one fragment \(B_iB_{i+1}\). It meets no retained separator. Indeed in the whole first bank, strictly before its last visit, no retained indicator changes. The possible interruptions of this horizontal are at the discarded guard intervals in its own endpoint buckets. Select these \(m-1\) green fragments and attach the ensuing path from \(b_{m-1}\) through the entire payload permutation. No discarded guard interval meets the latter path because all its letters have time at most \(2m-1\). This gives a green tree. The full red tree is the spatial path. Open the product on the guard chain, which is disjoint from the red tree. Each cut joins two distinct cuffs. The result is planar with one bank cuff \(B\) and the \(m\) payload cuffs \(C_i\). Both end systems extend over the cut at linear cost by the [mixed product forest construction](mixed-forests-inside-the-meridian-product.md).

As a red tree on the new surface choose just \(R_i\), the transversals across \(b_i,c_i\), each going from \(B\) to \(C_i\). The remaining green tree is the path

\[
 B \mathrel{\mathop{-}^{Q_0}} C_{p_1}
 \mathrel{\mathop{-}^{Q_1}} C_{p_2}
    \ \cdots\  \mathrel{\mathop{-}^{Q_{m-1}}} C_{p_m}.
\]

## Exact intersections and boundary orders

For \(i=p_u\) put \(h_i(0)=[i=m-1]\) and \(h_i(s)=[p_s<i]\) for \(s\ge1\). Then

\[
 |R_i\cap Q_s| =
    [s<u]\, [h_i(s)\ne h_i(s+1)],\qquad 0\le s<m.
\]

The strip indicator at \(b_{m-1}\) is \(h_i(0)\). At payload times before \(u\) it records exactly \(p_s<i\). At \(u\) it is zero and stays zero, since the strip stops at \(c_i\). Its changes give precisely the displayed intersections, including an incoming endpoint hit when applicable. Their order along \(R_i\) from \(B\) to \(C_i\) is chronological because the variation runs from the earlier \(b_i\) to the later \(c_i\).

The cyclic order of the spoke ends on \(B\) is the spatial order. More precisely, for \(m\ge2\) start just after \(Q_0\) in the positive rim orientation. One sees \(R_{m-1},R_0,\ldots,R_{m-2}\). For \(m=1\) there is just \(R_0\). This follows from the two banks of the slit disk. At an interior \(B_i\) its selected slots in cyclic order are the spoke, the outgoing bank fragment, and the incoming bank fragment. The outgoing and incoming fragments meet the lower copy of the discarded guard word. In the upper word their changes lie at the end of the single \(a_i\) visit and just before its beginning, respectively. The lower bank reverses that word. At \(B_0\) the incoming slot is absent. At \(B_{m-1}\) the order is \(Q_0,R_{m-1}\), incoming bank fragment. Opening the chain splices these rim lists at successive bank fragments, giving the stated order. At \(C_{p_s}\) the order after \(R_{p_s}\) is \(Q_s,Q_{s-1}\), with \(Q_m\) omitted. These are the outgoing and incoming consecutive site slots of the upper slit bank.

## Single-spoke exchanges and a persistent cap for a dormant block

For \(0\le t\le m\) use

\[
 T_t=\{R_{p_s}:1\le s\le t\}\ \cup\
     \{Q_s:t\le s<m\}.
\]

The intersection formula makes \(T_t\) a disjoint system. Its cuff graph is a tree, so its cut surface is one disk. From \(T_{t-1}\) to \(T_t\), add \(R_{p_t}\) and remove \(Q_{t-1}\). The only possible current crossing of the new arc is with the very arc being removed. Both red and green subarc ends created by that crossing lie on the incoming payload edge and its endpoint cuffs.

There is a permanent cap for a spatial interval \(J\) during an excursion away from \(J\). In the boundary walk of the cut-open disk every visited site contributes a leaf excursion from its bank slot. The remaining green path is a single excursion attached at the most recently visited site. At time zero it is attached to the fixed \(Q_0\) slot instead. The bank slots are spatially ordered. Thus the bank slots and visited leaf excursions for \(J\) form a single boundary interval whenever the green attachment lies outside \(J\). Use two gaps framing \(J\) on the bank cuff and join them by a diagonal bounding this interval. The disk behind this diagonal may be triangulated once and exposes one side to the rest of the cut disk. This includes bank slots of still unvisited sites. When attaching initially at \(Q_0\), use the gap at \(Q_0\) as an interval boundary, or treat its block as active.

Suppose a transition has both its old and its new attachment outside \(J\). Every fragment of the incoming red chord has ends outside the capped interval. One end is at the new bank slot, and the others lie on the green excursion, including a possible crossing with \(Q_{t-1}\). In the disk choose the fragments disjoint from the cap by isotopy relative to their slots. The two banks being rejoined when removing \(Q_{t-1}\) also lie outside the cap. Thus the cap and its interior triangulation persist through the transition, even if its sector encloses the entire block. Disjoint spatial blocks admit simultaneous caps. A laminar family can also be capped by nested diagonals whenever its members are dormant. A visit can open the cap of the source block and the destination block. It does not force re-triangulating the interiors of the other blocks. The outer polygon still carries their cap sides, and moving between different active blocks needs separate cost accounting.

The [native verifier](verify_guard_spoke_exchanges.py) glues the retained band rims, traces the actual green fragments through slit-disk chords, splices the oriented guard rims, and checks the resulting intersection matrix and all endpoint rotations. It checks all 5,913 payload permutations through seven sites. The argument for permanent caps uses the resulting disk boundary order for all sizes.
