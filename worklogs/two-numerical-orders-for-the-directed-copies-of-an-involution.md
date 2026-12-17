# Two numerical orders for the directed copies of an involution

Let \(\pi\) pair \(2m\) positions on a numerical circle. Let \(A\) be its binary \(m\)-by-\(m\) intersection matrix: two chords contribute one if their four endpoints alternate. On \(4m\) sites take the \(2m\) directed-copy chords \(U_i V_{\pi i}\). Use the two fixed circle orders
\[
 R_2=(U_1,V_1,U_2,V_2,\ldots,U_{2m},V_{2m}),\quad
 R_1=(U_1,\ldots,U_{2m},V_{2m},\ldots,V_1).
\]
Suppose the face-boundary spaces of these two full chord snapshots together span the binary space on all \(2m\) chords. Then there are at most \(C^m\) choices for \(\pi\). If the \(V\)-bank in \(R_1\) is ascending instead, the same hypothesis forces \(A=0\). These statements concern the two complete sets of face rows; other mixed rows can supply conditions outside their span.

For a chord diagram with interlacement matrix \(J\), thickening the circle as the boundary of a disk and attaching the untwisted bands gives a basis for first homology over \(\mathbb F_2\), one loop per band. The intersection matrix in this basis is \(J\): draw the parts in the disk as chords. The face boundaries span exactly the radical of this pairing. Equivalently, label the complementary arcs of the original circle by binary values and require labels linked by the face walk to agree. The two jumps at the sites of each band then have the same value. The resulting jump vector \(v\) lies in \(\ker J\), since summing jumps between the ends of any chord counts the chords that cross it. Conversely one initial value and such a \(v\) specify a valid arc labelling. Indicator functions of faces give their boundary vectors as these jumps.

For each old chord its two directed copies correspond to indices \(i,\pi i\). Denote duplication in these two coordinates by \(\Delta\), and let \(J_1,J_2\) be the two intersection matrices. In \(R_2\) the directed copies do not cross each other. Two distinct pairs contribute an all-ones block if their old chords cross and a zero block otherwise. Thus \(\operatorname{im}J_2=\Delta(\operatorname{im} A)\).

First use an ascending \(V\)-bank in \(R_1\). Its two copies of one pair do not cross. Between two disjoint old intervals the comparison block is all ones; for nested intervals it vanishes. Between alternating intervals it is a permutation matrix on the two coordinates. In particular on doubled vectors this crossing matrix sends \(\Delta v\) to \(\Delta Av\). Reversing the \(V\)-bank complements every off-diagonal entry on the \(2m\) directed copies, so it adds the identity on doubled vectors, whose total parity is even. Consequently
\[
 J_1\Delta v=\Delta(A+I)v.
\]
Since the two kernels span, symmetry gives disjoint images. But \(\Delta A(A+I)v\) lies in both images for every \(v\). Hence \(A^2=A\). For the ascending variant \(J_1\Delta v=\Delta Av\), forcing \(A=0\).

There is a direct planar code for all circle pairings with \(A^2=A\). Identify the matched sites, obtaining a connected four-valent graph with the original circle as an Euler walk. At each vertex smooth it by pairing each inbound end to the other outbound end (the first state), or by pairing the two inbound ends and the two outbound ends (the second state). If the positions of a vertex are \(p<q\), write \(g_t\) for the binary label on the arc just after position \(t\). In either state the jumps at \(p,q\) coincide; call them \(v_i\). The first state requires \(g_{p-1}=g_q\) and \(g_{q-1}=g_p\), equivalent to \((Av)_i=0\) by summing the jumps. The second state requires \(g_{p-1}=g_{q-1}\) and \(g_p=g_q\), equivalent to \(((A+I)v)_i=0\). A circuit label is free on each smoothing circuit, and the initial arc value is free in both cases. Thus the circuit counts are \(1+\dim\ker A\) and \(1+\dim\ker(A+I)\).

Use all these circuits as polygon boundaries on the graph. Each edge has two incident sides. Each vertex link is one four-cycle, since the two chosen pairings of its four ends are distinct. The resulting connected closed surface has Euler characteristic
\[
  2-m+\dim\ker A+\dim\ker(A+I)=2 ,
\]
where the equality follows from \(A^2=A\). Hence this is a plane map and at each vertex the original Euler walk takes the opposite halfedge. Rooting one directed edge therefore recovers all named positions and their pairing. For an elementary exponential count, record a rooted plane spanning tree of the map. In its outside disk the remaining edges are noncrossing arcs with endpoints in the corners of the tree. The ordered allocation of the \(O(m)\) ends to the \(O(m)\) corners, the rooted tree, the noncrossing matching and an alignment for the root have only \(C^m\) choices in all. This includes loops and repeated edges.
