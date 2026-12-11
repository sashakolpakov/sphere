# A local cap union preserves one ordered green gap and its lower clock

Use the two nested slits and the untagged trunk fold from the [paired closed meridian exchange](closed-front-cone-in-a-supported-meridian-exchange.md). Keep the old branch \(J\) as a material edge. Insert the rear pillow only at the trunk \(P\). The middle face still has its own front vertex \(F_M\), and the two exterior portions share their outer front vertex. The common terminal pole for the splittings is \(t\).

Let \(K\) be the middle front disk together with the complementary caps of the two private cuffs. In rim order its boundary follows the arc on \(A\), the permanent red branch \(J\), the arc on \(B\), one new green spoke, the consecutive green gap, and the other new green spoke. The disk encounters each cap along a single boundary interval, so the union is a disk. Keeping the original \(J\) avoids introducing a second edge between the endpoints of that material branch.

There is a second disk \(D'\) at the distal end of the trunk fold. Take the triangles on the two private rim intervals and the two different distal triangles at the paired branch banks; they are joined along the true \(J\) edge. Close at the private trunk endpoint with the retained triangle from that endpoint to the two terminal occurrences. The resulting pair of pants has as its boundary the two private cuffs and the released terminal loop. Cap the two cuffs. Its boundary is the true degree-four loop at \(t\).

In the displayed chart the two disks meet in exactly their two common caps and the one intervening edge \(J\), which joins their boundaries. This intersection is contractible. Therefore the union is connected, acyclic and simply connected. A regular neighbourhood in the three-sphere is a ball: it retracts onto the union, its boundary is a connected orientable surface of Euler characteristic two by duality and doubling, and the boundary sphere bounds a ball on either side by PL Schoenflies.

The [native checker](verify_paired_hole_cap_union.py) uses the complete glued simplex tables. The middle disk has 11 triangles, its intersections with the two caps are paths of lengths three and two, and the distal disk has 35 triangles. The intersection of the two disks has 18 vertices, 33 edges and 16 faces. Their union has 24 vertices, 69 edges and 46 faces. To obtain the regular frontier of the *specified* union by a vertex-height construction, stellarly subdivide each ambient edge with both endpoints in the union which is outside it. Every extra ambient face with its three vertices in the union meets one such edge. At heights at least two the four edges in question run from the terminal to the four spent green-gap stations.

The exact normal frontier is a single sphere. Its crush retains a connected spherical component containing both live neighbors of the green interval. They meet at the same new vertex \(k\). The glued sidewall at the permanent branch has a private lower vertex \(s_J\). Four surviving lower tetrahedron occurrences, one for each original branch bank and endpoint, give the same true edge \(s_Jk\). Moreover the old ascending chains on both sides of the spent interval have the same true edge at every pole level including the formerly distinct released terminal edges. These are joint incidence tests on the same output component.

| Tower height | Tetrahedra added during relative edge subdivision | Tetrahedra in the output component with the clock | Matching pole levels |
| ---: | ---: | ---: | ---: |
| 1 | 31 | 79 | 1 |
| 2 | 20 | 88 | 2 |
| 3 | 20 | 97 | 3 |
| 5 | 20 | 115 | 5 |

This calculation concerns one release. The relative mesh through its own distal level and a subentropy global cost for an entire sequence require separate arguments.
