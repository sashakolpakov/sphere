# A uniform exponential bound for cyclic-power fillings of a free mother group

Fix an integer \(q\ge1\). Let the free group on \(A,K\) act transitively on \(d\) sites by \(a,k\). In its point stabilizer, kill every based first-return cycle of \(A\) and \(K^q A\), and denote the result by \(Q\). For an integer \(b\ge0\), the number of simultaneous conjugacy classes of these actions satisfying \(b_1(Q;\mathbb Q)\le b\) is at most
\[
                          C^d (2d)^{O(b)}.                              \tag{1}
\]
This applies to every fixed filled group and to all rational-homology-sphere groups together. It remains exponential for \(b=O(d/\log(d+1))\). The constant is absolute, even if \(q\) varies with \(d\). The two filled words can be conjugated independently within the mother group. The estimate uses their cyclic-power form.

Put \(h=k^q\), \(b'=ha\), and take the bipartite incidence graph \(I\) of \(\langle a,h\rangle\)-orbits \(U\) and \(k\)-cycles \(J\), with an edge per \(h\)-cycle. Let \(\beta\) be its graph rank. Write \(q_J=q/\gcd(q,|J|)\) and set \(M_{UJ}=q_J\) times the number of edges of \(I\) between \(U,J\). Let \(g_U\) be the genus of the connected permutation pair \(b',a^{-1}\) restricted to \(U\), given by
\[
             2g_U=|U|+2-c_U(a)-c_U(b')-c_U(h).
\]
Then the full integral abelianization is
\[
 H_1(Q;\mathbb Z)\ \cong\
 \mathbb Z^{\,\beta+2\sum_U g_U}\ \oplus\
 \mathbb Z^{\#\{J\}}/\langle\text{rows of }M\rangle .                    \tag{2}
\]

Indeed introduce \(D=K^q\) and split the Schreier presentation into its \(U\) and \(J\) parts as in the [cube calculation](a-catalan-count-for-all-finite-positive-triangle-matchings.md). After the \(A,DA\) returns are filled on a fixed \(U\), the local group is free on the cycles of the incidence graph of its \(a,b'\) orbits. The \(h\)-cycles are the oriented face boundaries of its bipartite rotation system (rotate by \(b'\) and \(a^{-1}\)). In the edge chains these boundary columns form the signed incidence matrix of the connected dual graph, transposed. They have just their total-sum relation and span a primitive sublattice, as is seen by a dual spanning tree minor of determinant one. The complementary free rank in local homology is \(2g_U\). Equating each \(h\)-boundary to \(q_J\) times its containing \(k\)-cycle generator gives one row of \(M\) per \(U\), with consistent sign by orienting all \(h\)-cycles by \(h\). The \(\beta\) letters for basing outside a tree never occur in abelianized identifications. This proves (2).

To count, \(\beta+2\sum g_U\le b\). Each \(U\) gives a rooted bipartite map with \(|U|\) edges and genus \(g_U\), recovering both \(a\) and \(h\) up to simultaneous renaming. Such rooted maps of size \(m\) and genus \(g\) have at most \(C^m(2m)^{O(g)}\) possibilities. Here is a direct encoding. Delete the primal edges of a dual spanning tree. The remaining connected map has one face. At genus zero this is a plane tree. At positive genus its graph rank is \(2g\). Prune its trees and suppress its degree-two vertices. The resulting kernel has at most \(4g-2\) vertices and \(6g-3\) edges, so both its pairings and cyclic orders can be specified by \((2m)^{O(g)}\) choices using numbered halfedges. Reinsert paths and ordered forests at corners with \(C^m\) choices. In the single face, the deleted edges are noncrossing arcs. Record their ends as an ordered list at each corner and a noncrossing matching, again with \(C^m\) possibilities. Root and colour choices fit the same bound, including a one-vertex tree with no edges.

Root a spanning tree of \(I\) and record its plane shape. At \(U\) order child attachments by the boundary positions in its rooted map. Mark its parent boundary when present, and its boundary positions for missing edges. At \(J\), use the cyclic order in which \(k\) visits its \(e=\gcd(q,|J|)\) constituent \(h\)-cycles. Reserve this order as the order of the children, starting after the parent (or mark a start at the root). Mark the positions for its edges outside the spanning tree in this order. These subsets and one start or parent mark per component use \(O(d)\) bits. Pair the missing incidence positions in \(O(\beta\log(2d))\) bits. This recovers the actual cyclic order of the incident boundaries even at unbounded degree. Component sizes have exponential total inventory. It remains to identify the action of \(k\) between consecutive named \(h\)-cycles at \(J\). Their common length is \(m=|J|/e\). Since \(k\) commutes with \(h\), one shift per cycle determines all the maps, costing at most \(m^e\) choices. The logarithm is at most \(em=|J|\), independent of \(q\). Keep the choices with \(k^q=h\). The decoded \(a,k\) are determined up to simultaneous relabelling. This proves (1); the same codes even bound the union of actions over positive \(q\).

The proof treats arbitrary transitive actions, including primitive ones. It bounds the two-word filled problem for all degrees. Applying it to the general sphere count would require a reduction of the other simultaneous return words with comparable size and multiplicity.

The [integral check](verify_cyclic_power_schreier_fillings.py) compares (2) with the direct first-return relation matrix for all transitive named pairs through four sheets, at powers 1, 2, 3, 4 and 6, in 2,280 cases.
