# Counting sphere triangulations with three linear forests

Take three forests of paths on the same set of sites. Their **component sets** determine one group. The orders of the sites along the paths enter a separate system of linear equations over the two-element field. When the group is trivial, every solution of the equations gives a sphere triangulation with an explicit inverse. The construction includes the triangular spines of every nontrivial dipole-free sphere crystallization. We give the count for any number of rows, then specialize the inverse to three.

## The square complex and its group

Fix a cycle of distinct rows indexed by integers modulo \(r\), where \(r\ge3\), and a set \(V\) of \(n\) sites. For each row interval \(i,i+1\) choose a linear forest \(F_i\) on \(V\) in which every component has at least two vertices. Write \(p_i\) for the number of components, \(C_i(v)\) for the component containing \(v\), and
\[
                  f=rn-\sum_i p_i.
\]
Take the complete bipartite graph on the rows and sites. For every physical edge \(vw\) of \(F_i\) attach one square with boundary \(i,v,i+1,w\). This gives exactly \(f\) squares, each with four distinct corners. At row \(i\) the link is the multigraph \(G_i=F_{i-1}\cup F_i\) on \(V\), keeping the two edge colours distinct. Require each \(G_i\) connected. At site \(v\) the link is the row cycle with \(\deg_{F_i}(v)\) parallel edges in its \(i\)-th interval.

Choose \(v_*\in V\). The fundamental group has the following presentation, in which products follow the cyclic row order beginning at row zero:
\[
 \left\langle z_{i,C}\ (C\in\pi_0 F_i)\ \middle|
 z_{i,C_i(v_*)}=1\ (i\in\mathbb Z/r),\quad
 z_{0,C_0(v)}z_{1,C_1(v)}\cdots z_{r-1,C_{r-1}(v)}=1\ (v\in V)
 \right\rangle .                                                   \tag{1}
\]
Collapse the spanning tree of all spokes at row zero together with all spokes at \(v_*\). Write \(x_{i,v}\) for the row-to-site edges after collapse. A square identifies \(x_{i,v}x_{i+1,v}^{-1}\) at its two sites. Thus this word is constant on every component of \(F_i\), giving the displayed generators. The words telescope around the rows. Conversely \(x_{0,v}=1\) and \(x_{i+1,v}=z_{i,C_i(v)}^{-1}x_{i,v}\) reconstruct all spoke generators and satisfy the wraparound identity. This proves (1). In particular a proof that the group is trivial applies to **all** internal path orders on the same component sets.

## The simultaneous planarity equations

Choose a list \(L_{i,v}\) of the physical edges of \(F_i\) at \(v\). A leaf has one possible list. At a bivalent vertex one bit \(b_{i,v}\) specifies whether to reverse a fixed reference list. Give the spoke \((i,v)\), oriented from row to site, the cyclic rotation
\[
                 [\operatorname{rev} L_{i-1,v},\ L_{i,v}].          \tag{2}
\]
At the site end the oriented thickening reads the reverse rotation. These are precisely the rotations that make every site link planar. Indeed, each side of its row cycle is a bundle of one or two parallel edges. The other sides form a connected strand between the same poles, with connected interior after the two poles are deleted (for three rows this interior includes the third row). In a plane drawing of a double bundle that strand occupies one face. Its darts occupy a single gap at either pole. Reading the bundle starting after these gaps gives opposite lists at its two ends. Conversely ribbons of parallel edges with those endpoint lists can be put along the sides of a plane polygon. Both blocks at a pole are nonempty, so the cyclic rotation there determines the two actual lists. This also handles repeated pairs of sites in different forests.

For row \(i\) take a fundamental circuit basis of \(Z_i=H_1(G_i;\mathbb F_2)\), allowing two-edge circuits. Let \(I_i^0\) be the mod-two intersection pairing of its oriented ribbon graph with the reference rotations (2). These are the ordinary intersection numbers of curves carried by the graph in its thickening. For a circuit pair \(U,W\) and the two physical edges \(a,h\) of \(F_j\) at a bivalent site \(v\), set
\[
   \omega_{j,v}(U,W)=U_aW_h+U_hW_a,\qquad j\in\{i-1,i\}.
\]
The criterion is the following affine system, for every row and every pair of distinct basis circuits:
\[
 \sum_{j=i-1,i}\ \sum_{v:\deg_{F_j}(v)=2}
            b_{j,v}\,\omega_{j,v}(U,W)=I_i^0(U,W)\pmod2 .          \tag{3}
\]
The same variable acts on the two rows adjacent to its interval.

