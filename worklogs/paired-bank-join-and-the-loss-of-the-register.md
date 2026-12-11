# The bank join and the loss of the matching in the direct repair

In the two-block construction the red schedule and the green bank order are both marked. The two possible matchings give combinatorially isomorphic marked spheres immediately after the direct gluing of the bank faces. This statement is stronger than the fact that the same three-manifold occurs. One and the same isomorphism preserves each lower red station in order, each released pole in order, and each green station in order. It takes the first input's designated pair of pole-to-green edges to the other pair of edges in the second input, if those edges are compared by the six endpoint labels. The designation of which two edges to read remains extra information.

## The relative replacement

Let a path of length \(b\) have vertices \(u_0,\dots,u_b\) and a path of length \(h\) have vertices \(v_0,\dots,v_h\). The tetrahedra of their join are the \(bh\) cells
\[
       [u_i,u_{i+1},v_j,v_{j+1}],\qquad 0\le i<b,\quad 0\le j<h .
\]
The join is a parameter three-ball. For example, start with the join of two unsubdivided edges, a tetrahedron, and subdivide the two opposite edges to get precisely these cells. Its boundary has \(2b+2h\) triangles. The two entire paths lie in that boundary. A mixed edge \(u_iv_j\) lies on the parameter boundary exactly when \(i\) or \(j\) is an endpoint index.

To realize this ball in a face-pairing table, assign each cell a different actual tetrahedron and label its four corner slots. For every internal triangle check the actual adjacent tetrahedron and all three images of its corner slots. These tests identify exactly the internal face-pairings of the parameter ball. The remaining identifications, including pairings between two boundary faces, are exterior data. In particular, equality of the three physical edges of two triangles does not verify the test on their faces.

Replace these tetrahedra by the cone on the parameter boundary and replay the exterior face maps. The homeomorphism between the two parameter balls fixing the boundary descends to the quotient by its original exterior identifications. This remains valid if distinct rail vertices coincide in the ambient triangulation. The price of the replacement is exactly \(2b+2h\) tetrahedra, and outside face and corner occurrences still have their original maps. Interior mixed edges can disappear. This is the path-join replacement used for annular sectors, applied at the exceptional paired-release faces. [Earlier path-join argument](annular-sector-compression-for-donor-cut-trees.md)

## The actual two schedules

Use the two releases of the 64-edge rim construction, in chronological order at tower heights \(h,h-1\). Their green starts are 50 and 55, taken in either order. In the cap-union crush the two lower clock edges and the corresponding green gaps meet at their respective true vertices. At the exceptional level of each release the two bank faces are distinct. The two eight-tetrahedron balls detach simultaneously. The direct repair joins the remaining faces in the order of the two pole slots and the green slot. This restores a parameter join across the green bank. The lower edge now ends at the pole, and the matched green vertex is a different vertex. [Cap-union and two-release construction](paired-meridian-cap-union-and-the-lower-clock.md)

Take the four surviving rows 49, 53, 54 and 58 and all \(h\) levels. The [relative replacement and isomorphism check](verify_paired_corridor_isomorphism.py) verifies every internal face of this \(4\)-by-\(h\) join with its full gluing. It identifies the six marked vertices from original tetrahedron occurrences, before and after re-coning. For the two schedules it enumerates **all** combinatorial isomorphisms of the whole main components, including the exterior.

| Initial height | Stage | Tetrahedra in each sphere | Isomorphisms between the two schedules | Preserving all six ordered vertices |
| ---: | --- | ---: | ---: | ---: |
| 3 | Direct repair | 164 | 1 | 1 |
| 3 | After re-coning | 166 | 1 | 1 |
| 4 | Direct repair | 182 | 1 | 1 |
| 4 | After re-coning | 182 | 1 | 1 |

The isomorphism at the first stage locates the cancellation at the pocket repair, before any shortening of the tower. In particular, the incidence of a degree-four pole-to-green edge for every true pair does not distinguish the matchings. Both pairs of different endpoints are still available in the same marked mesh. The two sizes here test the relative maps; the replacement saves cells once \(bh>2b+2h\).

For a growing family, successful compression has two distinct requirements. All the bulk rectangles and the uncompressed cells together must cost less than the logarithm of the number of distinguishable assignments. The final mesh must also retain enough registration to tell which assignment was used. With \(m!\) inputs and \(O(m)\) tetrahedra, even a fibre of size \(m!\exp(-m f(m))\) with \(f(m)\to\infty\) suffices if markings have only \(\exp(O(m))\) possibilities. An independently registered outside path or a recoverable primitive linking measurement could supply part of this information. A choice among all mixed edges supplied as a marking must be charged. These two tests do not settle the asymptotic growth.

## A surviving four-edge path still loses the order

A second repair installs a path from the public red site through an old archive tetrahedron, the support face, and its upper tetrahedron before closing the bank faces. Its three new internal vertices have protected neighborhoods. The two boundary pairings are a relative ball replacement. [Supported path and its two pairings](verify_crossed_trunk_support_switch.py) · [Relative ball proof](the-four-mouth-switch-is-a-relative-ball-replacement.md)

Apply this switch to both releases in the same sphere, transporting the first path by actual edge occurrences across the second switch. The [two-path checker](verify_two_crossed_trunk_registers.py) marks all five vertices of each path in chronological order and both true green stations in spatial order. These are twelve distinct vertices. Before and after re-coning, the two endpoints of every individual marked edge determine that edge uniquely in the sphere.

| Height | Switched sphere | After replacing the bank join | Isomorphisms preserving both ordered paths and both green stations, at each stage |
| ---: | ---: | ---: | ---: |
| 3 | 412 | 414 | 1 |
| 4 | 430 | 430 | 1 |

At each height and each stage this is also the only isomorphism of the unmarked spheres. The four-edge path genuinely survives, and its last vertex is distinct from either green station. Even its full edge-by-edge marking supplies the same reading in the two schedules. This rules out recovering their order from the protected paths in these charts.
