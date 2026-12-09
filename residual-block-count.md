# Counting by the sizes of the blocks of the remaining triple-edge graph

This refines the [triple-edge reduction](triple-junction-cycle-bases.md). A linear number of its degree-four vertices need not carry a factorial counting cost: articulation points and small blocks can be encoded exponentially.

Let a connected graph G of maximum degree four carry a mod-two cycle basis represented by polygonal walks, with at most three raw side occurrences at every edge. Perform the free edge–disk peeling and vertex-link normalization of that reduction, and let S be the remaining graph of triple edges. Its nonempty connected components have degrees two and four. For every block B of S, let j_B be the number of vertices of degree four **within B**, and let t_B be its minimum Euler genus. Loops and two-edge cycles are allowed as blocks. Put
\[
 D(S)=\sum_B j_B\log(j_B+1),\qquad
 D_g(S)=\sum_B\min(j_B,t_B)\log(j_B+1).
\]
A cyclic block has j_B=t_B=0 and contributes zero. All logarithms are natural.

**Theorem.** The number of unlabelled n-vertex graphs admitting this data with D(S)≤D is at most exp(Cn+D). The same bound holds with D_g in place of D. For uncoloured tetrahedral face pairings of size N the bound is exp(CN+D). The witnesses are existential and are not themselves enumerated. In particular D_g=O(N), or the stronger D=O(N), suffices for exponential counting. The bound permits arbitrarily many blocks, unbounded lengths of degree-two paths, and a linear total number of degree-four vertices.

## Encoding the graph before the removed edges are restored

First consider a known connected spanning subgraph F of a graph of bounded degree. Suppose its edges outside a specified family of disjoint connected Eulerian graphs B are bridges. The B have degrees two and four. Contracting each B gives a tree whose remaining vertices are the ordinary vertices of F.

For a noncyclic B suppress its degree-two vertices. Its core is a connected 4-regular multigraph on j=j_B vertices and 2j edges. Such cores have at most C^j(j+1)^j unlabelled possibilities. One elementary encoding chooses a plane rooted spanning tree and numbered ports, and pairs its 2j+2 remaining ports. The resulting factor (j+1)^(j+1) loses only one extra factor j+1, which is absorbed in C^j. Loops and multiple edges are included. A cyclic B has just one core type. Assigning all subdivision lengths, with a prescribed linear total, costs exponentially many choices by the composition bound.

For the genus alternative, a cellular embedding of a core with minimum Euler genus t has a spanning tree in its face dual. Deleting those dual-tree edges leaves a connected graph of cycle rank t. Seed that rank, then restore the removed edges leaf-to-root, charging the original face perimeters, whose sum is 4j. The [multiradius graph count](dual-cycle-basis-length-count.md) gives at most C^j(j+1)^t such cores. Taking the smaller of this and the preceding unrestricted code yields the cost C^j(j+1)^min(j,t).

Encode the contracted tree as a plane rooted tree, with ordinary and core nodes distinguished, and record the vertex counts allocated to its nodes. Plane trees and these size compositions cost exponentially in the total size. Each core code provides deterministic names and an order on its ports. Choose its parent port, mark all ports used by tree edges, and attach its children in the order of these marked ports. The parent-port choices cost at most the product of 4|V(B)|, which is exponential in the total number of core vertices and subdivisions. Child order entails no permutation factor. Ordinary tree vertices have boundedly many port choices. Hence the logarithm of the number of codes for F is at most
\[
 O(n)+\sum_B j_B\log(j_B+1),
\]
or the corresponding smaller genus expression. The same coding includes bounded local vertex and edge labels.

Now suppose the other edges of G can be inserted from F with total path-length charge W. Annotate their free ports by their witness distances. The deterministic multiradius queue works with the entire F installed initially: there are still at most Cn A^d tests at radius d, and the total positive-index entropy is O(n+W). It therefore extends the code with O(n+W) bits. No order of insertions or matching of labels between different cores is recorded freely.

## Applying this code to the triple-edge reduction

The reduction retains all of S and a forest of edges outside S. After contracting each component of S, this forest is a tree. Every omitted edge can be restored for total charge at most the original disk-perimeter sum, at most three times the original number of edges.

There are two harmless local expansions needed to put this into the disjoint-core form. When the reduction split disconnected vertex links, join the split copies by an auxiliary star instead of identifying them at a point. The incidence forest proved in that reduction makes these auxiliary edges bridges between split pieces. There are at most four copies at an original vertex. Each split copy has at most three original incident directions and receives one star edge, and the star centre has degree at most four. The expanded graph therefore still has bounded degree and linear size. Mark these stars for later contraction.

Next split each articulation vertex of S into its copies in its blocks, joined by an auxiliary bridge. An Eulerian degree-four graph has no bridges, and at an articulation its incident blocks each use a positive even number of directions. There are therefore exactly two incident blocks, each using two directions. Each copy has degree three after the bridge is added. A single loop is treated in the same way if another cyclic block meets it. The block incidence graph is a tree, so the added edges are bridges. Each block remains Eulerian with degrees two and four. There are only linearly many added vertices and edges.

Original turns can be routed through these marked local trees. Each turn uses boundedly many auxiliary edges, so expanding the restoration witnesses multiplies their total length by an absolute constant. Thus the known initial graph is now a bridge tree of disjoint blocks, with linear size and W=O(n). Apply the preceding code and contract the marked auxiliary trees. The marks cost O(n) bits and recover the original graph uniquely. At bounded-degree nodes, port labels and affine face maps add only O(N) bits for tetrahedral pairings. This proves the theorem.

## Scope

This is an evaluated upper bound and strengthens the earlier C^N(N+1)^J criterion. For example, bounded j_B gives D=O(N) even when the number of blocks and their total degree-four count are linear. The [knot-exterior construction](spherical-triple-junction-obstruction.md) obstructs a universally small total junction count; it does not by itself bound or lower-bound D_g. No universal O(N) bound for either expression on sphere triangulations is proved here. The remaining full problem includes sphere inputs with large blocks, unless a further length estimate or recoverable recoding removes them.


The same assembly applies to other exponentially enumerable block families. [Excluded-minor consequences](residual-minor-count.md). [Local sphere criterion and recognition](triple-junction-local-spheres.md).
