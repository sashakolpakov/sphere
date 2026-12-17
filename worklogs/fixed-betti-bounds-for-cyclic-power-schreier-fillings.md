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

## Several independent powers and additional return words

The same estimate on \(F(A,K_1,\ldots,K_s)\) holds for fillings along
\[
                 A,\qquad K_s^{q_s}\cdots K_1^{q_1}A .
\]
For fixed \(s\) it is \(C_s^d(2d)^{O(b)}\), uniformly in the positive exponents. Applying a free-group automorphism to both words preserves the result by precomposing the actions.

Put \(p_0=a,\ p_i=k_i^{q_i}\) for \(1\le i\le s\), and \(p_*=(p_s\cdots p_0)^{-1}\). The central parts \(U\) are the orbits of all \(p_i\). On each, use one white vertex per site, one coloured black vertex per cycle of each \(p_i\), and one edge from each white site to its cycle in each colour. Rotate colours around each white vertex in index order and use the \(p_i\) at the black vertices. The faces are the cycles of the product, giving
\[
                   2g_U=2+s|U|-\sum_{i=0}^s c_U(p_i)-c_U(p_*).
\]
This rooted map recovers the tuple, and has \((s+1)|U|\) edges. In the free central Schreier group the \(p_i\) and \(p_*\) cycles are the boundary words: the rotation system of a base rose with consecutive paired halfedges reads each generator once and their inverse product. Lifting gives the indicated cycle lists. Fill the \(p_0,p_*\) cycles. The remaining boundaries in local homology have the sole sum relation and a free complement of rank \(2g_U\), by the dual incidence argument above.

The remaining vertices of \(I\) are the cycles \(J\) of all \(k_i\), tagged by \(i\). Edges at \(J\) correspond to its \(p_i\)-cycles and have attaching power \(q_i/\gcd(q_i,|J|)\). The joining-arrow presentation gives (2) with these data. The map sizes sum to \((s+1)d\). The rooted incidence tree records the cyclic order at each \(J\), and the total cost of all shifts is \(O(sd)\) bits, proving the bound.

If additional words are filled and the final rational first Betti number is at most \(b\), let \(t\) be the total number of their first-return cycles on the actual sheets. Each relator kills at most one rational homology generator. The same estimate therefore holds with \(b+t\) in place of \(b\), allowing \(t=O(d/\log(d+1))\) extra returns at exponential cost.

One can also put several independent generators in the product and fill each of them individually, in any interleaving with the power factors. Include each as its own colour in the central map and cap that boundary family alongside \(p_0,p_*\); it requires no cyclic vertex in \(I\). Provided at least one power factor remains, each central component has at least one such incident boundary, so the same single sum relation and free-rank formula apply. The exponential constant depends only on the total number of colours. The direct integral verifier additionally checks two simultaneous powers in 404 transitive named examples through degree three.
