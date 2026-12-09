# Counting triangulations with few short meridians in every opening

Let `K(T)` be the maximum, over all dual spanning trees of a triangulation `T`, of the number of distinct primal-edge meridians of raw length one or two after opening. Count face-pairing tables up to isomorphism, allowing generalized triangulations and arbitrary vertex counts.

**Theorem.** The number of closed connected orientable mod-two homology spheres on `N` tetrahedra with `K(T)≤k` is at most

    C^N (k+1)^(620k)

for an absolute constant `C`. In particular it is exponential for `k=O(N/log(N+1))` and `exp(o(N log N))` for `k=o(N)`. The hypothesis concerns the best opening of *each same-size table*. An opening with few short returns can coexist with another opening with many.

## Removing looped vertices and recovering them

Start with the four-regular dual multigraph `G`. While there is more than one vertex and some vertex `z` supports a loop, remove `z` and the loop and replace its other two incident edges by a single edge joining their other ends. Connectedness rules out a second loop at `z`. If the other ends coincide, the replacement edge is a loop. Connectedness and four-regularity persist. The process ends at a single vertex with two loops or a connected loopless four-regular multigraph `H` with at least two vertices. Any sequence of these removals suffices.

Fix a representative of the ending graph, order its edges and distinguish the two end incidences of each edge, including a loop. To invert a removal on one edge, insert a new vertex between its end incidences and add a loop there. There are three child edges in specified roles, from the first end to the inserted vertex, the new loop, and the edge to the second end. Fix end conventions for future expansions on the children. Repeated insertions on the same original edge thus have an ordered ternary tree as a record, with one internal node per removed vertex. Expansions on different child edges commute. Conversely the trees reconstruct the expanded unlabelled graph, even when both ends of an edge coincide. For a fixed ending graph the ordered list of all these trees has `2|V(H)|` roots and `N−|V(H)|` internal nodes. A preorder bit for an internal node or leaf decodes the entire list in at most `2|V(H)|+3(N−|V(H)|)` bits. The singleton ending graph therefore contributes at most exponentially many duals by itself. This inverse counts outputs without recording an ordering of the removed vertices.

## Lifting many leaves of the simple graph

For a loopless ending graph write `J` for its underlying simple graph and `b` for the number of vertices of `J` of degree different from two. Apply Bankevich and Karpov's Theorem 1 to the connected simple graph `J` (at least two vertices). It supplies a spanning tree with at least `(b−2)/4+2=(b+6)/4` leaves. Select at least one fifth of these leaves pairwise nonadjacent in `J`, since its maximum degree is four. Denote this set by `P` and lift the tree to `H` by choosing one physical edge above each tree edge. [Bankevich–Karpov, Theorem 1 and simple-graph convention](https://arxiv.org/pdf/1111.3266#page=2)

The expansion above each edge of `H` is a connected graph with two distinct old terminals. The only intersections between these graphs lie at old vertices. Each terminal has degree one within its individual graph: inserting a vertex on an edge preserves the incidences of the original terminals. In particular removing either terminal from this graph leaves a connected graph containing the other terminal. On each lifted tree edge take a spanning tree of the whole expanded graph. On each cotree edge use two trees, one consisting of an isolated terminal and one spanning everything else. Isolate the endpoint in `P` when there is one. The independence of `P` ensures that there is never a demand to isolate both terminals of an edge. This also works on an unexpanded single edge.

Together these local trees give a spanning tree of the original graph: the tree-edge pieces form a subdivision of the lifted spanning tree with trees attached, and each remaining nontrivial piece is attached at just one old vertex. Every `p∈P` has degree exactly one in that tree. It has no dual loop in the original graph since all its incident pieces join distinct old vertices and expansions preserve its individual end incidences. No expansions add an adjacency between old vertices, so `P` is still independent in the full dual.

To track the constant, start the [independent leaf exchange argument](tree-exchanges-for-short-native-meridians.md#independent-leaf-exchanges) with this already independent `P`. If the current opening has `q` short meridians, at most `10q` leaf choices use a selected cotree face bearing an exceptional length. Deduplication of targets and the conflict selection leave at least `(|P|−10q)/21` simultaneous distinct short meridians in a new opening. Hence

    K(T) ≥ max{q,(|P|−10q)/21} ≥ |P|/31 ≥ (b+6)/620.

This holds for *each* loopless ending graph of the table. The loop insertions were used only to recover a spanning tree in the original graph; no manifold triangulation on the ending graph is required.

## Counting the remaining graphs

If `b=0`, the connected simple `J` is a cycle and its length is enough to encode it. Otherwise suppress the interiors of the maximal paths of degree-two vertices of `J`. The resulting connected multigraph has `b` vertices, maximum degree at most four, and at most `2b` edges. Closed paths returning to their exceptional endpoint become loops. To encode this multigraph choose a rooted plane spanning tree, record the at most four slot positions at each vertex, and pair the remaining half-edges. There are at most `b+1` edges outside that tree. Thus the number of possibilities is at most `C^b(2b+1)!! ≤ C₁^b(b+1)^b`, also for `b=1`. This uses unnamed vertices: the tree traversal supplies the slot names. Subdivision lengths along the at most `2b` ordered edges cost `exp(O(N))` by a weak composition. Restoring the multiplicity, from one through four, of each edge of `J` costs another exponential factor. The edge ordering used for these records and for the ternary trees can be taken from the decoded graph or any fixed representative.

This recovers the original dual multigraph. Assigning its four half-edges at each vertex to tetrahedral facets and a triangle bijection on every paired face costs at most `(4!)^N 6^(2N)`. It covers the subset satisfying the manifold and homology promises. Summing over all sizes and `b≤620k` is absorbed in `C^N`: pointwise `(b+1)^b≤620^b(k+1)^(620k)` and `b≤N`. A rooted tetrahedral flag or a marked dual spanning tree likewise costs only an exponential factor. This proves the theorem.

## Where the count leaves genuine group eliminations

Consider any fixed `A>0`. Tables with `K(T)≤A N/log(N+1)` already have exponential count, with the constant allowed to depend on `A`. Every remaining table admits an opening with at least `K(T)/3` distinct generator eliminations by short relations; at one vertex it admits `K(T)`. They preserve the entire fundamental group and need no free cancellations. In particular a family growing as `exp(ε N log N)` along a subsequence, for fixed positive `ε`, would retain that order of growth after restricting to tables admitting linearly many such eliminations: discard `K(T)≤δN` for any `620δ<ε`. For a family of slower superexponential growth one can discard any fixed `A N/log(N+1)` cutoff at exponential cost.

The diagram left by the eliminations may have higher generator valences. Neither the spanning-tree guarantee nor the present counting bound can be reapplied there without an additional reconstruction theorem. The unrestricted original-size estimate remains [`C^N N^(6N/19)`](three-entry-tree-pivots.md).
