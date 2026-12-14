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

## A private polygon hub and the older numerical bigon

Replace the central quadrilateral and its four wings by a fan from one interior material \(H\) over the entire remaining rim. Keep the four ears. The first \(m\)-slope is now \(h,a,H,c,h\). For the second use \(h,b,H,c,R,a,H,d,h\). Its two \(H\) entries are different true directions, one on each side of the earlier pinch. With all four gaps equal to three, the two spheres have 116 and 184 tetrahedra. The same numerical material and true-spoke checks hold.

Write \(A,B,C,D\) for the outgoing true \(mH\) edges touching the guards \(a^{++},b^{++},c^{++},d^{++}\). To give the two new numerical intervals one of the old rays each, a direct weld would identify \(B,C\) and \(D,A\). Both of these two-edge loops have odd linking number with the numerical bigon formed by the two true \(vR\) edges. At the first join the two numerical \(mvR\) triangles share their true \(mv\) and \(mR\) edges. They form a disk bounding the \(vR\) bigon. In the link at its interior vertex \(m\), the two outgoing hub rays lie on opposite sides. This gives the first-stage linking parity directly.

The [hub verifier](verify_linking_of_crossed_ear_hubs.py) checks the parity after both joins. For each \(p\in\{v,u,k,t\}\) the full subcomplex on \(p,R\) consists of precisely two edges joining those vertices. Its complement retracts onto the subcomplex of simplices with neither vertex: in barycentric coordinates discard the weights at the forbidden vertices and renormalize the other weights. The straight-line homotopy stays in each closed simplex and is compatible with face identifications. Over \(\mathbb F_2\) the verifier reduces the boundary of every allowed triangle and tests each of the six loops of hub rays against their span. The two rows of classes are \(A=B\) and \(C=D\), with a nonzero difference between the rows. Since the deleted bigon is an embedded circle in a three-sphere, the nonzero class gives odd linking.

Consequently a disk in the complement of any of these numerical bigons cannot give the prescribed weld of two edges with the same endpoints \(m,H\). This restriction concerns the fixed material \(H\). Splitting \(H\) into distinct vertices changes the endpoints on which the calculation depends.

## Renewing two distinct hub materials in a finite sequence

Sixteen guarded ears in a 48-site polygon give an eight-join test of a different repair. At each end of the repair each of the two numerical intervals has a hub material of its own. There is a single true edge from \(m\) to that hub, and its faces reach both guards of every unused ear in the interval. The two hub materials may change at the next join.

After the first two joins, split the private hub into four distinct materials by three simple circles in its spherical link. Each circle has length six. It separates the closed stars of the designated \(Hm\) directions in that link. For the two sectors to be joined across one bank of the latest cap, their hubs \(B,C\) have faces \(mZB,mZC\) on a common true \(mZ\) edge. Perform a zero-to-two move across these faces and collapse the fresh degree-two \(BC\). This joins the two sectors onto one true pole-to-hub edge. Apply the same moves on the other bank. Both pairs of moves have zero net volume. Once there are two hub materials, each subsequent repair requires just one split per material.

The [disposable-hub verifier](verify_renewing_two_disposable_ear_hubs.py) checks the eight root pairs
\[
(0,24),(12,36),(6,30),(18,42),(3,27),(9,33),(15,39),(21,45).
\]
Each ear site is its root plus one. Every join from the second onward uses eight slope faces at \(m\) and two at \(t\). After each renewal, the verifier checks sphere recognition, the numerical record of every earlier pair, both complementary disks, the two single pole-to-hub edges, and their true faces at both guards of every remaining ear. The split lengths for joins three through eight are \((6,6),(10,10),(9,9),(15,14),(10,10),(13,13)\). The final sphere has 951 tetrahedra. These split lengths are minimum cuts with the entire indicated closed stars constrained to opposite sides. A general bound on their sum, and a family with a superlinear logarithmic count at that cost, remain open.
