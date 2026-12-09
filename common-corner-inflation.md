# A shared triangular face after a linear-size replacement

Suppose several oriented one-vertex triangulations have the same full oriented link $L$ on $12n$ darts. A chosen completion partitions the $4n$ link triangles into $n$ groups of four, the corners of its tetrahedra. For any two completions there is a set $S$ of link triangles containing exactly one member of every group in both partitions. Indeed the bipartite multigraph of the two partitions has an edge for each link triangle joining its groups, and is 4-regular. Hall's condition follows by counting the four incident edges per vertex. A perfect matching gives $S$.

Fix one reference completion and a set of $H$ other completions on the same labelled link. The reference partition has $4^n$ choices of $S$. One of these is a transversal also for at least $H/4^n$ of the others. Choose one of the three darts in each selected triangle, once and for all in the common link. An oriented corner triangle with one of its side darts specifies a unique positive frame of its parent tetrahedron. Thus every retained realization has one framed corner per tetrahedron, and all the selections agree on $L$.

We give a 71-tetrahedron substitution for a positively framed tetrahedron. It preserves its parameterized boundary and ambient topology. After substituting in every tetrahedron, all retained realizations have the same full oriented link, including a common, fully parameterized triangular face occurrence incident to distinct tetrahedra. The initial full link and the selected corners and darts determine the new marked link. [Construction and finite checks](verify_common_corner.py)

## The tetrahedral ball

Name the outer tetrahedron's corners $0,1,2,3$, with 0 the selected corner in its chosen frame. Put a smaller concentric tetrahedron inside it, with vertices $r_0,r_1,r_2,r_3$. The region between their boundaries consists of four triangular prisms. Triangulate them as follows.

* In the radial quadrilateral at outer edge $ij$, introduce its center $q_{ij}$ and cone the four boundary edges to that center.
* In the prism at outer face $F$, introduce its center $p_F$ and cone its entire triangulated boundary to that center. Its two triangular caps stay unsubdivided. Its three quadrilateral sides now have four triangles each.
* Retain the inner tetrahedron. There are $1+4(2+3\cdot4)=57$ tetrahedra and 14 interior vertices.

This shell is equivariant under every permutation of the four outer corners. For example, homotheties and barycentres give the construction in an ordinary geometric simplex. Its boundary is precisely the original tetrahedral boundary.

Use 13 one-tetrahedron arches to merge all interior vertices into one. First merge $r_0$ with $r_1,r_2,r_3$, using respectively the faces $r_0r_1r_2,\ r_0r_2r_3,\ r_0r_1r_3$. Next, for $i<j$ merge $q_{ij}$ with $r_i$ using $q_{ij}r_ir_j$. For each $F=\{i,j,l\}$ with $i<j<l$, merge $p_F$ with $r_i$ using $p_Fr_ir_j$. These 13 faces are distinct and have only interior corners. Finally perform an arch on the face $0\,q_{01}\,p_{012}$, merging $0$ with $q_{01}$. Its third corner $p_{012}$ is another occurrence of the already merged interior vertex. The two selected endpoints are still distinct immediately before each arch. [Actual arch face identifications](sphere-reduction.md)