To verify the coefficients, represent each basis circuit by a curve through the vertex disks and edge bands. For two circuits using the same edge use parallel lanes along the band, in opposite orders at its two ends in the oriented disk boundaries. Intersections inside each vertex disk have the parity of alternations of the four endpoints, with a zero contribution if either curve is absent. Interchanging adjacent port blocks \(a,h\) toggles one crossing for each endpoint of the first circuit at \(a\) moved past an endpoint of the second at \(h\), and conversely. Crossings between endpoints on the same curve do not contribute. This yields \(\omega_{j,v}\), also when the two curves share edges. The two list positions in (2) are contiguous on either row and the change is independent of the other bits. Thus the left side of (3) is the change from the reference pairing. A connected orientable ribbon surface of genus \(g\) has intersection rank \(2g\) on the homology of its graph retract, with its boundary cycles providing the radical. Vanishing on the basis is equivalent to planarity. This proves (3).

In particular the number of labelled rotations is zero for an inconsistent system and \(2^{b-\rho}\) otherwise, where \(b\) is the number of bivalent entries and \(\rho\) the coefficient rank. The entire geometric test takes polynomial time in the input size. Formula (1) is an independent group criterion. Homological tests alone can discard tuples but do not certify triviality.

## A lower bound for uncoloured spheres

Take one tuple representative modulo simultaneous permutation of \(V\), with the rows fixed, at specified \(r,n,f\). Sum over those with connected row graphs, trivial group (1), and consistent system (3). Then
\[
 S_{8f}\ \ge\ \frac{1}{96r}\sum_{(F_i)}
       \max\!\left\{1,\frac{2^{b-\rho}}{|\operatorname{Aut}(F_0,\ldots,F_{r-1})|}\right\}.       \tag{4}
\]
Indeed, for each tuple its automorphism group acts on its solutions, giving at least the indicated number of orbits. The square complex with its two shores distinguished recovers row adjacency from its opposite row corners. It therefore forgets at most \(2r\) row orderings. With rows ordered, squares recover every physical edge of each forest, and their rotations recover the lists. Finally, the four-colour face table uses eight tetrahedra per square and has at most 48 readings after forgetting the colouring and orientation. Its sphere criterion is exactly planarity of all links and triviality of the square group. [Face table, proof and 48-fold inverse](eight-tetrahedra-per-square-for-recoverable-sphere-fillings.md)

For a direct check, the verifier enumerates the full column rotations for all eight three-row bundle profiles. It separately forms the intersection matrices, traces faces, solves the affine equations and computes the ranks of the signed square boundary maps on selected systems. In particular there is a triple with planar choices at each row individually and no common choice. [Executable checks](verify_cyclic_linear_forest_spheres.py)

## Every dipole-free sphere chart occurs, with an independent path choice on each edge

Use the colour- and shore-preserving convention for sphere crystallizations. Let \(P_p\) count dipole-free charts with \(2p\) tetrahedra. For \(p>1\), take the three-row polygon complex consisting of the triangles opposite colour 3. There is one vertex of each of the three remaining colours, one triangle per pair across colour 3, and one edge per appropriate bicoloured residue. Each triangle has three distinct vertices and edges. Truncating the unique vertex of colour 3 leaves a punctured sphere retracting onto this complex, by the barycentric projection in each truncated tetrahedron. Thus the complex is simply connected with Euler characteristic 1, and has \(p+2\) edges. Write \(d_E\) for the number of triangles at edge \(E\). A singleton corresponds to a bicoloured two-cycle. In a contracted rational homology sphere every such two-cycle is a proper two-dipole except in the two-chamber seed. Hence \(d_E\ge2\) throughout. [Two-cycle lemma and proof](mixed-two-dipole-cores-and-single-link-tree-exchanges.md)

Orient the chart by its shores and colour order. For an edge between successive rows use that row direction to read the cyclic list of its incident triangles. In a transverse disk choose any noncrossing spanning path on these \(d_E\) sites in their given boundary order. There are
\[
                         h_d=d\,2^{d-3}\qquad(d\ge2)
\]
unoriented paths. To see this, fix the first site of an oriented path. Its first edge must leave all remaining sites on one side, since the remaining path cannot cross that edge or return to its starting endpoint. More generally the visited sites form a boundary interval and the current site is one end. The next site must be one of the two ends of the unvisited interval, by the same separation argument inside the remaining convex polygon. Either choice extends to a noncrossing path. There are \(2^{d-2}\) completions and each unoriented path is read twice.

