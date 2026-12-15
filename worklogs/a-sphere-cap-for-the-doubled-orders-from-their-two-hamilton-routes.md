# Capping the doubled-order handlebody from its two Hamilton routes

Let the doubled partner order encode any \(A\in S_m\), \(m\ge1\), and use the [genus-halving row](halving-the-genus-of-every-doubled-partner-order.md). The entire existing truncated table can be retained in a triangulated three-sphere of size \(O(m+t)\) whenever an actual triangulated three-sphere with \(t\) tetrahedra carries a subdivision of the following abstract graph. Take the numerical path \(P=(0,\ldots,m-1)\), the remote path \(Q=(q_0,\ldots,q_{m-1})\) with \(q_j=A^{-1}(j)\), and one seam edge from the end of \(P\) to the beginning of \(Q\). Treat parallel edges and the possible seam loop separately. No cyclic orders or meridian parametrizations are required of the spatial carrier.

Denote this graph by \(G_A\). In particular, for graph genus \(h\), there is an actual cap retaining the input at cost \(O(m+h\log(2+h))\) by the [surface-map host theorem](../surface-map-heegaard-embedding-cost.md). Taking any rotation system gives \(h=O(m)\) and therefore a uniform \(O(m\log(2+m))\) cap. An improved spatial carrier for any chosen family transfers with the same order of cost through this cap.

## The surface after keeping sixteen sites per packet

Use \(D=ds\), \(D_0=d_0s\), where \(s=(0\ 2)(4\ 6)\) on each packet in the slot convention of the genus-halving table. The three-colour boundary gives an embedded bipartite map with disks of rotations \(D,D_0^{-1}\), one edge per site joining its two disks, and faces with return \(DD_0^{-1}\). This follows by taking the two corresponding bicoloured cycle families as vertices of the map and the remaining bicoloured family as its faces. Erase every map edge except the sixteen retained sites per packet and discard empty vertex disks. The resulting rotations on the retained sites are first returns of the two old rotations, since erasing a germ simply shortcuts it in cyclic order. In the rest of the proof \(D,D_0\) denote these induced returns.

At packet \(i\), the four \(D_0\)-cycles have slot lists

\[
 (0,9,6,15),\quad (1,14,5,10),\quad (2,11,4,13),\quad (3,12,7,8).
\]

The small \(D\)-cycles are \((1,2)\) and \((5,6)\) in each packet. There is one outer \(D\)-cycle. It visits \((0,3)\) in each packet in \(P\) order, then \((4,7)\) in each in \(Q\) order, then \((8,9,10,11)\) in reverse \(Q\) order, and finally \((12,13,14,15)\) in reverse \(P\) order. These lists follow from making the two slot transpositions in the four sweeps of the original long face. They also show connectivity, since each \(D_0\)-disk reaches the outer \(D\)-disk and each small disk reaches a \(D_0\)-disk.

Multiplying the two slot returns gives six private faces in each packet, with lists

\[
 (1,11),\ (2,14),\ (3,9),\ (5,15),\ (6,10),\ (7,13).
\]

There are two singleton faces, slot \(0\) of the first numerical packet and slot \(8\) of the last remote packet. The other \(2m-1\) faces pair the following sites, writing \(t_i\) for slot \(t\) of packet \(i\).

| Edge of the outward walk | Two sites in its face |
| --- | --- |
| \(i\to j\) in \(P\) | \(12_i,0_j\) |
| Seam \(u\to v\) | \(12_u,4_v\) |
| \(i\to j\) in \(Q\) | \(8_i,4_j\) |

In particular there are \(4m\) disks of the first kind, \(2m+1\) of the second, \(16m\) edges and \(8m+1\) faces after capping the ribbon. The capped genus is \(m\). The embedded subgraph already occupies the genus of the whole connected surface. Every component outside its ribbon is a disk. With \(b\) boundary circles and \(c\) complementary components, the excess genus of the whole surface is the sum of their genera plus \(b-c\). Thus the displayed faces are actual disk regions of the full boundary, including any old sites omitted inside them. Face lists count first-return steps. In particular a two-site face has two corners at the outer disk; the intervening ribbon segments are separate physical sides.

