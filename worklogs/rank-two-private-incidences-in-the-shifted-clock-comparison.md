# Rank-two private incidences in the shifted clock comparison

Use the [pure cyclic rail with full clocks in different layers](the-synchronization-defect-of-two-full-clocks-on-a-cyclic-rail.md). Suppose that in every extra layer \(t>2\), both \(B_t,C_t\) are involutions, with fixed sites allowed. The rank test in the two full clocks can exclude independent registrations even where the common-orbit count and the end discrepancy both grow linearly.

Let \(b\) be the number of nonsingleton orbits of \(\langle B_2,C_1\rangle\). The two numerical clocks already record both permutations. Register those orbits between the clocks, at cost at most \(b!2^d\) for orbit matching and first images. Call these sites registered and the remaining singleton addresses private. If the registered set is empty, give the image of one initial site and register it. Its cost is at most \(d\). After this choice the projection of the even space on all sites onto the private coordinates is surjective. The end spaces \(V_1,U_2\) project to zero.

Each extra incidence graph of two involutions consists of alternating polygons and paths. A polygon contributes one binary row, the indicator of its sites, and a path contributes none. Spherehood therefore forces the projected polygon rows to span the *entire* binary space on private coordinates. Select any subset of rows that still spans. Write \(h\) for the number of private addresses appearing in more than two selected polygons. For a fixed bound on \(h\), all such sphere tables have logarithmic inventory
\[
                   O(rd+\log(b!)+h\log(2+d)).
\]
In particular for at most two extra arbitrary partial-matching layers one may take \(h=0\). This conclusion allows a linear number of private sites and a linear number of parallel-cell propagation components. The relevant quantity with more layers is the best attainable load over full-rank choices.

### How to read the remaining private matching

Give both numerical names of the \(h\) high-incidence sites and add them to the registered set. Projection again preserves surjectivity. Mark the sites used by the selected polygons on the two charts separately in every layer. These are binary masks on \(2rd\) entries. They require no correspondence between the still-private names. Discard selected polygons with no remaining private sites.

Cut the registration at the other \(s\) private addresses, leaving \(2s\) named slots, one in each chart at each such site. Follow the selected alternating \(B_t,C_t\) arcs through registered sites. The \(B_t\) edges are read in the first chart, the \(C_t\) edges in the second, and a registered site supplies the change of chart. Hence the resulting turns between private slots are **known before** the missing matching \(T\) is provided. A selected polygon containing a private site gives exactly one turn incident to each of its two slots. Their union over all layers is a fixed graph \(J\) of maximum degree two, permitting parallel edges. Every slot has positive degree since the columns are independent. The degree is the same at both ends of every true \(T\)-pair.

For the proof of recovery, form a polygon complex with one vertex per \(J\)-component, and one edge for each unknown pair between the components of its two ends. Attach the selected polygons in their actual cyclic orders, each successive turn being the associated edge of \(J\). The link of a vertex is precisely that path or circuit of \(J\), with its slots as link vertices. Every material edge has one or two sides. The resulting complex is a compact surface, allowing boundary and either orientability. Equivalently use a vertex disk or half-disk for each circuit or path link and sew its incident polygon sectors. On an edge shared by two polygons the relative signs may give a twist; no orientability assumption enters.

The binary boundary vectors of the polygons span the entire vector space on the new edges. Since \(\partial_1\partial_2=0\), each edge joins one vertex to itself. In particular every missing pair stays within one of the already known components of \(J\). The surface has vanishing binary first homology. A connected compact surface with this property is a disk or a sphere. On either surface the loop edges at its one vertex give a noncrossing matching of the slots in their fixed link order: cap the boundary of a disk if necessary, remove a small disk about the vertex, and read the remaining edges as disjoint arcs. A path link has its natural linear order, closed cyclically across the cap sector. Thus the entire matching costs at most a product of Catalan numbers, bounded by \(4^s\). This proves the estimate.

### Exact count for two fixed partial matchings

There is also an exact elementary version before marking the closed polygons. Fix two partial matchings \(K,L\) on \(2s\) endpoints and complete them by an unknown perfect matching \(T\). Form the binary incidence matrix with a column per \(T\)-edge and a row per **closed** alternating \(KT\) or \(LT\) polygon. The number of perfect matchings with full column rank is zero if some component of \(K\cup L\) has odd size. Otherwise it is
\[
                   \prod_{H\in\pi_0(K\cup L)}
                          \operatorname{Cat}_{|H|/2}.
\]
A required first-chart to second-chart pairing is an additional restriction.

