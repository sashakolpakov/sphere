# Why disjoint trade blocks need cross-block tetrahedra

Fix a missing rainbow tetrahedron in the [rooted random model](rooted-random-fillings-and-the-balanced-sphere-count.md). Take \(B\) prescribed four-partite blocks, each consisting of the four root vertices and at most \(k-1\) further labels in each class. Outside the root labels the blocks are disjoint in each class. Retain independently with probability \(p\) every nonroot tetrahedron lying entirely inside a block. A proposed sphere may use tetrahedra from any number of blocks, identify source vertices and pair tetrahedron faces from different blocks.

For \(k\to\infty\) and \(kp^2=o(1)\), the probability of any such sphere witness is at most an absolute constant times

\[
 B(k^5p^{11}+k^3p^9)
 + B^2(k^3p^7)^2
 + B k^3p^7(kp^4+k^2p^6+k^3p^7).
\]

For \(B=O(n/k)\), \(p=n^{-2/7}/L\), \(L\to\infty\), \(L=n^{o(1)}\), the probability is \(o(n^{-4/7}L^{-23})\) whenever \(k=o(n^{5/14}L^{-9/4})\). This includes \(k=\lceil64/p\rceil\) and every \(k\le n^{5/14-\varepsilon}\) for fixed \(\varepsilon>0\). It is below the [nonstacked benchmark](first-nonstacked-random-sphere-fillings.md), even though the event here allows all sphere domains. The experiment in the full host can use additional tetrahedra whose labels come from different blocks. The estimate concerns supports lying in the union of the prescribed blocks.

## A planar patch with nonzero boundary degree

In a true sphere domain take the link of its root vertex of colour A. This is a balanced simplicial two-sphere, and its triangles map injectively to triples of host labels, because the tetrahedron images are distinct. Remove its root triangle, leaving a disk. Every remaining triangle belongs to a unique block, since its three labels cannot all be the root labels. Split the disk along edges of differently assigned triangles and separate the resulting pinches at vertices. The connected pieces are orientable planar triangulated surfaces with boundary. For example, planarity follows by shrinking each piece slightly inside the original two-sphere and separating its distinct sectors in every original vertex disk. Take the orientation induced by the link.

Every resulting boundary edge has both labels on the three-vertex perimeter \(C\) of the virtual root triangle. Along an inter-block edge this follows from disjointness of the outside labels. The signed boundary of each piece maps to an integral 1-cycle in \(C\), hence to an integer times its oriented perimeter. On adding these integers over all pieces, internal edges cancel and the original boundary has degree one up to sign. At least one single-block piece has nonzero total boundary degree.

Let this piece have \(f\) triangles, \(b\) boundary edges and \(j\) interior vertices. Every edge type of \(C\) occurs on its boundary. A triangle incident to such an edge must have a nonroot label of the third colour, since the root tetrahedron is absent and the link triangles map injectively. That vertex is interior because every boundary vertex has a root label. Hence \(j\ge3\), one vertex for each colour. Euler's formula gives

\[
                      f=2j+b-2\chi\ge2j+b-2.
\]

Each boundary component has length at least three. Its edges are distinct physical edges of the original simplicial sphere: a cut edge has different block assignments on its two sides or only one incident triangle before the cut. Splitting a vertex creates no new edges. A two-edge boundary component would therefore require parallel original edges, and a one-edge one would require a loop. If \(b=4\), there is just one boundary circle. A closed four-step walk in a three-cycle has winding zero, since its oriented step sum is an even multiple of three of absolute value at most four. Thus \(b=3\) or \(b\ge5\).

For \(b=3\) the piece is a disk. Its three boundary colours are distinct by nonzero winding and simpliciality. Capping it with the root triangle gives a balanced simplicial two-sphere. The vertex splits cannot create repeated edges or repeated faces, and a triangle already spanning the boundary would have all three root labels. At least two vertices occur in each colour. Exactly six vertices give the octahedral sphere, since a class of size two suspends the link on the other colours. Seven vertices are impossible: their classes would have sizes \(3,2,2\), and deleting one suspension pair would leave a bipartite triangulated circle with unequal class sizes. Consequently \(j=3\) in the octahedral case and \(j\ge5\) in every other case with \(b=3\).

The number of rooted planar patch types with \(f\) faces and their colourings is at most \(C_0^f\) uniformly in the boundary lengths and the number of components of the boundary. Indeed, cap the boundary circles in the sphere complement and use the connected planar graph of the piece as a planar map with at most \(3f\) edges. Mark the capped faces and record the three vertex colours. Rooting at a dart overcounts by at most \(6f\). Standard rooted planar-map enumeration is exponential in the number of edges. [Tutte, *A census of planar maps*](https://doi.org/10.4153/CJM-1963-029-x)

For each type all boundary labels are forced by their colours and the root. There are at most \(k^j\) choices of interior labels. Each valid assignment requires exactly \(f\) distinct sampled tetrahedra. If \(b=3\) and the cap is not octahedral, summing with \(j\ge5\), \(f=2j+1\) costs \(O(k^5p^{11})\) per block. For \(b\ge5\), using \(j\ge3\), \(f\ge2j+3\) costs \(O(k^3p^9)\): bound by the geometric sums over \(j\) and \(f-2j-3\), using \(C_0^2kp^2=o(1)\). An octahedron without the root face costs \(O(k^3p^7)\) in one block. Its three opposite vertices have nonroot labels, because identifying them with their same-colour root vertices would repeat a triangle image.

## Two root links

Apply this argument to root vertices A and B. The event that either uses a nonoctahedral nonzero-degree patch costs \(O(B(k^5p^{11}+k^3p^9))\). Otherwise both links have octahedral patches. For patches supported in different blocks the sample sets are disjoint and the union bound gives \(O(B^2(k^3p^7)^2)\).

For a common block first expose the seven tetrahedra witnessing the A-octahedron. A B-octahedron needs one new-colour-A partner of the A root and partners in classes C and D. If its C and D partners both agree with the exposed partners, any A-partner choice requires four fresh tetrahedra. If one of C,D differs, the B patch shares at most one sampled tetrahedron with the A patch, so it needs at least six more. If both differ, it needs all seven. These choices cost \(O(kp^4+k^2p^6+k^3p^7)\). This proves the probability bound. Substitution gives the claimed scale: the different-block octahedral term is \(O(n^2 k^4p^{14})\); the remaining monomials are polynomially smaller than the benchmark even at \(k=n^{5/14}\), since \(L=n^{o(1)}\).
