# Independent graphs on the directions of a cube

Let \(M=2^r\), \(n=Mr\), and fix the numerical names \(1,\ldots,r\) of the coordinate directions of \(Q_r\). At each vertex \(v\) choose a loopless undirected multigraph \(G_v\) on these directions, with \(m_v\) edges. The choices at all \(M\) vertices are independent. Write \(t_v\) for the cost of the following chart of \(G_v\). A triangulated ball has its terminal sites on one ordered rim of a suspension boundary. In order by direction \(i\), place one consecutive packet of \(\deg_{G_v}(i)\) incidence sites. Each graph edge is represented by a proper strand pairing its two incidence sites. Strands are pairwise disjoint. Orders inside the packets are free to be chosen as part of this single chart. Isolated directions can be indicated by dummy sites at an additional cost \(O(r)\). The chart cost includes its interface and the mesh of its strands.

There is an uncoloured, unoriented triangulated \(S^3\) of size

\[
                  O\!\left(n+\sum_v(m_v+t_v)\right)
\]

which recovers the entire assignment \(v\mapsto G_v\) up to an automorphism of the cube graph. The constant is independent of the degrees, including degrees within an individual packet. In particular, if \(\mathcal A\) is any repertoire of labelled graphs with \(m+t\le L\), there are at least

\[
                \frac{|\mathcal A|^{\,2^r}}{2^r r!}
\]

pairwise nonisomorphic spheres of size at most \(C\,2^r(r+L)\). Distinct witnesses in this count differ as graphs, including edge multiplicities. Different tangles realizing the same graph are not needed for the count.

## Recording an edge at just one end of each cylinder

