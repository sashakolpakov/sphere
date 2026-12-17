# Irreducible tetrahedron packets at every width

For every \(s\ge1\) there is a simplicial \(S^3\) with \(O(s)\) tetrahedra and two spherical restrictions of its barycentric flag action whose difference consists of \(s+6\) original tetrahedra. Every proper nonempty part of this prescribed deletion breaks the sphere condition. For \(s=1\) the entire action can be filtered by sphere restrictions with only this one exceptional packet and singleton tetrahedra everywhere else. Its ambient sphere is explicitly non-LC.

## A seven-tetrahedron transition

Use the 125 tetrahedra of the Benedetti–Lutz sphere \(S_{18,125}\) in the order supplied in the [certificate](verify_seven_tetrahedron_packet_on_a_non_lc_sphere.py). Sorting its four-subsets recovers Table 11 of the source. Delete the first 72 tetrahedra one at a time. Number the next seven as follows. [Benedetti and Lutz, Table 11](https://arxiv.org/pdf/1303.2070#page=19)

| Slot | Tetrahedron |
| --- | --- |
| 0 | 2, 8, 11, 16 |
| 1 | 8, 9, 11, 14 |
| 2 | 3, 6, 9, 14 |
| 3 | 3, 7, 9, 18 |
| 4 | 2, 8, 13, 18 |
| 5 | 2, 7, 8, 10 |
| 6 | 2, 7, 10, 18 |

Deleting all seven together succeeds, and the final 45 single deletions also succeed, leaving one tetrahedron. For any subset \(J\) of these seven, the Euler change in the closed deleted union is
\[
 |J|-\#\{E:E\cap J\ne\varnothing\},\qquad
             E=045,01,12,23,36,46,56 .
\]
To compute it, take every previously absent simplex of a packet tetrahedron and index it by the set of packet slots containing it. Combine signs \((-1)^{\dim}\) at equal supports. The nonzero coefficients are \(+1\) at each individual slot and \(-1\) at the seven displayed sets. Every nonempty proper \(J\) hits at least \(|J|+1\) sets. Every tetrahedron of the packet meets the connected previously deleted union. Thus a proper nonempty subbatch gives Euler characteristic strictly less than one and fails the [exact sphere test](deleting-whole-tetrahedra-from-the-barycentric-flag-action.md). The checker also verifies all 126 failures by independent dual binary homology, and all 117 singleton steps outside the packet.

## Extending one slot

In slot 1, the old deleted union meets the tetrahedron exactly in the opposite edges \(A=[8,14]\) and \(B=[11,9]\). Among the other six slots only 0 and 2 meet it in a cross edge, respectively \([8,11]\) and \([14,9]\). All other intersections are already on the old edges. Subdivide \(A,B\) into \(s\) edges each, in the indicated directions. The original tetrahedron is their simplicial join \(A*B\); its product subdivision has cells \(A_i*B_j\). Replace the one packet tetrahedron by the \(s\) diagonal tetrahedra \(A_i*B_i\).

At either endpoint keep the same deleted tetrahedra outside the indicated refinements, taking all subdividing cells of an old deleted tetrahedron. The initial deleted union is unchanged as a space. For the final union, a diagonal cell retracts onto a disk relative to its four perimeter edges: the two rails and the two matching cross edges at its ends. Glue these disks in order along their common cross edges to obtain one disk with boundary consisting of \(A,B\) and the original two cross edges. The old whole tetrahedron retracts onto a disk with precisely that perimeter too. The attachment to the rest of the final deleted union is exactly along these four edges. The two final deleted unions are therefore homotopy equivalent, with the rest held fixed. Both endpoints still pass.

The Euler hypergraph changes by replacing slot 1 by an ordered chain of \(s\) new slots. Its original two incident hyperedges meet opposite ends. Consecutive new slots form \(s-1\) extra two-site hyperedges. Indeed each diagonal tetrahedron has the two rails in the old union, two private cross edges, four private triangles and its own tetrahedron. These contribute \(+1\) individually. The remaining two cross edges are shared at its two ends, each contributing \(-1\) at its support.

The original bipartite incidence graph on seven slots and seven hyperedges is connected and every edge lies in a perfect matching. The latter follows from the strict Hall inequalities: after fixing any one incidence, every remaining subset still has enough neighbours. Both original incidences at slot 1 thus occur in perfect matchings. A perfect matching extends in one of the two directions along the substituted chain, and the two directions together cover every new incidence. All original incidences still occur in some matching and the expanded graph is connected. These two properties imply strict Hall on proper nonempty subsets. Otherwise an equality set and its neighbours could not meet the rest by an edge in any perfect matching. This proves the subbatch assertion for all \(s\).

The ambient size can be kept linear. Every original tetrahedron other than slot 1 contains at most one subdivided rail, so contributes at most \(s\) cells. Inside \(A*B\) retain the \(s\) diagonal cells. Each of the two strict staircase regions, say \(i<j\), is a triangulated ball with \(O(s)\) boundary triangles. For the ball assertion order by decreasing \(j\) and then increasing \(i\). A new tetrahedron meets the earlier region in the facet toward \((i,j+1)\) or that toward \((i-1,j)\), or both; the first cell starts the ball. All lower-dimensional intersections with earlier cells lie in those facets. Boundary facets occur only at the two exterior coordinate sides or along the staircase diagonal. Retriangulate each nonempty such region as a cone on its same boundary with a fresh apex. The other region follows by symmetry. These replacements preserve the diagonal incidences and the triangulations on the four exterior faces. For \(s=1\) the two staircase regions are empty. In fact each staircase region has exactly \(4(s-1)\) boundary triangles by counting its horizontal and vertical interior face adjacencies. The two rail edges have initial degrees six and four, with just the named tetrahedron in common, as one reads from Table 11. The resulting ambient sphere therefore has exactly \(116+8s+s+8(s-1)=17s+108\) tetrahedra.

The obstruction concerns subdividing a *prescribed* successful transition into successful smaller steps. A different order through the same ambient triangulation can have different accepted subsets. In particular this construction supplies no lower bound tending to infinity on the minimum width over all orders of one ambient sphere.