## One disjoint cuff for every edge

For each outward step from one packet visit to the next on \(P\), the seam or \(Q\), mark a small boundary point in that corner of the outer disk. Mark its reverse step there as well. The forward points occur in path order, followed by the backward points in reverse order. Join corresponding points by disjoint arcs in the outer disk. The \(2m-1\) arcs cut it into \(2m\) strips, one for each visit of the outward walk, with the reversed visit on its other side. Each arc's ends lie at the two corners of its own face in the table. Complete the arc across that disk to a circle. These completions are disjoint since their faces are distinct. The two sides of a completed circle are the endpoint packets of the corresponding graph edge. This construction includes the loop case.

After cutting along all the circles, group each pair of strips carrying a given packet with its four \(D_0\)-disks and two small \(D\)-disks. Within each packet the pieces connect because each of the four \(D_0\)-disks has a germ on both the numerical and the remote strip, and the two small disks have their germs at those same packet disks. All private faces and the singleton faces attach within their packet. The two portions of every remaining face attach on their own sides of its cut. Consequently there are precisely \(m\) components. If the component genera sum to \(g'\), their total Euler characteristic is \(2m-2(2m-1)-2g'\). The original value \(2-2m\) gives \(g'=0\). The component of each packet is a sphere with one hole per incident half-edge of \(G_A\), counting both ends of a loop. In particular there are at most four cuffs per component.

There is a linear-size collar from the old boundary to a boundary displaying all the cuffs. Take small vertex disks and edge strips for the retained map in a fixed refinement of the native surface. Their remaining complementary disks have total mesh and perimeter \(O(m)\). On the new side of a collar give the outer disk its disjoint chords, each transition face its single closing arc, and the other disks and strips compatible triangulations. These new disk meshes have total size \(O(m)\), for instance by coning each complementary polygon. On every disk-prism use the already matched side annulus and cone the union of its two disk ends and annulus. Finite subdivisions of the strip corners give consistent boundaries. This prices the original meshes and the new chords additively. The original three-dimensional interior stays behind the collar.

## The cuff projection gives the native boundary homomorphism

Collapse the cut packet regions to their named vertices and traverse a graph edge on crossing the corresponding cuff collar. Write \(\rho:\partial H_A\to G_A\) for this projection. Give numerical edges weight one, a forward remote edge \(i\to j\) weight \(x_i x_j^{-1}\), and the seam weight \(x_{q_0}^{-1}\). The resulting map \(\psi:\pi_1G_A\to F_m\) is an isomorphism. The numerical edges form a spanning tree, the seam gives \(x_{q_0}^{-1}\), and the successive remote differences solve for the other generators in remote order.

Here is a check that \(\psi\rho_*\) is the inclusion into the native fundamental group. Use the original long-face prefixes \(P_z\), row letters \(b_z,c_z\), and the reference assignment \(a_i=b_i=x_i\) on the two original generators of each packet. On native sites the folded row has word \(\ell_z=c_{s z}P_{s z}^{-1}P_z\). The old recursion \(P_{d z}=P_z c_z^{-1}b_{d z}\) gives

\[
        \ell_z^{-1}b_{D z}=P_z^{-1}P_{D z}.
\]

Gauge each \(D_0\)-disk by potentials \(H_{D_0z}=H_z\ell_z^{-1}\), which close by its native disk relation. With \(U_z=H_zP_z^{-1}\), the transport on an outer step is therefore \(U_z U_{Dz}^{-1}\). Along \(D_0\), the change from \(U_z\) to \(U_{D_0z}\) is right multiplication by \(P_{s z} c_{s z}^{-1}P_{d_0s z}^{-1}\). Suppressing unretained sites telescopes these factors along the intervening old \(d_0\)-return. By the sixteen-slot table in the genus-halving proof the factor at a retained slot is the old slot letter at \(s z\). After the two packet generators agree, these old letters in slot order are

\[
 (x_i,1,x_i,1, x_i^{-1},1,x_i^{-1},1, x_i^{-1},1,x_i^{-1},1, x_i,1,x_i,1).
\]

On each of the four displayed folded \(D_0\)-cycles choose \(U=1\) on slots \(0,1,2,3,12,13,14,15\) and \(U=x_i\) on slots \(4,5,6,7,8,9,10,11\). Direct substitution around each four-cycle gives precisely the required factors. Thus transport around \(D_0\)-disks in the chosen gauge is trivial, and transport around either small \(D\)-disk is trivial. Around the outer disk, the transition weights \(U_zU_{Dz}^{-1}\) are exactly the weights of the numerical steps, the remote steps and the seam listed above, inverting on the backward passage. Paths in the ribbon graph can be read by successive turns in its vertex disks. These calculations give the native map on them and hence on the full boundary, since the complementary faces are disks. Choices of basepoint only conjugate the map.

## Gluing the actual carrier exterior

Take a derived regular neighbourhood of the carried spatial graph subdivision in the supplied sphere. At each packet retain a vertex ball and along each whole subdivided edge a tube. The boundary of their union \(N(G_A)\) has the same decomposition into planar vertex pieces and cuff collars. Its natural projection to the core graph agrees with \(\rho\) after matching the packet regions and both ends of each named edge. A subdivision vertex of degree two along a graph edge can be absorbed into its tube. The boundary pieces and exterior mesh together have \(O(t)\) cells.

The matching is realizable by an oriented boundary identification with a triangulated collar of size \(O(m+t)\). On each side of each tube collar choose one longitudinal seam, and on each vertex piece choose disjoint arcs cutting its at most four-holed sphere to a disk with matched cuff intervals. One can join the boundary components in a prescribed tree order by successive simple dual paths after rounding and cutting previous arcs. The number of joins per piece is bounded, and each path uses at most its current mesh size times an absolute constant. The orientations and marked intervals can be matched through the annular collars. Cutting leaves disks, which can be reconciled with the disk-prism construction above. Any adjustment within a vertex piece or full twist within a cuff collar preserves the projection to the graph on fundamental groups.

Glue the supplied exterior \(E\) to the native compact manifold through this collar. On the common boundary the epimorphism to \(\pi_1(H_A)\) is the natural map to \(\pi_1(N(G_A))\) followed by the isomorphism \(\psi\). Van Kampen therefore gives \(\pi_1(H_A\cup E)\cong\pi_1(N(G_A)\cup E)=1\). The output is a closed orientable three-manifold and is \(S^3\) by the Poincaré theorem. The labelled native templates and interface are retained using the same fixed finite roles as in the second-cusp construction. Cutting on those roles recovers the ordered input. No homeomorphism or embedded meridian disks of controlled interior complexity are required for the gluing.

A planar or low-genus subgraph supporting only some of the required comparisons has a sharp separate [inventory bound](the-exact-cost-of-planar-cycle-support-in-the-two-hamilton-routes.md). For the full spatial-carrier theorem a family with logarithmic order count exceeding the actual collar-and-carrier budget by an unbounded factor would give a superexponential sphere lower bound.

The [verification script](verify_doubled_route_cuffs.py) reconstructs the two native rows, computes their first returns, traces all faces, and independently evaluates the signed transport at each retained site from the uncompressed native row words.

## The two paths can carry any bounded-degree sphere graph

The restriction to a numerical and a permuted Hamilton path preserves every bounded-degree spatial graph at linear overhead. Suppose a connected multigraph \(G\) of maximum degree \(d\) has a subdivision in a sphere of \(t\) tetrahedra. Assume \(G\) has at least one edge. Replace each edge by its two directed traversals, and choose an Euler circuit of this connected balanced directed graph. At each departure put a packet in the vertex ball of that departure. There are \(m=2|E(G)|\) packets. Read them in Euler order as \(P\). Root a spanning tree at the first vertex and run a depth-first walk returning along tree edges. Order the vertex groups by their first visits. Within each group list all its packets consecutively to make \(Q\), choosing the first packet of \(Q\) equal to the first of \(P\). The seam from the end of \(P\) to the start of \(Q\) supplies the last traversal of the Euler circuit. Thus the two paths are exactly of the type used in the native cap; in its notation \(A(0)=0\).

Realize two Euler strands along each original edge tube. To connect two successive vertex groups on \(Q\), follow the portion of the depth-first walk between the two first visits. Over all these connections each tree edge is traversed at most twice. Use separate lanes for the at most four strands per original edge, subdividing long spatial edges at their existing stations. In each vertex ball put the required Euler transitions, the local paths through its packets, and the through arcs of the depth-first walk. These make one bounded-size embedded graph with prescribed boundary ports. For a relative size estimate, choose a small central ball with one of finitely many triangulated spatial templates for the at most \(O(d)\) local ports and packet adjacencies; each finite abstract graph here embeds in a ball in dimension three. Realize the correspondence of its port locations with the old vertex-ball boundary on a spherical collar. One explicit method draws a tree on each punctured boundary sphere with one leaf at each port disk, joining the disks successively in the same specified order along a simple chain. At each join the thickened partial chain is a disk, so another unjoined disk is accessible through the connected exterior. There are only \(O(d)\) joins, each along a simple dual path in a refinement of the current surface, costing \(O_d(1)\) times its starting mesh in total. The regular neighborhoods of the chains and their complementary disks now match in relative charts. Cone across the resulting disk prisms, subdividing common interval rectangles compatibly. The product lines of the ports give the required strands in the collar. The sum of all vertex-ball and edge-tube mesh sizes in a fixed derived regular neighborhood is \(O(t)\). This realizes \(G_A\) at cost \(O_d(t)\) without a condition on the original spatial knotting.

In the abstract result, contract each group along its consecutive \(Q\)-edges and take the Euler cycle consisting of \(P\) and the seam. Between any two contracted vertices it has twice the original edge multiplicity, also for loops. Halving these multiplicities recovers \(G\). For a quartic multigraph every group is **exactly four successive packets of \(Q\)**. Its unmarked multigraph is then determined by \(A\) alone.

For a counting formulation, let \(B_m(t)\) count the rooted permutations of \(m\) packets whose two paths and seam have a spatial subdivision in some sphere on at most \(t\) tetrahedra. The native cap and the [bounded unmarked decoding of finite roles](puncturing-the-vertex-and-retaining-every-cubic-partner-in-a-sphere.md#reading-the-unmarked-output) give, for absolute \(C_1\),
\[
 B_m(t)\le 24\sum_{N\le C_1(m+t)} S_N .
\]
For the converse, the tetrahedron dual of every \(N\)-tetrahedron sphere is a connected quartic multigraph spatially carried by a fixed derived subdivision with \(O(N)\) tetrahedra. Apply the construction above with \(m=4N\). Its output \(A\) determines the original abstract dual. For a fixed dual, assigning the four incident flags at each tetrahedron and the six affine maps available at each paired face gives at most \(24^N6^{2N}\) original unmarked tables. Hence for another absolute \(C_2\),
\[
 S_N\le (24\cdot 6^2)^N B_{4N}(C_2N).
\]
One can restrict the permutations on this last right-hand side to \(A(0)=0\) whose quartet contraction has even multiplicities. Thus a superexponential sphere count is equivalent to an unbounded logarithmic rate per packet among these particular permutations with linear sphere carriers. The two inequalities prove that the full family of native doubled-order caps retains the growth alternative even with these restrictions. They do not determine which rate occurs.