Start with the fixed binomial-tree scaffold on the whole cube. At every vertex its link on the old directions is outerplanar, and its circular port order can be converted to numerical order at cost \(O(r)\). If \(q_e\) denotes the number of scaffold squares through the physical cube edge \(e\), then \(\sum_e q_e^2\le9Mr\). These are deterministic facts about the same scaffold for every assignment. [Scaffold, degrees and port order](binomial-cube-scaffold-and-square-switches.md#the-fixed-square-complex)

Write \(v^i\) for the neighbour of \(v\) in direction \(i\). For each edge occurrence \(ij\) of \(G_v\), add a private edge from \(v^i\) to \(v^j\) and a triangle \(v^i v v^j\) using that private edge and the two old spokes. Always use a fresh private edge, even for a repeated pair or when another cube vertex chooses the opposite corner of the same square. Each occurrence has three distinct vertices because \(i\ne j\). Its private edge is a free face. All these triangle/edge pairs collapse first, in any order, before the original scaffold collapses to a tree.

At the middle vertex \(v\) the addition joins the directions \(i,j\). At \(v^i\) it adds a pendant germ from the old direction back to \(v\) to the direction of the private edge. The same holds at \(v^j\). Every private-edge foot is used once. In particular, along an old physical edge \(e=uv\) of direction \(i\), every additional strand has a *paid end* whose place in a graph packet is supplied at one endpoint of \(e\), and a *pendant end* whose position is free at the other. This permits registration of an entire high-degree packet at linear cost.

## Vertex charts

At \(v\) take the outerplane scaffold disk in the doubled cone ball as in the fixed scaffold construction. Use the chart for \(G_v\) in the complementary ball. If the numeric order and the outerplane disk order of the directions differ, cable their linear-cost disk port with packet widths \(\max(1,\deg_{G_v}(i))\). The packet strands keep their chosen internal order up to the known endpoint convention, and the dummy sites can be discarded. The cost is \(O(r+m_v)\), by cabling the completed port once. This port occurs inside the vertex handle, where the graph strands may have arbitrary knotting. [Variable-width cabling and end charts](expanding-theta-port-reduction.md#one-port-for-repeated-transports-in-an-arbitrary-row-order)

Use a collar on the tangle rim to bring the ends straight to fresh sites, so local chart degrees inside the supplied tangle impose no condition on the direction feet. Put the incidence sites of each direction on a small interval beside its old direction point. In a separate collar sector for that interval draw a triangular fan from the direction point to the packet sites. This extends the disjoint tangle strands up to their common direction point with the specified incidence order. At the opposite side of the same sector put the pendant germs demanded by the neighbouring cube vertex. Each runs from the direction point to its own private direction point and is the only germ there. These pendant points can be placed in any requested order. The fans are disjoint off their respective direction points. Their meshes cost linearly in the numbers of sites and germs. One can triangulate the collar by prisms over the split rim intervals, cone the bounded complementary sectors, and triangulate each old outer disk face from its private centre after subdividing the rim.

At an old direction point a small foot sphere has the old scaffold germs on one arc in the scaffold disk link. Its two fan sectors give two more arcs through the paid and pendant germs, respectively. The sectors can be placed consecutively in the complementary side of the old disk link and the three arcs joined there to one simple equator. In particular the paid and pendant lists each occupy a consecutive interval with their prescribed internal orders. The fan construction takes \(O(1+q_e+\deg_{G_v}(i)+\deg_{G_{v^i}}(i))\) triangles on this foot. A collar of the two disks of this equator supplies the standard suspension chart at the same linear cost. A private direction foot has bounded size. Summing counts each graph incidence a bounded number of times, including at its opposite endpoint, and each scaffold corner a bounded number of times.

## The three packets at an old edge

Orient a physical edge \(e=uv\) from its zero-bit endpoint \(u\) to its one-bit endpoint \(v\). The orientation is a construction convenience. Its two feet have the following bijections.

| Packet | At \(u\) | At \(v\) | Relative order |
| --- | --- | --- | --- |
| Scaffold | \(q_e\) square ends | The opposite occurrences of those squares | Given independently by the two scaffold disks |
| Graph edges paid at \(u\) | The \(i\)-packet of \(G_u\) | One free pendant for each of those occurrences | Choose the pendant order to match the paid order |
| Graph edges paid at \(v\) | One free pendant for each of those occurrences | The \(i\)-packet of \(G_v\) | Choose the pendant order to match the paid order |

At a private edge the two feet chosen for the same graph edge occurrence are joined by their unique strand, so there is no additional ordering condition on the free pendants. This is true for each parallel occurrence separately. The two independently supplied graph charts at \(u,v\) can therefore be used without altering their internal packet orders.

Use a small disk for each nonempty packet inside the cross-section of the old cylinder. Three moving disks, with a constant number of packet exchanges and optional half-turns, align the sectors and endpoint conventions. The corresponding traces can be taken monotone in the cylinder coordinate. A packet disk moving as one object uses a product chart on its contents, with the boundary rotation absorbed in a surrounding annulus with constant-size outer rim. Its cost is linear in the number of sites. Arrange pendant orders with any resulting sign included. Inside the aligned scaffold disk implement its actual permutation by an odd-even sorting braid, using \(O((1+q_e)^2)\) tetrahedra. The other two disk products keep their sites straight. Their meshes are needed only once across this stage. The scaffold layers are confined to their own subcylinder, whose lateral side has \(O((1+q_e)^2)\) mesh. To reconcile this with the other products, keep a collar around that side with a fixed coarse outer annulus. Cut the collar along a fixed vertical rectangle avoiding all strands and cone the resulting ball with the same mesh on the two seam copies. Its cost is linear in the inner and outer boundary sizes. Equivalently one can first normalize the scaffold side to two fixed-size transverse rims times an interval, by this same collar. Thus the two large packets do not acquire \(q_e\) copies of their meshes.

The whole cylinder costs

\[
 O\!\left((1+q_e)^2+\deg_{G_u}(i)+\deg_{G_v}(i)\right).
\]

The slots of every packet cross the central belt sphere exactly once. Old cylinders together cost \(O(n+\sum_v m_v)\), and every private cylinder has one slot. In particular high-degree sites in both \(G_u\) and \(G_v\) can occur at the very same cube edge.

## Sphere topology and recovery

Use the vertex balls as 4-dimensional 0-handle boundary charts, add the edge 1-handles, and attach the polygon 2-handles along the disjoint framed circles just assembled. The private triangles cancel their private 1-handles geometrically. The scaffold squares then cancel the free vertical 1-handles in the binomial-tree peeling order. Each cancellation uses the single geometric belt crossing of the relevant strand, with no other remaining polygon using that free edge. The 0- and 1-handles on the remaining tree form a 4-ball. The actual boundary sphere is meshed by the complements of the attaching tubes and the 2-handle boundary solid tori with their product framings. The usual fixed local subdivisions cost linearly in the charts. [Boundary thickenings and geometric cancellation](cube-square-sphere-thickenings.md#boundary-of-a-four-dimensional-handle-construction)

Give boundary tetrahedra five roles distinguishing vertices, old edges, private edges, scaffold squares, and recording triangles. Each handle contributes one connected piece of its role, including after the tubes are removed, and distinct handles of the same role share no facets. The facet adjacencies recover the cube graph and, for every recording triangle, its two old cube edges. Their common endpoint recovers the precise recording vertex. At a given vertex count the separate triangle components for each unordered pair of directions. This recovers all multiplicities even if the same square was recorded at all four corners. A choice of an origin and of an ordering of its \(r\) cube neighbours gives numerical addresses on the whole cube, with at most \(2^r r!\) choices. There is one global ambiguity, independent of the number of graphs or their degrees. Encode the five roles by the bounded-size fixed-palette subdivision on a simplicial boundary to obtain the stated uncoloured count. [Palette encoding and uncoloured inverse](binomial-cube-scaffold-and-square-switches.md#relative-charts-and-the-sphere)

## Stars and reusing a repertoire

One multistar on a fixed centre has a linear chart even with arbitrary edge multiplicities. List its separate incidences at the centre in reverse of the cyclic order of their other ends, starting just beyond the centre packet. The pairs are nested in a rim disk. Missing leaves and arbitrary packet sizes require only linear end mesh. With \(b\) possible leaves and \(s\) edges there are exactly \(\binom{s+b-1}{b-1}\) choices. Even a freely chosen centre adds at most a factor \(r\). The logarithm is \(O(r+s)\). Thus every vertex of the cube can use its own arbitrary star cheaply, and the number of star choices scales exponentially in the same budget.

For a genuinely larger set of inputs, reserve \(k\) named centres and \(\ell=r-k\) named leaves. Give each leaf one owner centre, allowing unused centres. There are \(k^\ell\) graphs. If the owner word on the ordered leaves has \(h\) constant runs, there are exactly \(\binom{\ell-1}{h-1}k(k-1)^{h-1}\) such words for \(k\ge2\) and \(1\le h\le\ell\). For the geometric bound group the \(h\) run indices stably by owner in decreasing centre order, using \(O(h(1+\log k))\) tetrahedra for this coarse port. Cable its completed strands by the run lengths. The resulting \(O(\ell+h(1+\log k))\) port groups the leaf incidences, and a cap connects the resulting packets to the centre packets. Around the cap rim the two bank orders are opposite. Choose the order inside each centre packet to reverse its paired leaf order as well, so all the cap arcs are disjoint. Taking centres and leaves in their two respective consecutive direction banks gives a relative chart of cost \(O(r+h(1+\log k))\). Internal orders remain free as required. [Stable grouped ports and completed cabling](expanding-theta-port-reduction.md#one-port-for-repeated-transports-in-an-arbitrary-row-order)

For unrestricted owner words use \(h\le\ell\). Their log count \(\ell\log k\) has the same order as the generic registration cost when it dominates \(r\). A cheap chart for many-run assignments in such a growing collection would be paid only at its recording vertex under this theorem. The ports at the neighbouring cube vertices would still add just linear cost.

Finally, for a repertoire of \(K\) previously distinguished graphs, choosing \(b\) different donors and ordering them gives \((K)_b\) possible ordered lists. Allowing repetition gives \(K^b\). The product bound proved here realizes all independent lists and preserves their addresses, with the stated single cube-automorphism loss. Increasing the entropy per tetrahedron recursively would require an additional registration recorded within the same geometric budget.
