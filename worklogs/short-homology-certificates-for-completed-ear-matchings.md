# Short homology certificates for completed ear matchings

For width 18 and seed 2, a sphere built on 36 pairs has 13,452 tetrahedra. A connected embedded subcomplex using 2,868 of its tetrahedra and 98 further true triangles retains the entire numerical matching and has zero first homology over \(\mathbf F_2\). The subcomplex therefore gives a sphere of size proportional to its own cell count by the [regular-neighbourhood construction](linear-size-sphere-fillings-from-the-retained-connector-cells.md#keeping-the-local-orders-at-linear-cost). This certificate bounds the size of a terminal rebuild; it does not enumerate the tetrahedra of that rebuild.

## The starting complex

Use the [crossing-ear construction](crossing-ear-matchings-with-a-geometric-cost.md) with \(4p\) sites and \(2p\) writes. Restrict each interior arm to original numerical material. The two terminal flags contain the current axis midpoint \(h\), and each write after the first uses the preceding true pinch \(P\). Previously spent tips can occur on the arms. The verifier checks the embedded lower slope before filling and reads all material equalities and the last true pinch directly from the final marked edge.

Mark all original material vertices, all axis midpoints, the three private vertices of each rear bigon cap, and each front cap's central vertex. For a front cap also mark the private detour vertex of a lower slope edge if the edge touches \(h\) or the preceding \(P\) in material. Here the preceding tip has a single true lower ray at the time of the cut, so it occurs just once on an embedded slope. Retain the tetrahedra whose four corners are marked, together with their subfaces using their actual ambient identifications. Call this subcomplex \(K\). It contains the complete numerical edge star, all 12 rear-cap tetrahedra per write, and at most 24 front-cap tetrahedra per write. Indeed each of the at most four marked front detours occurs in six tetrahedra of this cap; every cap tetrahedron has its detour corner. The structural cells contribute \(72p+8(2p)=88p\). In total \(K\) has at most \(160p\) tetrahedra. All earlier cap centers are excluded from the interior of later lower routes.

## Certificates using extra true edges

Consider ambient triangles with all three vertices in \(K\). A reference triangle for a new edge \(e\) has \(e\) as its only edge not already available. Store the physical face and express \(e\) as its other two edges over \(\mathbf F_2\). Continue until no further such edge is available. The implementation checks that the candidate triangles have three different true edges. For a triangle with all edges available, substitute these expressions to obtain a cycle on the original edges of \(K\). Record which reference edges must be adjoined before making these substitutions.

Order the resulting cycles by the number of reference edges in their derivations. Starting with the original face boundaries, keep a cycle whenever it increases the mod-two rank. Adjoin the corresponding ambient triangle and every reference triangle it needs, sharing references between cycles. The references form an acyclic dependency graph. In their forward order every reference adds exactly one edge and one triangle, with unit coefficient at the new edge. Each retained independent cycle then lowers \(b_1\) by one. As a separate final check, rebuild the edge and face lists from the selected true ambient faces, check connectedness, and compute \(E-V+1-\operatorname{rank}\partial_2\) directly.

| Width | Seed | Chronological tetrahedra | Tetrahedra in \(K\) | Initial \(b_1\) | Extra true edges | Extra true triangles | Final \(b_1\) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 13 | 2,292 | 948 | 16 | 3 | 19 | 0 |
| 8 | 15 | 3,482 | 1,268 | 18 | 5 | 23 | 0 |
| 12 | 1 | 6,624 | 1,908 | 35 | 16 | 51 | 0 |
| 14 | 133 | 8,978 | 2,228 | 46 | 31 | 77 | 0 |
| 18 | 2 | 13,452 | 2,868 | 58 | 40 | 98 | 0 |

The [native carrier verifier](verify_ear_carrier.py) accepts the width and seed, for example `python3 worklogs/verify_ear_carrier.py 18 --seed 2` in an environment with Regina. The initial tetrahedron bound is uniform. The extra-edge cost and vanishing terminal homology have been measured for the listed inputs. Proving them with suitable bounds for a sufficiently large population remains open.

## A permutation stock for a one-sided repair estimate

Suppose a proposed repair charges each chronological entry the distance to its next strictly larger value, using the right endpoint as a terminal sentinel. For \(p=rL\), divide the time order into \(r\) blocks of size \(L\ge2\). Reserve the largest \(r\) values as their successive increasing last entries. Distribute the other \(p-r\) distinct values arbitrarily among the blocks, \(L-1\) per block, and order them increasingly inside each block. A nonsentinel has its next larger entry one step away; a nonfinal sentinel has its next larger entry \(L\) steps away. The total distance is less than \(2p\), allowing one final step at the right boundary. The number of permutations is

\[
\frac{(p-r)!}{((L-1)!)^r}.
\]

For \(L=r=\sqrt p\) through square widths, its logarithm is \(\tfrac12 p\log p+O(p)\). Thus a geometric bound in terms of *one* such directed neighbour distance would suffice even if only one bank permutation varied. This count does not give a geometric bound for the carriers above or for a price requiring both neighbouring distances.

## An exact limitation for a single bank of prefixes

For an ideal prefix bank, row \(i\) covers the integer positions \(1,\dots,h_i\), where the heights \((h_1,\dots,h_p)\) are a permutation. Add an initial and a final sentinel row of height \(p\). At each position connect consecutive covering rows in their chronological order, directing the edges from earlier to later. A run edge has weight equal to the number of positions for which its two ends are consecutive. Each pair can occur on only one interval. As position increases, a row drops out exactly once; this removes its two incident adjacencies and introduces the adjacency between its neighbours. Hence there are \(O(p)\) distinct run edges. Draw each newly introduced adjacency across the deleted row: the graph is outerplanar in chronological order. Its ordered support can be described in \(O(p)\) bits, for instance as a subgraph of a triangulated polygon drawn on the known ordered vertices.

For each internal row the total incoming weight and the total outgoing weight both equal \(h_i\). Each covered position contributes once to each sum. At the initial and final sentinels the net supplies are \(p\) and \(-p\). Thus the ordered support together with the weights outside any undirected forest determines **all** weights: subtract the supplied edge flows and solve the forest by successively eliminating leaves. The recovered sums then give the original permutation.

Write \(J\) for the total weight of the omitted edges when the kept runs form a forest. Supply the choice of forest in \(O(p)\) bits. The omitted weights form a list of \(O(p)\) integers with sum \(J\), giving a description of length \(O(p+p\log(1+J/p))\). Consequently even an adaptive choice of forest and subfamily cannot produce superexponential counting from the raw allowance \(O(p+J)\) in this model. The statement concerns omissions from the whole ordered prefix graph. It gives no lower bound on the cost of a local topological replacement or on the number of auxiliary faces in the native homology certificates.

There is a related geometric obstruction if one inserts a fixed high row between variable low rows and attempts to split each high row between its earlier and later neighbours. Suppose the two common-run ball exchanges at a position \(x\) retain the usual true faces \(Z Z_L(x)q_x\) and \(Z Z_R(x)q_x\), using the same true \(Zq_x\), where \(Z\) is the high row's center. In \(\operatorname{lk}(Z)\) this gives an actual two-edge path from the earlier neighbour direction to the later one through the direction of \(q_x\). On \(h\) distinct such guard directions the paths are internally vertex-disjoint. Every link circuit separating all earlier neighbour directions from all later ones, while avoiding these neighbour directions, must meet every one of the paths. A circuit in the given link thus needs at least \(h\) vertices. In particular a uniformly small difference between the heights of adjacent low rows does not bound this local separation cost when they have a long common span. The assertion prices a separate link cut at a high center and the stated retained faces. It does not constrain simultaneous bulk surgery elsewhere.
