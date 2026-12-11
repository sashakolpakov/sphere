# Fundamental groups of the fresh-address minority model

For a connected table in this model there is a simple sphere test. Form three monochromatic ribbon submaps on one common vertex set. The table gives \(S^3\) exactly when these submaps are planar and their component incidence graph is a tree. More generally every closed manifold in the family is a connected sum of copies of \(S^2\times S^1\), and the cycle rank of the incidence graph gives their number.

## Recovering the entire input from the chamber graph

In the gauge with the reference row equal to the identity, an untouched site's three other rows all equal its old successor \(\sigma(x)\). At a switched site exactly one row equals \(\sigma(x)\); the two equal rows point to \(\sigma(y)\) for the other end \(y\) of the pair. Read the single value at each nonconstant site, then invert the recovered permutation \(\sigma\) to recover every partner. The single row also gives its minority colour. Thus all clocks and coloured matches survive up to simultaneous renaming. For one connected uncoloured output there are at most 24 choices of the colour order at a root tetrahedron and two choices of black shore. Propagating the colour order globally and using the reference row to identify the shores yields at most 48 isomorphism classes of inputs. Equivalently the four coloured involutions define a transitive action of the free product of four involutions on the chambers. Identifying such an action amounts to conjugating a point stabilizer. This accounts for subgroup conjugacy without counting the same triangulation once for every numbering of its stations.

The [native verifier](verify_minority_address_charts.py) checks the inverse under random site renaming, computes all four link genus sums, and compares the free rank and sphere test with Regina on connected manifold cases. Its 596 tables include singular and disconnected instances.

## The common rotation and the vertex links

