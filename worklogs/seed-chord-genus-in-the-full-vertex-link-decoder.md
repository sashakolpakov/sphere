# A surface carrying only the undecoded edge partners

Let \(T\) be an oriented closed connected generalized triangulation with \(N\) tetrahedra and spherical vertex links. The following bound holds in the [full flag action](../stallings-graphs-five-passports.md) and allows arbitrary vertex count, edge degrees and loops.

Choose an actual spanning tree of the primal graph and mark a set \(D\) of further primal edges. Starting with the partners at all these edges, apply the rule that two registered sides of a triangle determine its remaining side. Use the full edge-star identification whenever any flag in that edge is registered. Call the choice sufficient if this reconstructs every edge partner. Taking all unused edges is always sufficient.

There is a cyclic ordering of the remaining edge ends determined by an exponential-size family of rooted vertex-link and tree records described below. Restrict this order to the \(2r\) ends of \(D\), \(r=|D|\). Their unknown pairing is an oriented one-vertex chord diagram. If it has genus at most \(h\), the input has a code in an inventory of size
\[
                     C^N\max(1,4h)^{2h}.
\]
The bound is for the union over all sufficient choices with this property. In particular it suffices that some choice obeys \(h\log(2+h)=O(N)\); \(r\) itself can be linear.

### Initial data and exact propagation

Keep the union of the vertex links, triangulated spheres with a total of \(4N\) corner triangles. These are exactly the residues of the flag graph on the known colours \(1,2,3\); a vertex of a link is one end of a primal edge. Number the flags in each rooted link by a deterministic traversal. Rooted planar maps of total size \(O(N)\), a list of their sizes and a rooted ordered tree of their vertices have at most \(C^N\) possibilities. Here the tree vertices represent the whole link records. Mark the tree-contact stubs in each link and the incoming contact if there is a parent. Order the child contacts by their link traversal. Place their subtrees in that order in the tree record. This reconstructs all tree partners without a permutation of child subtrees. A root flag choice per link also fits the same cost.

A pair of edge ends must identify the complete two-colour \(23\)-circuits of their stars, respecting colours. Mark one flag at every stub in advance. For a partnered pair choose these marks to correspond under the original missing \(s_0\)-matching. All these flags together have an exponential number of readings: for an edge of degree \(d\) there are \(2d\) flags on each end circuit, and the sum of edge degrees is \(6N\). One chosen flag image now propagates around the circuit by commutation with \(s_2,s_3\).

List all stubs in preorder of the rooted tree of links, and within each link use its rooted traversal. Mark all \(D\)-endpoints and record their pairing in the induced cyclic order. Its cost is counted below. These registrations start a deterministic closure. For clarity set \(t=s_0\) and \(u=s_1\). The native relation is \(tut=utu\). If \(x t\) and \((x t u)t\) are known, it gives
\[
                   (x u)t=((x t u)t)u .
\]
Each newly determined flag image extends immediately to its whole \(23\)-circuit and to the reverse match. This is the two-known-sides triangle rule on the actual six-flag \(01\)-orbit, including any identifications of primal vertices. Thus the data reconstruct the entire flag graph on every sufficient input. The closure may be iterated in fixed flag order and requires no encoded elimination sequence.

### Counting the unknown matching

In a rooted genus-\(g\) chord diagram with \(r\) edges, choose a dual spanning tree. Deleting its edges leaves one face at the vertex and exactly \(2g\) edges, by Euler characteristic. Mark the \(4g\) ends of those edges in the original cyclic order, at cost at most \(2^{2r}\), and pair them in at most \((4g-1)!!\) ways. This reconstructs the one-face core. Its boundary walk orders all other marked attachment slots: at each interval between retained ends, use the original order of the omitted ends in the appropriate direction. For \(g=0\) the core is a disk with the original cyclic order. The deleted edges now form disjoint chords in the core face; they cost at most \(4^r\) by noncrossing matching enumeration. Restoring them recovers the original diagram. Summing over \(g\le h\) and using \(r=O(N)\) proves the bound.

One can also stream all seed pairs in source endpoint order using a self-delimiting signed difference of their stub positions. This costs \(O(N)+O(\sum_{(i,j)\in D}\log(2+|i-j|))\) bits. If the seed matching splits into a bounded number of noncrossing pages, mark its page on each endpoint and give one Catalan matching per page. This too costs \(O(N)\). These alternatives keep the triangle-closure condition.

For a discrete Morse matching with one critical vertex and \(k\) critical edges in an honest simplicial triangulation, take the vertex–edge matched pairs as the primal spanning tree and the critical edges as \(D\). Acyclicity makes the vertex–edge matches a tree. For the remaining edges, order the edge–triangle matches so the two other sides of the matched triangle precede its matched edge. Such an order exists because a dependency circuit would be a closed gradient path. Thus this is a sufficient choice. Marking the \(2k\) endpoints on the atlas and allowing every pairing gives the more elementary bound \(C^N(2k-1)!!\). In particular perfect Morse matchings require no extra pairings.

More generally, if a partition of the marked seed ends into prescribed pieces is itself specified using \(O(N)\) bits and no seed goes between pieces, use the inherited end order in each piece separately. Their size costs sum to \(O(N)\). The exceptional factor becomes \(\prod_j\max(1,4h_j)^{2h_j}\) for the individual genera. This can count linearly many positive-genus pieces when their genera are bounded.

The estimate charges the unknown seed pairs. The flag transitions recovered by a long closure cascade need no individual arcs on the coded surface. Consequently the [congestion lower bound on surfaces carrying all original transitions](surface-routing-cost-for-the-full-mother-action.md) does not impose a lower bound on this seed genus. Whether every sphere admits a sufficient choice with linear coding cost remains a separate assertion.