To prove that the resulting block $K$ is a ball, first cap the shell by a single tetrahedron attached along its four boundary faces. This gives $S^3$. Each of the 14 arches lies on the shell side and is now an arch in a closed manifold, with the same distinct selected vertices. Hence the capped result is still $S^3$. Its four original boundary vertices are distinct, and the four triangles of the interface still form an embedded PL sphere. The PL Schoenflies theorem gives a ball on the $K$ side. Its boundary is still the original parameterized tetrahedral boundary, so a boundary-prescribed homeomorphism extends over $K$. Replacing tetrahedra by $K$ preserves the ambient space even when some exterior faces or edges are identified. [Three-dimensional PL Schoenflies theorem](https://sschleimer.warwick.ac.uk/Teach/2018_3MFDS/References/Cassons_notes.pdf#page=7)

The resulting $K$ has 71 tetrahedra and four vertices, all on its boundary. Its four corner links are disks whose boundaries each consist of the three original sides. Their numbers of triangles in frame order are $239,15,15,15$. The finite verifier checks the boundary incidences, ball recognition and disk types.

## Why the complete links and their face marks agree

At an unselected corner these 14 arch operations leave its entire link patch untouched. The first 13 sites involve no outer corner, and the last involves only outer corner 0. In particular at each of the other corners the disk of the initial symmetric shell, including all three individually parameterized boundary sides, survives. Restricting shell symmetries to corner links shows that any requested orientation-preserving cyclic identification of an old unselected triangle extends over that disk. It does not depend on where the selected corner is in the same parent tetrahedron.

At a selected corner the same framed 239-triangle disk is used in every realization. The selected triangle and its marked dart determine the correspondence of its three boundary sides and its full local frame. Isomorphisms of the original common oriented link extend separately over every replacement disk. The extensions agree over their boundary sides because these sides are still the old link sides with the old gluing. Thus the new full oriented link is common.

All four corners of the final arch tetrahedron, number 70 in the constructor, are identified with the selected local corner 0. Its face opposite 0 is paired with a face of the distinct tetrahedron 3. All six corner-side darts on the two sides of this pairing lie in the interior of the selected link disk, with their positions fixed by its marked frame. To specify one common face after all substitutions, choose any one member of $S$ and use this occurrence in its replacement. The raw attachment map and local orientation are then identical for all retained realizations. This includes the complete face data needed to form a parameterized connected sum.

## Counting images and applications

An output with $71n$ tetrahedra has $142n$ unoriented face pairings. Mark those that cross between replacement blocks, including any pair arising from an original self-gluing. Cutting exactly these pairs recovers $n$ separate blocks, since each $K$ has connected internal dual graph. Each block has its four unsubdivided boundary triangles forming an honest tetrahedral boundary with four distinct vertices. Replacing its interior by one simplex preserves the remaining boundary charts, recovering the original up to isomorphism. No ordering or pairing of blocks is extra data. Thus any output has at most $2^{142n}$ possible unmarked inputs. On fixed link darts, an additional loss of at most $12n$ suffices on forgetting the link identification, because the link is connected and a combinatorial automorphism is determined by its action on one dart.

For the cyclic mixed links take even $k$ and $n=3k$. Use the unique sphere as reference and only the two-colored fixed-point-free sheet involutions as alternatives. There are $H=k!/(k/2)!$ alternatives on the prescribed labelled link, all of homeomorphism type $\#^{k/2}(S^2\times S^1)$. The same marked link after this replacement therefore has a sphere triangulation and at least
\[
 \frac{k!}{(k/2)!\,4^{3k}\,(36k)\,2^{426k}}
   =\exp\!\left(\tfrac{k}{2}\log k+O(k)\right)
\]
distinct oriented triangulations of that nonspherical manifold. These triangulations all have $213k$ tetrahedra and a shared fully marked face. This gives a common site at which further parameterized sphere summands can be attached. [Mixed cyclic links and their topology](mixed-cyclic-links.md)

### An explicit transversal for the mixed family

An alternative keeps a slightly smaller factorial subfamily and specifies the new common link without a pigeonhole choice. In every two-sheet part use the color matching $C_i$ to $D_j$ in the notation of the mixed-link classification. For every sheet select the three triangle types **0, 5 and 8**, marking their first darts **0, 15 and 24**. Here triangle type is $\lfloor x/3\rfloor$ for dart $(i,x)$. Reindexing sheets does not change the set of all lifts of a given triangle type.

In the sphere the four corner types of every tetrahedron project to one of the rows $\{0,1,2,3\}, \{4,5,6,7\}, \{8,9,10,11\}$. Indeed, forgetting sheets is bijective on each tetrahedral orbit. In a two-sheet part of the chosen color the projected rows are $\{0,4,9,10\}, \{2,6,8,11\}, \{1,3,5,7\}$, each occurring twice. They are obtained by enumerating the orbits of the two explicit permutations $b,u$ on the 72 darts of that part. Every row in both lists contains exactly one selected type. Therefore the chosen triangles work simultaneously for every fixed-point-free involution of this color.

Use triangle 0 of sheet zero for the external face mark. Forming the substitution on the explicit sphere closure gives the common enlarged marked link directly. There are $k!/(2^{k/2}(k/2)!)$ alternatives before quotienting, with the same leading logarithmic rate as above. An explicit lower bound on their distinct outputs is this number divided by $(36k)2^{426k}$. [Transversal and tetrahedral orbit check](verify_common_corner.py)

For $k=2$, the end-to-end construction builds an actual 426-tetrahedron sphere and a 426-tetrahedron triangulation of $S^2\times S^1$. The program verifies one vertex in each, integral homology 0 and $\mathbb Z$, and equality of the full oriented link tables including the ordered darts of face 70/0. The two realizations supplied to the construction are selected by the exact mixed-family classification. [End-to-end examples](mixed_inflation_examples.py)

~~~sh
python3 -B verify_common_corner.py
python3 -B mixed_inflation_examples.py
~~~