On \(n\) sites let \(\tau_i\), for \(1\le i\le3\), be products of disjoint transpositions with pairwise disjoint supports. Put \(\tau=\tau_1\tau_2\tau_3\). The four black-to-white matchings are \(p_0=1\) and \(p_i=\sigma\tau\tau_i\), with compositions evaluated right to left. Relabel the white sites by \(q^{-1}\), where \(q=\sigma\tau\). The rows become
\[
                     p'_0=q^{-1},\qquad p'_i=\tau_i .
\]
The cycles of \(q^{-1}\) are the oriented circles used below. Their number is \(v\). Put a vertex disk at each circle. For each transposition of \(\tau_i\) attach an untwisted ribbon band of colour \(i\) at its two occurrences. Take \(M_i\) to consist of **all** vertex disks and just the colour-\(i\) bands. Let \(c_i,g_i,e_i,f_i\) be respectively the component count, total capped genus, number of bands and boundary count of \(M_i\). Sites outside its bands simply mark positions on the disk rims. Then
\[
                 f_i=\#\operatorname{cyc}(q^{-1}\tau_i),\qquad
                 v-e_i+f_i=2c_i-2g_i .
\]
The full-support blocks in this normalization are precisely quartic melonic bubbles. Their coloured-map representation is established in the literature. [Bonzom, Lionni and Rivasseau](https://arxiv.org/abs/1508.03805)

Construct the incidence graph \(I\) with one node for each vertex disk, one node for each monochromatic component of each colour, and an edge from each disk to its own component of each of the three colours. Write \(I_{ij}\) for the part retaining all disks and just colours \(i,j\). It has \(2v\) incidence edges and \(c_{ij}\) connected components, where \(c_{ij}\) counts the orbits of \(q,\tau_i,\tau_j\). In a connected table \(I\) is connected.

For the \(0ij\) residue its connected components are exactly these \(c_{ij}\) orbits. Indeed the two-step walks on the black shore give \(\tau_i q^{-1}\) and \(\tau_i\tau_j\). The latter makes each individual \(\tau_i\) or \(\tau_j\) step available on its own support. Thus the same orbits are closed under \(q\) and both involutions. The Euler characteristic of the residue surfaces, computed from their two-colour circuits, is
\[
         f_i+f_j+\#\operatorname{cyc}(\tau_i\tau_j)-n
        = f_i+f_j-e_i-e_j .
\]
All links are orientable by bipartiteness. Consequently their total genus for this residue is
\[
          g_{0ij}=g_i+g_j+v-c_i-c_j+c_{ij}
                  =g_i+g_j+\beta_1(I_{ij}).
\]
The \(123\) residues are spheres: an unused site gives two triangles, while an individual transposition gives four triangles with six edges and four vertices. A connected table therefore gives a closed three-manifold precisely when each \(g_i=0\) and each \(I_{ij}\) is a forest.

## Three families of punctured surfaces give the group

Use the dual two-skeleton of the coloured triangulation. Its graph is the four-colour matching graph, with one disk for each two-colour circuit. For a closed manifold the remaining dual three-cells preserve its fundamental group. Collapse the disjoint \(123\) subcomplexes. Each is a sphere and collapsing it induces an isomorphism on fundamental groups. The remaining graph consists of the oriented circle arcs from \(s\) to \(q^{-1}s\), with the two sites of each transposition identified. These arcs are precisely the surviving 0-edges. The \(0i\) relators follow the arcs with the \(\tau_i\) transition at each arrival.

Expand each identified pair back into an interval connecting its two original marked occurrences. The added intervals form a disjoint forest and can be contracted again. Lift every relator across the corresponding interval when its transition switches the two occurrences. Now all relator disks of type \(i\) use just the base circles and the colour-\(i\) connecting intervals.

To see what this part of the presentation represents, give each base circle a small annulus. On its outer rim attach the colour-\(i\) bands, and cap each resulting outer boundary walk with a disk. The resulting orientable surfaces \(S_i\) are the capped monochromatic ribbon surfaces with one open disk removed per original vertex disk. Their inner boundary circles are the original base circles. Relative to those circles, the annuli and bands retract to the base circles and their connecting intervals, and the capping disks attach by exactly the lifted \(0i\) words. Thus the group of the table is the group of the union of the three families \(S_i\), with all three occurrences of each base circle glued together. This is the specific surface realization of the rim presentation. A related graph-and-circuit presentation occurs in the repository's [block registration construction](sphere-cuts-that-preserve-block-registrations.md).

## Every base circle dies in the manifold group

Assume all links spherical. Every \(S_i\) component is genus zero, and its boundary words, after transport to a basepoint, have product one with appropriate orientations. In particular if all but one of its boundary classes are trivial in the ambient group, the remaining one is trivial too.

Suppose some base-circle classes still need to be killed. Restrict the forest \(I_{12}\) to the remaining disk nodes, their incident edges and the adjacent component nodes. Each remaining disk node has degree two. Every nonempty component of this finite forest has a leaf, necessarily a monochromatic component node. The corresponding punctured sphere contains exactly one remaining boundary class. Kill this class by its peripheral relation and repeat. This uses only two colours and kills every base circle, including when \(I\) itself has cycles.

A graph-of-spaces presentation on \(I\) now gives
\[
                       \pi_1(M)\cong F_{\beta_1(I)},\qquad
               \beta_1(I)=2v+1-c_1-c_2-c_3 .
\]
More explicitly, insert a cylinder from each boundary circle to its disk node. These collars give the same homotopy type. Killing all base circles kills the groups of the genus-zero surface components as well. In van Kampen's presentation relative to a spanning tree all edge identifications then become trivial, leaving just the stable letters of the edges outside the tree. The preceding peeling argument proves that this quotient is the original group.

By prime decomposition and the sphere theorem, an orientable closed manifold with free group of rank \(r\) is a connected sum of \(r\) copies of \(S^2\times S^1\), with \(S^3\) at rank zero by Poincaré. Indeed all prime factors have free groups. An irreducible prime with infinite group is aspherical and its fundamental class in degree three excludes a free group. A finite free group is trivial. [Aschenbrenner, Friedl and Wilton, *3-Manifold Groups*](https://www.maths.gla.ac.uk/~mpowell/Aschenbrenner-Friedl-Wilton-3-manifold-groups-final-version-031115.pdf)

Thus for connected inputs planarity of the three monochromatic submaps and the single tree test on \(I\) are necessary and sufficient for \(S^3\). For sufficiency, a tree automatically gives all the required two-colour forests. Every rank occurs: take a wedge of \(r\) graph triangles at a vertex, colour each triangle's three edges differently, and take any rotations. Each two-colour subgraph is a forest and the incidence graph has cycle rank \(r\).

## Consequence for counting sphere outputs in this family

There are at most exponentially many unlabelled sphere tables in the number of sites. Root the incidence tree at a disk node. At each child component store its rooted plane monochromatic map, marking its parent vertex by a rooted corner when the map has edges. Its other vertices can now be visited in a deterministic order. Their child components are specified in colour order. An isolated disk component has a single constant-size description. Rooted plane maps cost \(O(e+1)\) bits each by the plane spanning tree and noncrossing complementary-edge encoding. The total component and edge counts are \(O(n)\).

At a disk node recover the full cyclic rotation from the three monochromatic rotations by a three-letter shuffle word, together with one starting corner in each nonempty cyclic list. The starts cost \(O(1+d)\) bits in total at a degree-\(d\) node, since each list of length \(a\) contributes at most \(\log_2(a+1)\) bits apart from delimiters. Sites unused by every transposition are inserted by a stars-and-bars word of total length \(O(n)\). This recovers \(q,\tau_i\) up to a common relabelling and hence recovers the table. A single disk with no bands is covered by recording its cycle length separately. Named-site histories can be substantially more numerous. The bound concerns the actual tables built with disjoint fresh pairs.

## Forests of overlapping transpositions and the first extra relators

In the normalized table \((q^{-1},\tau_1,\tau_2,\tau_3)\) allow two colours to use the same site. Let \(D\) be the edge-coloured multigraph on sites with an edge for each transposition, counting repeated edges of different colours separately. The classification and the exponential sphere count above continue to hold when \(D\) is a forest.

Indeed every component of the union of any two edge colours is an alternating path or a singleton. The product of the two involutions is one cycle on each path's sites, as one sees by traversing the two parity classes in opposite directions. It has \(n-e_i-e_j\) cycles and its orbits contain each individual transition. This proves the same \(0ij\) link formula. The \(123\) matching graph on each tree is connected: a leaf has a fixed colour, which connects the two shores at that site, and both lifts along each tree edge then carry this property to its neighbour. The total Euler characteristic in this residue is \(2n-2|E(D)|=2c(D)\), so every component is spherical. After the residue collapse each component of \(D\) can be expanded back to its own tree. The lifted \(0i\) word traverses the corresponding edge of that tree whenever \(\tau_i\) moves a site. The surface and peeling proofs are unchanged. For counting, a cyclic three-colour shuffle can now combine consecutive occurrences of different colours at one site. There are at most three occurrences per site and the choices of cuts or coalescences cost \(O(n)\) bits.

For general \(D\), suppose separately that the \(123\) residues are spheres and correspond bijectively to its connected components. On a closed-manifold table the rim presentation still collapses all vertices of each component of \(D\) to a single point. Expand one spanning tree per component. Equivalently, start with the three families of punctured surfaces as above, include every transposition interval, and quotient their fundamental group by the normal closure of all cycles in \(D\). In fact choose a spanning forest in \(D\), collapse it, and kill its remaining connector loops. This gives precisely the previous rim relators at the collapsed component vertices. If \(D\) has cycles this step can provide genuine additional relators. Each alternating square on distinct sites is one elementary example of a possible connector-cycle word. Its effect on other link genera and on the final group depends on the global rotation.

### Square relators of one pair of colours

Suppose each component of \(D\) is a singleton, a single edge, or a four-cycle on distinct sites alternating colours 1 and 2. The \(123\) residue of such a square is connected because colour 3 fixes its four sites. Its Euler characteristic is two: the three pair permutations have two cycles each on the four sites. Each residue is thus a sphere.

The unions of colours \(1,3\) and \(2,3\) on sites are forests. On a closed-manifold output their uncorrected link formulas give \(g_1=g_2=g_3=0\) and both \(I_{13},I_{23}\) forests. The single forest \(I_{13}\) suffices for the peeling argument. In particular every original base circle already dies in the **unquotiented** union of punctured surfaces. That group is exactly \(\pi_1(I)\) before adding the square relators.

Write \(v(s)\) for the base disk of site \(s\) and \(C_i(s)\) for its monochromatic component of colour \(i\). A connector \(s\!\xrightarrow{i}\!t\) projects to the length-two incidence path \(v(s),C_i(s),v(t)\): after its boundary circles die, that planar surface has trivial image in the group. A square \(a\!\xrightarrow1\!b\!\xrightarrow2\!c\!\xrightarrow1\!d\!\xrightarrow2\!a\) therefore adds the explicit relator
\[
 v(a), C_1(a), v(b), C_2(b), v(c), C_1(c), v(d), C_2(d), v(a).
\]
For the subgraph \(I_{12}\) suppress its degree-two disk nodes. The result is a bipartite multigraph \(K\) on the components of colours 1 and 2, with one edge for each base circle. The displayed word runs around exactly four such edges, allowing repetitions and reversals. Fill each of these quadrangle walks by one cell to get \(K^\square\). For a connected closed-manifold output the answer is
\[
         \pi_1(M)\ \cong         \Bigl(*_{A\in\pi_0(K^\square)}\pi_1(A)\Bigr)
                 *F_{\beta_1(I)-\beta_1(I_{12})}.
\]
Indeed the attachments all lie in the components of \(I_{12}\), and extending a spanning forest of that subgraph to a spanning tree of \(I\) gives exactly the displayed free factor. Thus once the link tests hold, this particular extension is a sphere precisely when its filled quadrangle components are simply connected and the displayed free rank is zero.

For pure colours 1 and 2, meaning \(\tau_3=1\), there is an unconditional sphere test requiring only these two local genera and the displayed quadrangle group. Each colour-3 component is its one disk, so \(I_{13}\) and \(I_{23}\) are forests, and adding colour 3 gives no extra free rank. Even before establishing that the \(012\) links are spheres, truncate all vertices in the coloured pseudomanifold. The result \(W\) is a compact orientable three-manifold with boundary the vertex links. Each bicoloured edge link was already a circle. The ordinary dual two-skeleton computes \(\pi_1(W)\), as is seen by removing collars from the truncated tetrahedra. The \(123\) residues are known spheres and their collapse in this two-skeleton remains legitimate.

If \(M_1,M_2\) are planar, the same peripheral peeling in \(I_{13}\) now gives \(\pi_1(W)=\pi_1(K^\square)\) for a connected table. If this group is trivial then \(H_2(W,\partial W)\cong H^1(W)=0\) and \(H_1(W)=0\). The pair sequence yields \(H_1(\partial W)=0\), so every orientable boundary component is a two-sphere. All vertex links are therefore spherical. Capping recovers the simply connected \(S^3\). Conversely an \(S^3\) table has both monochromatic genera zero and the quadrangle group trivial by the preceding theorem. This avoids any independent test on its remaining residue. The same truncation argument works with a nontrivial third colour whenever planarity and an unaffected incidence forest already give the displayed trivial group for \(W\).

### Every oriented closed triangulation has a pure-square subdivision

The pure two-colour square extension contains a uniform subdivision of every oriented closed triangulation. In each old triangle of \(T\), join its centre to its three edge midpoints. This divides the original triangle into three quadrangles. Their vertices have two types: old vertices and face centres give one shore, and edge midpoints give the other. Cone the four sides of each quadrangle to its own centre, then cone each old tetrahedron's triangulated boundary to its own centre. With \(N\) old tetrahedra there are \(6N\) quadrangles, \(24N\) quadrangle-side occurrences and \(48N\) small tetrahedra. These are parameter-simplex subdivisions and agree through every old gluing.

A small tetrahedron consists of a quadrangle centre, the two opposite-type endpoints of one quadrangle side, and an old tetrahedron centre. Use these as its four colours. Its site is the quadrangle-side occurrence, with one small tetrahedron on each side of the old face. Global orientation gives one black and one white at each site. The matching opposite the old tetrahedron centre exchanges those two banks, so \(p'_3=1\). Opposite an endpoint one moves to the other side of the same quadrangle incident with the retained endpoint. Thus rows \(1,2\) exchange successive sides in alternation around each private four-cycle. Opposite the quadrangle centre one moves to the next quadrangle in the incident three-dimensional sector at the common physical side edge. These corner maps give the remaining permutation \(q^{-1}\). In particular the pure-square table is the stated subdivision of \(T\) itself.

The original face table can be recovered with a fixed palette. Distinguish old vertices from old face centres on their common shore. Save and unjoin every face of colour 3, including pairings between different boundary triangles of the same old tetrahedron. The remaining components are exactly the coned triangulated parameter tetrahedra: every interior face pairing of one such cone was kept and every pairing between its boundary occurrences was cut. Its four old corner occurrences are now distinct. Each old face is read at its marked face centre, with the three adjacent quadrangle centres recovering its three corner quadrangles. For each of these quadrangles choose a boundary triangle containing its old corner. Transport the three chosen corner occurrences through their saved colour-3 maps. They specify the neighbouring component, the particular old face in its parameter chart and the image of each of the three corners, hence the whole coarse gluing. The same prescription applies if the neighbour is the same component or the three corners have equal true names after regluing. Consequently the square extension has the full topological range of oriented closed three-manifolds with linear size overhead, and sphere growth in that extension is equivalent at this scale to sphere growth in general.
