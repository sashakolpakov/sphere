# The \(K_4\)-minor threshold for pairwise Schreier comparisons

Fix a finite connected simple graph \(\Gamma\) with named vertices. For each vertex \(i\) take a perfect matching \(s_i\) between two named shores of size \(n\). Require the union of the matchings to be connected. For each edge \(ij\) of \(\Gamma\), fill every alternating \(i,j\) circuit by a disk. Let \(A_\Gamma(n)\) count the tables with trivial filled group up to independent site relabelling on the two shores.

Equivalently choose one matching as the identity, take the transitive action of \(F_{|V(\Gamma)|-1}\) given by the others, and fill the based first returns of \(s_i^{-1}s_j\) for the edges of \(\Gamma\). All counts and tests use actual subgroups up to conjugacy. A repeated comparison gives the same relators and may be erased.

* If \(\Gamma\) has no \(K_4\) minor, then \(A_\Gamma(n)\le \exp(O_\Gamma(n))\).
* If \(\Gamma\) has a \(K_4\) minor, then \(A_{K_4}(n)\le A_\Gamma(n)\). In particular \(S(N)\le A_\Gamma(12N)\) for the unrestricted unmarked sphere count.
* For **every planar** connected \(\Gamma\) with \(e\ge1\) edges, \(A_\Gamma(n)\le192e\,S(8en)\). Thus among fixed planar comparison graphs, each graph either has the proved exponential inventory or retains the entire unrestricted sphere growth question at linear cost, according to the \(K_4\)-minor test.

For the [regular 288-sheet parent](a-rank-three-quotient-inside-the-regular-288-cubic-parent.md), filling its 96 Klein rows and 24 internal cube rows leaves exactly this model with \(\Gamma\) the cube, \(8\) matching colours and \(12\) distinct comparisons. Its four contracted dimers provide the \(K_4\) minor used by the rank-three quotient there. Deleting a comparison removes a native return family. Identifying colours along a connected branch set uses the native comparisons on that set to identify the duplicate matching edges.

## Triangle pieces and their gluing

First let \(\Gamma\) be a 2-tree on at least three vertices. Its triangles form bags of a tree decomposition with adjacent bags meeting along an edge. Start with the first triangle; each subsequent triangle attaches along its old edge to any existing bag containing that edge. The bags containing any specified colour form a subtree, as do the bags containing any specified pair.

For each bag take the union of its three matchings and cap all their alternating circuits in pairs of colours. The components are closed orientable surfaces. Indeed the three incident edges at a site have a triangular link, and rotating the three colours in opposite orders on the two shores gives the oriented surface with the specified circuit boundaries. This allows parallel matching edges. Across an adjacency of bags, the shared system of two matchings, including its disks, consists of disjoint closed disks, one for each two-colour circuit.

Build a graph \(T\) with a vertex for each connected surface component of each bag. At each bag adjacency insert one edge of \(T\) for every common disk, joining its two component vertices. The union of the bag complexes along these identifications is precisely the original filled complex. Every bag contains all sites. A shared matching or disk is identified throughout its whole subtree of appearances. Thus all site, edge and disk identifications agree with the global table. The graph \(T\) is connected. Its vertex groups are the surface groups and its edge groups are trivial. Attaching the bags in subtree order, or inserting mapping cylinders for the subcomplex inclusions and applying van Kampen, gives
\[
        \pi_1 \ \cong\ \mathop{*}_{v\in V(T)}\pi_1(\Sigma_v)
                         * F_{\,|E(T)|-|V(T)|+1}.
\]
In particular passing is exactly the condition that every \(\Sigma_v\) be a sphere and \(T\) be a tree.

Here is the count of possible identifications. Root \(T\) and give each of its planar components a rooted map record with its bag name, edge colours and shores. The total number of site occurrences is \(2n\) times the fixed number of bags. Rooted plane maps with these finite decorations cost \(O_\Gamma(n)\) bits in total: encode a spanning tree, the positions of the remaining half-edges, and their noncrossing pairing in the complementary disk. Sizes of records, if separately needed, have unary total \(O_\Gamma(n)\).

At a component, a port specifies a neighbouring bag and a disk of the corresponding colour pair. The complete port list is known from the rooted map and the fixed decomposition; the same disk can provide distinct ports towards different neighbours. For each nonroot component record its parent port. There are at most a fixed multiple of the component size possible ports, so all these choices together cost \(O_\Gamma(n)\) bits. Order the children by the canonical port order of their parent. Transmit the rooted ordered tree and the component records in that order. This pairs **every** port without giving numerical sheet or component names.