For each row interval, unite these paths on the triangles, one component for each old edge. This defines the three forests. The polygon group and (1) agree: the polygon complex has one oriented edge per component between consecutive rows and one product relator per site. The relator at \(v_*\) allows the entire corresponding row circuit to be set to identity edge by edge after collapsing its first two edges as a spanning tree. The old planar links at the rows also give an explicit solution of (3). In the old row link take a small disk about each old edge direction. The boundary ports of that disk are its incident triangles in their cyclic order. Draw the chosen path inside the disk on these ports. Each old link edge then joins two ports of the same triangle at that row. Contract those old link edges, which form a matching of ports. This produces the planar row link on the sites with the requisite two blocks at each site. At the other end of an old edge use the reflected path disk, so its lists reverse, giving (2). Row connectivity is preserved by the replacement. This is an independent choice at every physical edge even if the row links of two edges have several sites in common.

For the inverse retain the ordered rows and the rotations. The components recover the edges and the sites recover the triangles of the old chart. More is recoverable. At each vertex of a path, the opposite bundle in (2) singles out the exterior gap between its last and first darts. A regular neighbourhood of the path is a disk. Traverse its boundary, recording the sites at their distinguished corners. This recovers the cyclic order of the old triangle ports. The orientation at the starting row of each interval fixes the direction in that reading. In an oriented, vertex-coloured triangular chart these cyclic orders recover the original tetrahedron matchings. Take two chambers per triangle, the two sides, and pair them across colour 3. At an oriented edge pair the outgoing side of each incident triangle to the incoming side of its successor. The directions induced by the ordered triangle colours specify these side conventions simultaneously. Reversing the ambient orientation reverses every cyclic list and exchanges the shores. Alternatively, with row order \(0,1,2\) the oriented boundary of every ordered triangle traverses \(01,12,20\) in the same sense, so one choice of transverse reading convention works on all three intervals.

A colour- and shore-preserving chart has at most \(p\) automorphisms: the image of one black chamber determines all others by the coloured matchings. Thus even allowing two global orientation conventions gives the conservative weighted bound
\[
 S_{16p-16}\ \ge\ \frac{1}{576p}
       \sum_{G\ \text{dipole-free sphere chart at }2p}
                  \prod_{E\subset G_{012}}h_{d_E},\qquad p>1.       \tag{5}
\]
Here \(G_{012}\) denotes the triangular spine on the *primal* vertex colours \(0,1,2\). Indeed \(n=p\), \(f=3p-(p+2)=2p-2\), and the remaining losses are the six row readings and the 48 table readings of (4).

In particular the multiplier inside each summand is at least
\[
   \prod_E h_{d_E}
    =2^{p-4}\prod_E\left(1+\frac{d_E-2}{2}\right)
    \ \ge\ (p-2)2^{p-5}.
\]
Indeed \(\sum_E(d_E-2)=p-4\) and all its summands are nonnegative. This counts distinct path assignments on the named chart before the explicit automorphism and decoding factors of (5).

At three rows let \(T_n\) count the unlabelled tuples with ordered rows, connected row graphs, trivial group and a solution of (3), summing over square counts. The sphere growth alternative is equivalent to
\[
                     \limsup_{n\to\infty} T_n^{1/n}=\infty.         \tag{6}
\]
For the forward construction use (4), \(f\le3n\), and at most \(3n\) possible square counts. Conversely every nonbasic dipole-free sphere chart was just recovered from a tuple with at most \(3p\) rotation bits and at most two orientation readings. In particular \(P_p\le 2^{3p+1}T_p\) for \(p>1\). The positive-dipole descendant estimate and the barycentric encoding give \(S_N\le C^{12N}\sum_{p\le12N}P_p\), which proves (6). [Transfer from general triangulations with its multiplicity bound](../positive-dipole-descendants.md)

Formula (5) provides guaranteed distinct outputs. Its local factors have \(\sum_E d_E=3p\) and \(\log h_d=O(d)\), so this enrichment alone supplies only a bounded logarithmic gain per input tetrahedron. A diverging gain in (4) must come from the number of inequivalent tuples passing the two tests. In particular (1) permits counting many path orders on a single certified family of component sets without solving any more word problems.
