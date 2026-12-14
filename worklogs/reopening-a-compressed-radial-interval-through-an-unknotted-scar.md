# Reopening a compressed radial interval through an unknotted scar

A radial repair can leave two different true edges from the receiver to the same numbered site. Ten consecutive unused sites can be compressed before a repair at zero tetrahedron cost. In the construction below their interface changes from four tetrahedra to five. One Pachner move restores a four-tetrahedron interface, and the loop accounting for the extra sector is an unknot.

## Compressing an interval

Suppose the link of a vertex \(v\) is a simplicial suspension over a cycle, with poles \(u,m\) and distinct material vertices on the cycle. Let \(x,P,y\) be consecutive on it, with \(x\ne y\). The true edge \(vP\) has degree four and its equator is \(u,x,m,y\). The four-to-four move replacing \(vP\) by the diagonal \(xy\) removes \(P\) from the cycle in the link of \(v\). Two new tetrahedra at \(v\) contain \(xy\), one with each pole. The other two tetrahedra contain \(xyP\), again one with each pole. They record the inverse four-to-four move. All four old tetrahedra contain \(v\), so receipt tetrahedra away from \(v\) and preselected witnesses supported away from \(v\) survive. The octahedral move requires the indicated embedded local octahedron. A preexisting external edge with endpoints \(x,y\) remains a distinct true edge.

Iterate inside an interval while preserving its endpoints. The last removed site lies in the four-tetrahedron star of the final true \(xy\) edge. Recovering that site exposes its two subintervals. Any prescribed binary subdivision of the ordered interval can be prepared from its leaves upward in this way. The preparation has zero net tetrahedron cost.

## The companion loop

Take two spheres, each slit along an embedded spanning disk, and identify their slit boundaries by matching the two banks. Suppose \(vm\) is a properly embedded edge of the disk, with distinct endpoints on its boundary and its relative interior in the interior of the disk. The two images of \(vm\) form an unknotted circle in the sewn sphere. Indeed, the slit-open host is a ball. Its boundary sphere contains both bank copies of the edge and their union is a simple closed curve on that sphere.

Subdivide one of the two edges at a fresh vertex \(Y\). Suppose that a subsequent relative cone repair takes place on an embedded ball \(v*L\), that the true rays \(vY,vm\) are in this ball, and that the exterior edge \(Ym\) meets it only at the endpoints. Here \(Y,m\) are distinct nonadjacent interior vertices of the base disk \(L\). Cone from one of these vertices as in the [relative cone construction](a-relative-reset-of-two-radial-receivers.md). This introduces a second, central edge with endpoints \(Y,m\).

The central edge is isotopic in the ball, fixing its endpoints, to the old path \(Y,v,m\). To see this, take an embedded base path \(\sigma\) from \(Y\) to \(m\). Its cone from \(v\) is a disk from the old path to \(\sigma\). The central edge in the new cone is also boundary-parallel. For example, take a base path that leaves the star of the coning vertex once and stays outside it thereafter. Coning the remaining path gives a disk from the central edge to the same base path. Thus the central edge and the exterior edge form an unknot. Flattening the central edge star contracts an arc of that unknot. In the bipyramid model the two boundary hemispheres coincide after flattening, and the knot passes through the collapsed fibre once. A tubular neighbourhood of the arc straightens this passage. The exterior edge becomes an unknotted loop \(mm\).

This argument also applies after stellar subdivisions and two-to-three flips that preserve the two-edge circle. A degree-two lens release along an edge is allowed when its map is injective on the circle and its image still has two distinct true edges. The flattening of the lens is an ambient straightening on such a circle. The knot statement concerns the loop by itself. Other marked edges can link it, and a filling relative to the marked numerical data needs its own slope check.

## The two interface moves

Write the equator of a compressed true edge \(xy\) as \(u,v,m_0,m_1,P\). In this display \(m_0,m_1\) are distinct sectors with the same material \(m\). The sector between them is one tetrahedron \(xym_0m_1\), and its opposite edge is the loop above. Assume the indicated two-to-three moves are legal.

* Across \(xym_0\), the opposite corners are \(v,m_1\). The move creates a fresh true \(vm_1\) and leaves the four sectors \(u,v,m_1,P\) around \(xy\).
* Across \(xym_1\), the opposite corners are \(m_0,P\). This move retains the original \(vm_0\) and inserts a new true \(m_0P\). The \(xy\) equator is now \(u,v,m_0,P\). Reverse the compression to expose \(P\). The two other tetrahedra of the preceding Pachner move are \(xm_0m_1P\) and \(ym_0m_1P\). Thus the one extra sector at the parent occurs on each child interface. An unopened, already compressed child has the corresponding five-sector star. At a leaf the exterior sectors need not have the four-tetrahedron compression form.

The second move and the reversal cost one tetrahedron together. At the exposed site, the face towards \(v\) and the old face towards its private page can use different true \(mP\) edges. The face \(m_0m_1P\) exhibits the difference. Provided its three true edge interiors are embedded, the two-edge loop consisting of the distinct \(mP\) spokes is a push-off of the \(mm\) loop across this triangle and is also unknotted. The relative repair needed to query a succession of such exposed sites remains a separate step.

## How much scheduling freedom a binary tree retains

Fix a complete binary subdivision tree on \(d=2^{h+1}-1\) ordered source slots. Require a source to be written only after its parent. The number of permitted orders is
\[
  \frac{d!}{\prod_{u}|T_u|} \ \ge\ \frac{d!}{4^{d+1}},
\]
where \(T_u\) is the subtree rooted at \(u\). The formula follows by independently ordering the two child subtrees and interleaving their orders after their parent. For the bound, the \(2^{h-j}\) subtrees of height \(j\) have size at most \(2^{j+1}\), and \(\sum_{j=0}^h 2^{h-j}(j+1)\le 2^{h+2}\).

Every choice in these orders is the root of an exposed subtree. Thus a construction with a fixed chronological target bank could spend one bounded-cost move per child exposed throughout the entire tree and still admit factorially many different source assignments. At most \(4^{d+1}\) of the original factorial factor is lost by the parent-first restriction. What must be shown geometrically is that writes in *other* exposed subtrees leave a usable interface, with total size \(o(d\log d)\), and that the final triangulation retains the earlier pairings. The single-interface calculation gives no bound on the number of extra sectors that other writes can put on an unopened interval.

## Native check

The [Regina replay](verify_compressed_radial_scar.py) starts with 22 sites in the [private radial stock](private-radial-pages-and-the-two-edge-reading.md). It makes ordinary writes at 21 and 16, compresses sites 5 through 14, and attaches the nine-face notched target disk at site 3. Its two \(vm\) copies have degrees 7 and 26 after the small degree-two release. Subdivision on the degree-seven side and relative cone repair give a sphere with 423 tetrahedra. Both original receipt wings point to the same material tip.

At the compressed interface 4–15 the equator is \(m,m,v,u,14\). The verifier performs both interface moves independently. The second move reopens pivot 14 on the unique true \(vm\) and leaves a five-sector interface at 4–14. The remote ordinary gate at 17 and both original receipts survive. The verifier also drills the degree-seven loop and recognises its exterior as a solid torus.