Here is a proof that also controls the endpoints of open paths. On a connected component of the triple with \(p\) pairs of \(T\), take one triangle at each of its \(2p\) points. Pair corresponding sides for each transposition of the three involutions, preserving its two corner types, and leave sides of fixed points unpaired. The vertex links are alternating paths or circuits, so this is a compact connected surface. If \(u,v\) count closed \(KT,LT\) polygons and \(w\) counts \(K,L\) components, Euler characteristic is
\[
                        \chi=u+v+w-p .
\]
Indeed the open \(KT\) components number half the count of \(K\)-fixed points, since \(T\) has none; their contribution to the vertices cancels precisely the corresponding excess in the number of \(K\) edges. The same applies to \(L\). Full column rank gives \(u+v\ge p\). If the surface has boundary its Euler characteristic is at most one. If it is closed, the sum of all \(KT\) row vectors equals the sum of all \(LT\) row vectors, so \(u+v\ge p+1\), while \(\chi\le2\). In either case \(w=1\). Every triple component is therefore a single, already fixed, even-sized \(K,L\) path or circuit.

On one fixed alternating circuit, the bipartite incidence graph with the \(KT\) and \(LT\) polygons as vertices and the \(T\)-pairs as edges is connected. Its binary columns are independent precisely when it is a tree. A leaf is a pair of \(T\) that is already adjacent on the fixed circuit. Removing that pair shortcuts the opposite fixed matching and removes its leaf vertex and edge from the incidence tree. Conversely inserting an adjacent pair makes a leaf. Induction, including the single-pair circuit, identifies precisely the noncrossing matchings. For an even-sized alternating path, add the absent end-to-end edge of its incomplete colour. This creates a fixed alternating circuit. For every \(T\) pairing wholly within the path, the added edge closes its unique open polygon of that colour. It adds one row to the incidence matrix. Adding this row preserves full rank in the forward direction, and removing it from a tree incidence matrix also preserves full rank because its rows sum to zero. This proves the formula. [Native three-involution surface calculation](when-the-six-return-diagram-reduces-to-a-surface.md)

### Genuine spheres with linearly many private slots

Use \(4m\) addresses \((a_i,b_i,c_i,d_i)\) and three layers. Put \(R=(c_1\cdots c_m)\) and
\[
 U=R\prod_i(b_i\ d_i),\quad V=\prod_i(c_i\ d_i),\quad
 X=\prod_i(a_i\ b_i)(c_i\ d_i),\quad
 Y=\prod_i(a_i\ d_i)(b_i\ c_i).
\]
Choose \((B_1,B_2,B_3)=(P,U,X)\), \((C_1,C_2,C_3)=(V,Q,Y)\), with \(P=XU^{-1}\) and \(Q=VYR\). Before joining the \(c_i\), both four-point products are full quartet cycles. Multiplication by \(R\) or its inverse joins them into one full clock. The \(B\) nonfull lengths sum to \(4m-1\) and \(PUX=1\). The \(C\) nonfull lengths sum to \(3m\) and \(|VQY|=m-1\). Thus both shift pair maps are planar. Each \(V\) chord is local in its \(P\)-quartet; in \(Q\), the \((b_i,d_i)\) chords are adjacent and the remaining \(c_i\) occur in \(R\) order. Thus both end-lobe pair maps are planar, as is the extra lobe consisting of alternating squares.

The full nonabelian triangle presentation gives one parallel-edge height for each address, with one common height set to one. The first two lobes identify the heights of all \(b_i,c_i,d_i\) by their \(U,V\) orbits. Each square of the last lobe contains one private \(a_i\) and three registered occurrences. Its relation sets this private height to the common one, since the four signs alternate. Thus the native group is trivial. There are \(m+1\) common-orbit components even after adding the parallel cells, and the end discrepancy is \(3m-1\). A direct decoder starts at \(a_i\) in the first clock, follows \(X,Y,X\) through three registered sites, and returns by \(Y\) to its second-clock name. The [rail checker](verify_shift_rail_clock_synchronization.py) recognizes these sphere tables through eight packets and tests the two-chart decoder.

### Arbitrarily many turns on a known graph of small cycle rank