Along a paired disk with alternating boundary length \(2l\), there are at most \(2l\) identifications of its boundary preserving the colour and shore data. The coloured circuit is determined after the image of one starting site and traversal direction have been chosen. For each fixed adjacency of bags the sum of the \(l\)'s is \(n\), so the logarithm of the product of these choices is \(O_\Gamma(n)\). These boundary identifications reconstruct all the global matching arrows up to site isomorphism. This proves the claimed bound for 2-trees. It avoids charging a permutation for the list of disks.

Every \(K_4\)-minor-free graph is a subgraph of a 2-tree. If the completion has additional vertices, partition them among the old vertices by an arbitrary forest rooted at the old ones, forming connected branch sets. Assign each new vertex the matching of its assigned old vertex. The comparisons on the forest identify the duplicate arrows, and all original comparisons are available. A passing original table therefore gives a passing completed table, which recovers its restriction to the named old vertices. The graphs on one or two vertices also satisfy the bound directly. [Partial 2-tree characterization, Theorem 9](https://perso.limos.fr/ffoucaud/Publications/Papers/J23_K4minorfree_JCTB_2017.pdf#page=7)

## The other minor direction

In a connected graph with a \(K_4\) minor, enlarge four connected, disjoint branch sets witnessing the minor until they cover all vertices, retaining their pairwise adjacencies. Assign the same matching to every vertex of a given branch set. Within each branch set, the comparisons of equal matchings provide one digon per arrow along each edge of its spanning tree, identifying all copies of that arrow. Between branch sets, all six distinct comparisons are supplied, and all additional ones repeat them. This identifies the filled group with that of the original four matching colours. Take one preselected representative from each fixed branch set to recover all four matchings. The [flag action](pure-triple-origamis-encode-sphere-triangulations.md) on \(12N\) sites per shore recovers an arbitrary \(N\)-tetrahedron sphere and satisfies the six comparisons.

## Realizing a fixed planar comparison graph in the four-colour mother

Choose a cellular plane embedding of \(\Gamma\) and let \(B\) be its set of \(4e\) incident flags, retaining side occurrences at bridges. Its three rank exchanges \(r_0,r_1,r_2\) are fixed-point-free involutions. The flag graph is connected and bipartite, and filling its bicoloured circuits yields the cellularly subdivided sphere. Let \(j(b)\) be the vertex of the flag \(b\). Flags with the same \(j\) form a connected subgraph, as one walks around that vertex using the two ranks that preserve it. The remaining rank crosses the incident edge and changes \(j\) to its far endpoint.

On the \(2n\) old sites times \(B\) use the three flag exchanges in the second coordinate and a fourth colour
\[
                          U(f,b)=(s_{j(b)}f,b).
\]
These four involutions act transitively: inside a fixed old site the three exchanges reach every \(b\), and the fourth move realizes every prescribed matching. The new shore sign is the sum of the old site sign and the flag sign modulo two.

First fill all circuits between internal colours. Each copy of the flag sphere then contracts to a vertex for fundamental-group purposes. For an internal exchange from \(b\) to \(b'\) with \(j(b)=j(b')\), its circuit with \(U\) identifies the corresponding parallel \(s_j\)-arrows at each old site. Connectivity within each \(j\)-fibre identifies all copies. When \(j(b)=i\) and \(j(b')=j\) differ, that circuit projects to a whole \(i,j\) alternating circuit. After contracting the internal moves, the old circuit occurs with exponent one. Each successive \(U\)-step advances one old edge and the intervening exchange toggles \(b,b'\). The old circuit is even, so closing it also restores the template flag. Every old circuit for each edge \(ij\) arises using such adjacent flags, and every other circuit of the new system has already been accounted for. Thus the two filled groups are identical.

The new four-colour bipartite table has \(2n|B|=8en\) chambers. Triviality of its filled group makes it an unmarked sphere by the [four-colour stabilizer criterion](universal-periodic-sphere-anchor.md#a-sphere-test-inside-the-chamber-stabilizer). To decode from that sphere, rank labels on a starting tetrahedron determine all four edge colours in the dual table, with at most 24 choices. The projection to the named template \(B\), under which \(U\) fixes \(b\), propagates uniquely from any one flag: at most \(|B|\) choices. Contract the components of the internal moves to recover the old sites, and read \(s_{j(b)}\) on their \(U\)-arrows. The two shore choices then complete the old table. Hence there are at most \(48|B|\) readings per unmarked output, giving the stated inventory.
