# Four cycle closures preserving a common writing rail

There is a sequence of four cycle-closing writes on the grouped-pole construction that produces a physical copy of $K_{3,3}$. After each write the triangulation is a 3-sphere. The six graph vertices and a seventh spare group remain distinct. A single true edge from $X$ to the sentinel $S$ sees all seven groups in its cyclic link. Every group also retains an incidence with a true writing edge from $q$ to $X$.

The initial 218-tetrahedron sphere contains the tree with edges $03,04,05,14,23$. The four additional edges are as follows. The two lengths count actual triangle faces of the corresponding cap.

| New edge | $q$-cap length | $X$-cap length | Tetrahedra after filling |
| --- | ---: | ---: | ---: |
| 15 | 11 | 4 | 294 |
| 24 | 10 | 5 | 366 |
| 13 | 16 | 7 | 478 |
| 25 | 21 | 3 | 612 |

For each write, choose two distinct $qX$ edges with slit faces $qXZ_i$ and $qXZ_j$. In the original link of $q$, refine along the frontier of the first slit edge so that the frontier becomes a cycle of link edges. Insert a two-tetrahedron pillow between the slit faces. Its central edge joins $Z_i$ to $Z_j$, and the links of $q$ and $X$ become tori. The first cap follows the refined frontier. The second follows a path between the two selected $qX$ directions in the original link of $X$. The pillow identifies these endpoints, and the path is a simple cycle in the link of $X$ when the second cap is attached. The selected paths avoid the $XS$ direction.

The verifier transports every old corner at every group vertex through every refinement and filling. It checks that all descendants of the same group coincide, different groups stay distinct, the new central edge has the prescribed endpoints, and every previously printed pair remains joined by an edge. It verifies both cap cycles on the actual edge identifications, the successive cusp counts, the common rail, and sphere recognition at every completed stage. The face choices in the certificate reproduce all four writes without enumerating paths or searching fillings.

These four closures show that retaining a common rail permits a nonplanar graph of printed edges. An asymptotic counting argument would require cost control for a growing family of distinct graphs. The four cap lengths give no such estimate.

[Verifier](verify_four_cycle_closures_in_one_sphere.py) · [initial face-pairing table and cap flags](fixtures/four-cycle-closure-caps.json) · [grouped-pole construction](multiple-writing-ports-at-one-material-vertex.md)
