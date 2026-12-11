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

## Two successive releases in the same sphere

The [two-release native checker](verify_two_successive_paired_meridian_clocks.py) builds a genus-four handlebody from a 64-edge cut rim with two disjoint red trunk-and-branch pairs. It caps all four holes in the complementary handlebody. It performs both pairs of green slits **after closing the manifold**, using the actual front-to-exterior triangle and all actual pole-chain triangles at each tip. Each slit opens their incident faces, follows the resulting duplicated pole cycle, and refills with its join with the two tips. The second block uses a tower one level shorter than the first. Both orders of the two public green gaps pass, including the order in which the second release uses the opposite outer component of the first slit.

The first trunk fold leaves a true distal loop at level \(h\), the second one at level \(h-1\). Each union disk uses its own distal cone triangles and private caps. For the shallower trunk the distal triangles now come from the *interior* tower between levels \(h-1\) and \(h\), on the same physical upper cuff edges. The two unions have disjoint vertex sets. Four off-corridor face subdivisions make their local connected pieces normal. Their simultaneous frontier has two spherical components. After crushing, the two faces on the opposite shores of either green gap coincide at every tower level except that release's own. This includes the level strictly beyond the second terminal.

At each exceptional level there are eight tetrahedra between the two faces. Ungluing both pairs simultaneously detaches two disjoint three-balls with those sizes, checked on the real face tables. Gluing the remaining bank faces to each other in pole order gives a spherical component. The original lower branch vertex, the terminal vertex, and the public green vertex survive there for each release. The lower branch is adjacent to its own terminal, and the terminal is adjacent to its own green vertex along a true edge of degree four. The two triples have six distinct vertices.

| Initial tower height | Green starts in chronological order | Output sphere tetrahedra | Terminal and green vertex indices in chronological order |
| ---: | --- | ---: | --- |
| 3 | 50, 55 | 164 | (59, 34), (50, 40) |
| 3 | 55, 50 | 164 | (59, 40), (50, 34) |
| 4 | 50, 55 | 182 | (60, 34), (51, 40) |
| 4 | 55, 50 | 182 | (60, 40), (51, 34) |

The terminal-to-green edge after these two ball removals lies in the join of the material bank and pole chain. A later replacement of that region has to retain enough information to identify its marked diagonals. The calculation proves simultaneous two-release compatibility; it leaves the asymptotic price of this last requirement open.
