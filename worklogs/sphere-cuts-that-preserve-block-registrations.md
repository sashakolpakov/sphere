# Sphere cuts that preserve the stations inside each block

The [nested surgery on the original stations](nested-sphere-cuts-on-a-factorial-register.md) breaks their order. Additional, fixed stations can carry the surgery spheres instead. After cutting those spheres, the permutation remains readable on a collection of ordered blocks. This lets a sphere retain a graph with arbitrarily many independent cycles if the surviving relators fill those cycles. Both the sphere condition and the tetrahedron cost can be tested on the input.

## A sphere system disjoint from the real stations

Divide \(m\) real stations into \(q\) nonempty blocks. Use the [sparse packet construction](sparse-return-tests-on-a-registered-permutation.md#several-tests-on-the-same-generators) with moving permutation \(\lambda\), identity baseline and test rows \(\omega_j\) preserving every block. Require that on each block the dense rows in their given order admit a common oriented noncrossing circle for the input and target stars. The orbitwise Cayley-length equality in the packet construction suffices. Each block uses its own such circle opened in a gap to form an interval.

Place these intervals in their original order. Between consecutive intervals open a new auxiliary triple with its \(a\) slot. Close the auxiliary triples after the last interval, in reverse order, with their respective \(b,c\) slots. Both permutations fix every auxiliary station in every row. Conceptually the dense seed has the extra identity slots after its \(b\)'s, which disappear on sparse deletion. The remaining old \(a\)-to-\(b\) sector of auxiliary station \(i\) contains precisely the real block intervals strictly after block \(i\). The input and target diagrams stay noncrossing, since the real intervals are disjoint and the auxiliary triples are nested around whole intervals. Each inserted auxiliary packet has an empty sector between its own two selected slots.

In the thickening, the two selected bigons of each auxiliary station give a sphere with the preceding two vertex disks. All these spheres are disjoint and material at linear cost by the [vertex-ball triangulation](projective-plane-cuts-for-registered-returns.md#installing-the-cuts-at-the-presentation-vertex). If \(f_i\) is the indicator of the suffix of real blocks after \(i\), its mod-two intersection with the real generator loop at station \(x\) is
\[
                          f_i(x)+f_i(\lambda x).
\]
Use the old omitted baseline strip and close it in the vertex ball. The two ends are in the block intervals of \(x\) and \(\lambda x\). The packet lens of the auxiliary sphere contains neither. Contributions from every auxiliary generator are zero since its baseline transport is fixed.

No real selected bigon, tube strip, star branch, or real block interval is cut. Mark each real interval as a directed path with start and end flags. Such paths can be taken in the individual block intervals, ending before the next auxiliary slot, with a bounded refinement at their ends. The old \(a\)-slots in one marked path identify the stations of that block in order. From \(a_x\) the selected two-cycle identifies the new generator \(E_x\), and the marked baseline strip of that generator reads \(\lambda x\). This recovers the permutation on its internally ordered blocks without knowing a single pair of surgery caps. If the block names matter, forgetting their exterior order costs at most \(q!\). For an abstract incidence graph the vertices are already unlabelled.

Write \(T_j\) for the union of real \(\lambda\)-cycles meeting \(\operatorname{supp}\omega_j\). The exact pre-thickening slot count is
\[
                     6(m+q-1)+2\sum_j |T_j|.
\]
The number of tetrahedra, including every cut and cap when the cut group is trivial, is at most a fixed constant times this count. Compressing words by first return in the group calculation below does not shorten these physical rows.

## Local first returns and the group left by cutting

First assume each test row is supported in just one block. Group the rows by block in the dense order so any extra identity slots of a local chart occur before or after its own tests. They can be inserted beside the fixed baseline slot or just before the fixed \(a\) slot respectively, in parallel in both star diagrams.

Let \(C\) range over the cycles of \(\lambda\), and let \(\lambda_B\) be its first return on block \(B\). The bipartite incidence graph \(H\) has one vertex per cycle and per block, and a single edge for each nonempty \(C\cap B\), irrespective of its cardinality. Write \(c,q,h,\kappa\) for the numbers of cycle vertices, block vertices, edges and connected components. Define \(G_B\) by the positive packet presentation on \(B\) with baseline \(\lambda_B\) and its own restricted rows. Then the full group before cutting is
\[
                     \left(*_B G_B\right)*F_{h-c}.
\]
To prove this, eliminate the baseline relator on each \(C\) using \(E_x=Y_x^{-1}Y_{\lambda x}\) with one \(Y=1\) per cycle. In a row supported on \(B\), traversing the outside sites between \(x\in B\) and its next visit telescopes to \(Y_x^{-1}Y_{\lambda_B x}\). The reduced visits follow \(\omega_j^{-1}\lambda_B\). A cycle avoiding \(B\) contributes an identity. Give each cell \(C\cap B\) an anchor and set \(Y_x=t_{CB}u_x\) there, with \(u=1\) at its anchor. Choose one cell anchor on each \(C\) at the global root. Every reduced word uses only the \(u\)'s of its own block. The other \(h-c\) multipliers are free.

The intersection matrix of the auxiliary spheres has rank \(q-\kappa\). Indeed the suffixes span block functions modulo constants, and a block function constant along all \(\lambda\)-cycles is exactly a function constant on components of \(H\). Cut spheres corresponding to independent rows. Their complement is connected since a cut in a disconnected dual graph would give a dependence. If every \(G_B\) is trivial, van Kampen gives a free cut group of rank
\[
                         h-c-q+\kappa=\beta_1(H).
\]
Here the cut group is a subgroup of a free group, and reattaching the cut spheres freely adjoins \(q-\kappa\) generators. In particular every forest \(H\) gives \(S^3\) after capping, for **all cyclic interleavings** with the prescribed local returns. Triviality of the cut group forces sphere boundaries by duality, and the closed capped manifold is \(S^3\) by Poincaré.

For fixed member sets and cyclic orders in the nonempty cells, the exact number of interleavings is
\[
                \prod_C \frac{(|C|-1)!}
                      {\prod_{B:C\cap B\ne\varnothing}(|C\cap B|-1)!}.
\]
On each cycle, the number of cyclic orders inducing any specified collection of restrictions is constant by independent relabelling inside the cells. For example, on a single cycle take one test in each block of size at least two equal to the prescribed long local return. Its local group is trivial because its test words are singletons. All interleavings pass. When all \(q\) blocks have such a test, the actual construction pays \(qm\) retained test sites.

## Testing graph cycles while retaining every edge

A row acting on multiple blocks can kill graph cycles which survive the separate local tests. Let \(G\) be a connected loopless multigraph with \(q\) vertices and \(e\ge1\) edges. Take its \(2e\) half-edges as stations, the incident half-edges at each vertex as one real block, and the edge pairing as \(\lambda\). In each test choose a partial matching of the half-edges at each vertex. Their union is \(\omega_j\), with unpaired sites fixed. Require the local planar seed in the common row order as above. No global order on the vertices of the recovered graph is required.

Superimpose the two matchings \(\lambda,\omega_j\), drawing only the nonfixed edges of \(\omega_j\). Every component is an alternating path or an alternating circuit. Read each circuit as a closed walk in \(G\), traversing a graph edge at each \(\lambda\) step and turning at its vertex at each \(\omega_j\) step. Let \(K\) be \(G\) with one disk attached for each of these circuits in each row.

**If \(\pi_1(K)=1\), the construction gives an \(S^3\) triangulation retaining \(G\) with at most \(C(e+\sum_j |\operatorname{supp}\omega_j|)\) tetrahedra.** To see this, orient each graph edge. The baseline bigon for its two ports identifies the corresponding letters as the edge generator and its inverse. On an alternating path the return \(\omega_j^{-1}\lambda\) runs the path in both directions and the substituted cyclic word freely reduces to the identity. On an alternating circuit it has two cycles which read the edge word in opposite orientations. There is exactly one effective disk relation. Thus the packet group is the edge-word group of \(K\) with all vertices identified, namely \(\pi_1(K)*F_{q-1}\). For the last identity, add a new point and an edge to each old vertex. Collapsing this star identifies the old vertices, while a single spoke connects the new point to \(K\) and each further spoke freely adds a generator.

The intersection matrix of the \(q-1\) auxiliary spheres is the suffix basis applied to the mod-two incidence matrix of \(G\). It has rank \(q-1\) by connectivity. When \(K\) is simply connected these cuts remove the entire free group. Each support is saturated by an involution, so \(|T_j|\le 2|\operatorname{supp}\omega_j|\). The surviving real intervals and baseline strips read every vertex block and exactly which two ports form each edge. Counting \(A\) distinct graph isomorphism types passing these conditions with \(e+\sum_j |\operatorname{supp}\omega_j|\le L\) therefore gives
\[
                         \sum_{n\le CL} S_n \ \ge\ A\exp(-O(L)).
\]
All marks use a fixed palette. One may choose one witness per graph before applying this inequality.

For these partial matchings there is a direct local planarity test on the schedule. On one joint orbit of \(d\) ports, count the total number \(I\) of maximal nonempty time intervals during which a particular unordered port pair remains matched, summed over port pairs. Include the empty matchings before and after the schedule. For each transition delete common pairs, and let \(A\) count all alternating cycle components of the resulting symmetric differences, summed over transitions. Then the local Cayley variation is \(2(I-A)\), and the plane-chart equality is precisely \(I-A=d-1\). Indeed a path of \(s\) differing pairs contributes \(s\) to transposition distance. On an alternating cycle of \(s\) differing pairs, the product has two cycles on those \(s\) sites and contributes \(s-2\). Every interval contributes its two ends to the sum of symmetric-difference sizes. This test works also for a singleton orbit.

An all-size test with many independent graph cycles is the cone over a tree on \(t\ge2\) vertices. Take one row per triangular face, matching its two ports at each of its three corners. The generator graph of these transpositions at the apex is the original tree, and at any base vertex it is a star. At a vertex with \(d\) ports, distinct single transpositions have successive Cayley distance two, or total distance two via an intervening identity. Including the endpoint identities gives variation \(2(d-1)\), as required for a planar seed. The sole alternating circuit in each row traces its triangle, and the cone on the tree is contractible. Hence all \(t-1\) independent graph cycles are filled at linear total cost with the full graph retained. The cone family by itself has only exponentially many unlabelled inputs. For a superexponential sphere count the graph criterion requires \(\log A/L\) unbounded. It permits overlapping circuit relations and positive cycle rank, with a separate and explicit check of the local planar seeds.

Two large face rows can also act at once. For a cellular checkerboard map of a closed orientable surface with simple face boundaries and no graph loops, use the two face colours as rows, each pairing consecutive half-edges at every corner of its colour. Each row is a perfect matching on the ports of each vertex. At degree \(d\) their union is the alternating cycle of the vertex link, allowing a doubled edge at degree two. The two endpoint distances to the identity are \(d/2\) each and the middle distance is \(d-2\), giving the required \(2(d-1)\). The disks traced by these rows recover exactly the original surface. A sphere map therefore passes with two rows at arbitrary size, while positive genus leaves the surface relations visible. This test distinguishes a filled cycle from a merely incident edge.

The lower target can already be posed with just **two** real vertices. Take \(n\) parallel edges between two directed lists of \(n\) ports. Their matching gives a permutation \(\pi\), up to exchanging the two lists if unmarked. For any witness consisting of vertex-preserving partial matchings, the local planar circles must actually exhibit these two *specified* port orders as the orders of the old \(a\)-slots. Normalize one graph edge to one. The closed alternating circuits then give a presentation on the other \(n-1\) edge generators. If it is trivial, one auxiliary sphere cut suffices and both ordered lists survive. Consequently \(H\) different permutations with certified port orders and uniform budget \(L=n+\sum_j|\operatorname{supp}\omega_j|\) give at least \(H\exp(-O(L))\) unmarked spheres cumulatively through \(CL\) tetrahedra. Local Cayley variation alone only proves that *some* port order exists. A superexponential lower bound here requires enough distinct orders actually realized with \(\log H/L\) unbounded.

Allowing general vertex rotations and using [complementary orders of vertex cuts](batching-face-relations-on-ordered-ports.md) gives a sphere certificate for every registration. The number of simultaneous cut batches controls its cost.

The [verifier](verify_block_return_spheres.py) compares literal row words with their local first returns, checks the intersection rank, and builds the actual nested auxiliary slots in finite planar examples. It also compares the two signed edge words of every closed alternating circuit and the trivial words of open paths in 4,376 graph rows, and checks the cone presentation on every labelled tree through five vertices with at least one edge. The sphere certificates use the group and material-topology arguments.

    python3 -B worklogs/verify_block_return_spheres.py
