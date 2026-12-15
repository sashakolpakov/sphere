# The two ends of the private beta fillings bound an explicit surface product

Let \(p\) be a permutation of \(0,\ldots,k-1\), with \(k\ge1\). There is a \(106k\)-tetrahedron generalized triangulation of the suspension of a closed connected orientable surface \(P\). Removing small open neighbourhoods of the two marked poles gives \(P\times I\). One oriented numerical edge and fixed finite cell marks recover \(p\) in the order prescribed below. The marks can be retained after truncation. This identifies the whole manifold between the two links, including its registration.

Let \(s=(0\ 1\ \cdots\ 2k-1)\), and let \(m\) exchange \(2i\) and \(2p(i)+1\) for each \(i\). With \(b\) the number of cycles of \(s m\), the surface has genus
\[
                       h=(k+1-b)/2.
\]
Both poles are ordinary vertices when \(h=0\). Positive genus gives two marked boundary surfaces after truncation.

## One ball with four actual sockets

Use the fixed private beta filling in the six-group reference stock. Its source has 28 tetrahedra. Keep its six donor columns numbered \(41,0,1,2,3,4\) and two numbered \(11,12\), in all four rows of the 42-column numerical circle. Include the 42 added tetrahedra. Cutting all faces between this set and its complement gives a 102-tetrahedron ball \(B\) with a 16-triangle boundary. The finite verification retains the original orientation and attaching maps of every exposed face. It checks that all edited stock face pairs are internal, then verifies the ball by simplification and three-ball recognition. [Beta substitution](verify_private_torus_fillings.py) · [Relative normalization and recognition](verify_suspension_of_private_fillings.py)

The boundary has four disks, each comprising the four triangles at the end of one donor interval. They are denoted by \(A^-,A^+,B^-,B^+\), at columns 41, 4, 11, 12 respectively. The perimeter of each disk follows the four sides of the short polar circle. The table describes the intersections of their perimeters in the normalized ball. The poles \(Q,D\) remain distinct.

| Two disks | Their shared perimeter path from \(Q\) to \(D\) |
|---|---|
| \(A^+,B^-\) | one edge |
| \(B^+,A^-\) | a second edge |
| \(A^-,A^+\) | three edges through its own copies of \(V,U\) |
| \(B^-,B^+\) | three edges through its own copies of \(V,U\) |

These paths have disjoint interiors. Nonconsecutive disks meet only at the two poles. Each disk is the original fan of four triangles about its station tip. Thus the boundary sphere consists of four disks between successive \(Q\)-to-\(D\) paths. Its middle circle meets the two long paths in the midpoints of their \(VU\) edges, the other paths in their edge midpoints, and crosses each panel once. Each panel is a suspension of that crossing arc, with the two given polar endpoints. Choose its parametrization using the disk centre and the four ordered parameter sides. Equivalently choose the two straight segments from the centre to the marked perimeter midpoints and extend on each half-disk. This uses the same parametrization on both copies of any panel that will be glued. Alexander extension across \(B\) exhibits it as the suspension of a quadrilateral disk relative to all four parametrized panels. This identification does not require modifying the actual triangulation inside the ball.

## Closing the numerical circle

Use a nine-column period to keep closed job neighbourhoods disjoint. Group \(i\) occupies the six-column window \(9i-1,\ldots,9i+4\) at its \(A\) end and the two-column window \(9p(i)+5,9p(i)+6\) at its \(B\) end, cyclically. The lone spare column \(9j+7\) in period \(j\) is the join of the short four-cycle with one numerical edge. This four-tetrahedron ball has two panels with common perimeter formed by one direct \(QD\) edge and the opposite three-edge path. With the same panel convention it is the suspension of a bigon disk.

One can assemble the stock directly from normalized balls. For \(j=0,\ldots,k-1\), glue the \(A^+\) panel of ball \(j\) to the \(B^-\) panel of ball \(p^{-1}(j)\). Insert a spare-column ball between the latter ball's \(B^+\) panel and the \(A^-\) panel of ball \(j+1\) modulo \(k\). All gluings follow the numerical circle forward, matching the same polar row and polar corners. The tetrahedral facet map exchanges local corners 1 and 3. This is also the padded four-page stock with all relative beta substitutions performed. The count is \((102+4)k\). Disjoint interiors of the normalized pieces are part of the construction, including when the two adjacent panels belong to one piece.

The panel identifications preserve the suspension coordinate. Consequently the entire quotient is the suspension of a closed polygonal surface built from \(k\) quadrilaterals and \(k\) bigons. Each polygon has the orientation from its four-row ball and the marked order \(Q,D\). Adjacent polygons induce opposite orientations on a shared edge. Connectivity follows along the numerical circle. At each surface vertex the incident sectors form one cycle, since they follow the sectors of the associated true polar path. In particular the long-path midpoints form a single vertex on the common \(VU\). At a direct-path midpoint the walk entering at any numerical window continues at the outgoing side of its mate, then at the next incoming window. Its cycles are exactly those of \(s m\). There are \(1+b\) vertices, \(3k\) edges and \(2k\) faces. Euler characteristic gives the formula. These cell counts and proofs apply when polygon corners coincide in the quotient.

## Reading and a local cutting constraint

Retain the panel interfaces as marked faces and distinguish packet balls from spare columns. In each packet mark the two surviving sector flags at \(VU\), one in each window. Their numerical sequence alternates \(A_j\) with the \(B\) flag belonging to packet \(p^{-1}(j)\). An origin and direction on the numerical edge give the absolute indexing. For each marked \(A\) flag, the connected packet cut out by the marked faces leads to its \(B\) flag. This uses a finite palette independent of \(k\). Alternatively, the old \(DU\) row has one stationary angular interval through each of these same panel windows. The subdivision convention keeps a copy of the original mesh and marks behind a collar if desired. [Numerical receipt of the private filling](verify_private_torus_fillings.py)

In a quadrilateral the two long-path midpoints occur at opposite corners \(x_A,x_B\), separated on both sides by short-path midpoints \(d_1,d_2\). A full product cut on the dual diagonal \(d_1d_2\) separates the two numerical corners within this ball. A cut confined to the \(Q\) half of the suspension leaves a route between the two \(DU\)-side sockets in its \(D\) half. This distinction matters for any subsequent cut intended to retain the registered pairs.

Run the verifier with Regina available by typing `python worklogs/verify_suspension_of_private_fillings.py`. It checks the reference piece once and assembles examples of genera zero, one and two, testing their two actual links and all marked numerical positions. For each new width the proof uses the same relative ball. The product identification alone supplies no sphere filling for the positive-genus inventory.
