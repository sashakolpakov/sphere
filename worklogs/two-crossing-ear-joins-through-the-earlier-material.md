# Two crossing ear joins through the earlier material

Let the initial three-sphere consist of the join of the path \(m,v,u,k,t\) with the numerical cycle \(Q\), capped by the two cones from \(m,t\) over the same triangulated polygon with boundary \(Q\). In cyclic order take four roots \(a,b,c,d\), with at least three numerical edges between consecutive roots. At each root \(e\) reserve the ear with vertices \(e,e^+,e^{++}\). Triangulate the polygon remaining after removing these ears by the four root fans in the boundary intervals and the central quadrilateral \(abcd\) with diagonal \(ac\).

The first join identifies \(a^+=c^+\). The second identifies \(b^+=d^+\). The two joins add 38 and 56 tetrahedra respectively, independently of the four gaps. Both repair paths use the same pole \(m\). At the end the circular link of the marked edge \(mv\) reads the original numerical positions with exactly the two specified material identifications. Its two occurrences at the first pair now use different true \(m\)-edges. Its two occurrences at the second pair still use the same true \(m\)-edge.

## The two fillings

For each join, perform the two-to-three moves on the two ear triangles, each shared by its \(m\)- and \(t\)-cone tetrahedra. Cross-sew the two new \(mt\)-site triangles by the orientable pairing respecting the ordered roles. Subdivide the resulting true \(mt\) edge at \(h\). Each slope below is given as a closed walk on the link of its pole. A bigon uses two distinct face flags.

| Join | Slope at \(m\) | Slope at \(t\) |
|---|---|---|
| \(a^+=c^+=R\) | \(h,a,c,h\) | \(h,R,h\) |
| \(b^+=d^+=S\) | \(h,b,c,R,a,d,h\) | \(h,S,h\) |

The second row has its own subdivision vertex \(h\). In both rows two ear flips add two tetrahedra and subdivision of the degree-six axis adds six. The flag cap adds six tetrahedra per slope edge, accounting for the two increases. The second \(m\)-slope visits the earlier merged direction \(R\) once. The two numerical flags at \(R\) land on opposite copies of that direction after filling.

The [native verifier](verify_crossed_ear_portal.py) constructs both full gluings and recognises both closed manifolds as three-spheres. It reads the material and true-edge equivalence relations directly around \(mv\), up to cyclic shift and reversal, and checks all true internal face incidences of the untouched upper polygon once the spent ears have been removed. It also extracts from the spherical link of \(m\) the complement of the triangles incident to the direction \(v\), separating this complement at its pinched boundary point. For four gaps of length three, these complementary components are disks with 16 triangles each after the first join and 36 each after the second. The sphere sizes are 68, 106 and 162.

To increase a gap, stellarly subdivide the last rim edge before its terminal root throughout its full three-dimensional star. In the polygon this inserts one more triangle in the corresponding root fan. None of the tetrahedra used by the ear flips or axis subdivision contains the subdivided edge. None of the selected cap faces contains it either, so subdividing the old tetrahedra along that edge commutes with inserting the cap tetrahedra. This gives the same two joins for arbitrary gaps. For example, gaps \((3,9,57,55)\) give sizes 740, 778 and 834, with final complementary disks of sizes 88 and 96.

## The remaining distance question

At the second stage, the numerical fan has exactly one repeated true direction on its rim, at \(S\). The preceding identification survives in the material readout after its two true directions have separated. Thus the number of pinches of this fan returns to one. The upper polygon remains whole. A general iteration would have to bound the length of a path from the next ear in each complementary disk to the last repeated direction, ensure these paths preserve the required ear flags, and identify the resulting fillings. The two-disk topology alone supplies no bound on those lengths.