Retain the same selected masks and register only the nonsingleton common orbits and one initial site if needed. The turn graph \(J\) can now have high degree. Write \(j=|E(J)|-|V(J)|+\kappa(J)\). For every compatible full-column-rank address matching \(T\), the graph \(J\cup T\) has total orientable embedding genus at most \(4j\). This yields the alternative logarithmic inventory bound
\[
                       O(rd+\log(b!)+j\log(2+j)).
\]
One can choose the polygon masks to minimize \(j\); the masks still cost only \(O(rd)\) bits.

To prove the genus bound, first give the polygon complex one vertex per component of \(J\), as above. The equality \(\partial_1\partial_2=0\) and full rank still force every \(T\)-pair to stay in its own \(J\)-component, irrespective of slot degree. Work in one connected component on \(2p\) slots. Each turn has a layer colour, and the turns of each colour form a matching on their active slots. The two slots of a true \(T\)-pair have exactly the same active colours. In any one colour its alternating polygons contain distinct \(T\)-pairs.

Suppose a polygon is a singleton row on the \(T\)-pair \(uv\). Then the fixed graph has an edge \(uv\) of that colour. Let \(t\ge1\) count all turn edges \(uv\), and let \(l\) be the common degree of \(u,v\). Remove these slots and the unknown pair. In each of the \(l-t\) other active colours, shortcut its two former neighbours by an edge. The removed singleton column can simply be deleted from the spanning row vectors. Polygons of other colours either remain unchanged or skip that pair, so the reduced columns are again independent. If the new graph has \(c'\) components, each of them contains at least one of the shortcut edges, since the original graph was connected. In particular \(c'\le l-t\), including the empty case. The new graph has two fewer vertices and \(l\) fewer edges. Its total cycle rank \(j'\) satisfies
\[
                       j-j'=l-1-c'\ge0.
\]

Assume inductively that the smaller components with their remaining matchings have orientable embeddings of total genus \(g'\le4j'\). In each choose one shortcut and open a small disk around its midpoint. Use the two resulting ends to connect its two incident sites to \(u,v\) respectively. These components can be assembled in parallel between \(u,v\) on the connected sum of their surfaces: a sphere with one hole per component provides one pair of disjoint arcs to each hole, as in a plane drawing of parallel edges with their middle disks removed. Include the \(t+1\) parallel turn and matching edges between \(u,v\) there. For each of the other \(l-t-c'\) shortcuts remove it and connect its two original neighbours to \(u,v\) by the prescribed two edges. Each extra edge can be drawn using at most one additional orientable handle. Thus the genus cost above \(g'\) is at most \(2(l-t-c')\le2(j-j')\). For a tree all these operations are planar; high slot degree alone supplies no extra inventory.

It remains to start the induction on a nonempty component with no singleton polygon. There are at least \(p\) rows by full rank, using in aggregate exactly \(2p-1+j\) turns. A row of length two is a *bigon*, involving two distinct \(T\)-pairs. If the number of longer rows is \(q\), and their total lengths sum to \(L\), then \(q\le j-1\) and \(L\le3(j-1)\), by subtracting twice the number of all rows. Form the graph \(H\) on the \(p\) pairs with one edge per bigon. Its binary row rank is \(p-\kappa(H)\), hence \(\kappa(H)\le q\). Its cycle rank is at most \((j-1)/2\): the number of bigons plus \(q\) is at most \((2p-1+j)/2\). The bigon turns on the original slots form a two-sheet graph cover of \(H\). Over a spanning forest of \(H\) its two copies, with all the \(T\)-rungs between corresponding vertices, have a planar drawing (the prism of each tree is planar by leaf insertion). There are at most twice the cycle rank of \(H\) further bigon edges and at most \(L\) longer-row edges. Adding them one per handle gives genus at most \(4(j-1)\), as required.

For the count, the turn graph has at most \(2d\) edges. Indeed each turn uses at least one physical \(B_t\)- or \(C_t\)-transposition of an extra layer, these uses being disjoint, and each of the two full-clock length budgets is at most \(d-1\). Use a [genus-bounded map code](the-exact-cost-of-planar-cycle-support-in-the-two-hamilton-routes.md) for each \(J\cup T\), marking the unknown pairs and giving each turn its layer colour. Components are recorded in the order of their least previously named slot. In each, root at that slot, so its correspondence with the fixed connected \(J\) propagates uniquely along the turn edges: a slot has at most one turn of any colour. The layer colours cost \(O(d\log(2+r))\subseteq O(rd)\) overall. This recovers every unknown pair and proves the count.

The [independent partial-matching checker](verify_two_partial_clock_matchings.py) tests all 86,944 triples through six slots against the exact Catalan product, including fixed ends.
