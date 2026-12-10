# Sparse return tests on a registered permutation

One set of extra occurrences can remove free homology of linear rank left by another. The tetrahedron cost can be charged to the supports of the individual tests. For a moving involution it is \(O(m+\sum_j|\operatorname{supp}\omega_j|)\), even when the number of tests grows. The construction uses one registered permutation throughout. Its group and inverse are explicit.

## A simultaneous move and its surface

First use the triple model of the [partial-surface test](projective-plane-cuts-for-registered-returns.md). Choose \(m\) different selected generators. Write \(a_i,b_i\) for their two selected occurrences, \(c_i\) for the omitted occurrence and \(\gamma_i=\sigma^{-1}c_i\). Write triples in oriented order \((a_i,b_i,c_i)\). Given *any* permutation \(\rho\in S_m\), add a new triple \(E_i\) per generator. Place the consecutive packet \(E_{\rho i,c},E_{\rho i,a},E_{\rho i,b}\) just before \(\gamma_i\) on the circle. Prefix \(E_{i,a},E_{i,b}\) in their respective selected returns immediately before \(a_i,b_i\). Send \(\gamma_i\) to \(c_{\rho i}\) and \(E_{\rho i,c}\) to \(E_{i,c}\). All other arrows persist. Compositions below act right to left.

At the input triple with preimages \((\alpha_i,\beta_i,\gamma_i)\), the new triples are \((\alpha_i,\beta_i,E_{\rho i,c})\) and \((E_{\rho i,a},E_{\rho i,b},\gamma_i)\). This is a local noncrossing refinement. The target packet is consecutive. Thus **all \(m!\) permutations are admissible on the same two expanded partitions**. Each selected edge is subdivided, leaving its normalized surface unchanged. The target generator containing the predecessor of \(a_i\) in the new return identifies \(E_i\). The new omitted occurrences read \(\rho^{-1}\). A directed root and fixed cell roles recover the old slot names from their circular order. For a fixed marked seed this distinguishes the \(m!\) registrations. The transposition case and the exact endpoint count for one sequential family are given in the [paired-subdivision calculation](nonlocal-subdivision-pairs-in-the-partial-surface-test.md).

Let \(\omega\) be the first return of the old omitted permutation to the chosen \(c_i\)'s. Write \(A_i\) for the old word segment from \(c_i\) up to, and excluding, \(c_{\omega i}\). Change free basis to \(X_i=E_i x_i\), where \(x_i\) is the old generator. In the new basis the selected words are precisely the old words in \(X_i\). The altered omitted relations are cyclic products of \(E_i^{-1}A_i\) around \(\rho\omega\) and cyclic products of \(E_i\) around \(\rho^{-1}\). Old cycles avoiding all chosen corners remain. This calculation also works after killing the selected projective-plane groups, because each old edge maps to the corresponding subdivided path.

For each joint orbit \(O\) of \(\omega,\rho\), these relations attach an orientable surface along the old rims in place of their separate relator disks. To see it, take a polygon with sides \(E_i\) per \(\rho^{-1}\)-cycle, and a polygon with successive sides \(E_i^{-1},A_i\) per \(\rho\omega\)-cycle. Glue equally named \(E\)-sides with opposite boundary orientations. The remaining oriented boundary segments have successor \(\rho^{-1}(\rho\omega)=\omega\). Each polygon vertex is on a boundary rim and its link is an interval. There are \(|O|\) vertices, \(2|O|\) edges, and \(c_O(\rho)+c_O(\rho\omega)\) faces, where \(c_O\) counts cycles on \(O\). The number of rims and genus are
\[
 b_O=c_O(\omega),\qquad
 2g_O=2-b_O-c_O(\rho)-c_O(\rho\omega)+|O|.
\]
Choose arcs from one rim to the others and a handle basis. Relative to the unaffected connected presentation this introduces \(2g_O+b_O-1\) generators and one relation, the product of handle commutators and the \(b_O\) rim words conjugated back along the arcs. In abelianization the added generators occur with coefficient zero. They contribute a free rational summand even if there were dependencies among the old rim words. Thus a finite residual group requires \(b_O=1,g_O=0\) on every orbit. In that case each replacement is a disk and the old residual group is preserved. Equivalently \(\rho^{-1}\) is a noncrossing permutation on each individual \(\omega\)-cycle, in its induced order. For an old finite residual group the **exact successful fraction** for this move is
\[
                  \frac{\prod_{C\in{\rm cyc}(\omega)}
                          \operatorname{Cat}_{|C|}}{m!}.
\]
This is a count of distinct registered outputs. A large choice of packet order alone does not yield a growing logarithmic rate at linear cost.

## Several tests on the same generators

Fix permutations \(\omega_1,\ldots,\omega_k\) on \(m\) stations, and set \(\omega_0=1\). At target station \(i\) take an oriented block in the order \(a_i,b_i,c_{i,0},\ldots,c_{i,k}\). The seed permutation fixes \(a_i,b_i\) and sends \(c_{i,j}\) to \(c_{\omega_j i,j}\). Require a fixed rooted circle on which both the target blocks and their pullbacks are oriented noncrossing. The seed has a singleton for each generator. The dense chart is used only to specify the orders.

One way to verify the circle hypothesis is to use the bipartite graph of target and input stars. Give the two parts opposite rotations in the displayed slot order. In a connected component with \(r\) stations, let \(\omega_{k+1}=1\), and let \(|u|=r-c(u)\) denote transposition length on that component. Its rotation surface is a sphere precisely when
\[
                       \sum_{j=0}^k|\omega_j^{-1}\omega_{j+1}|=2(r-1).
\]
Indeed each face alternates consecutive slot types, and its first return is the corresponding relative permutation up to inversion or conjugation. Euler's formula gives the equality; the two extra identity slots add parallel edges and digons. On a planar component the [separating-circle construction](two-noncrossing-triple-partitions.md#recovering-all-previous-lower-bounds-in-this-ensemble) cuts each edge once. Disjoint component diagrams can be concatenated.

Given any moving permutation \(\lambda\), put \(\rho=\lambda^{-1}\). For each \(j\ge1\) let \(T_j\) be the union of the \(\lambda\)-cycles meeting \(\operatorname{supp}\omega_j\). **Delete the \(j\)-slots outside \(T_j\) before constructing any tetrahedra.** They were fixed in the seed permutation. Restriction preserves both noncrossing diagrams and the circular order of all \(a_i\). The set \(T_j\) is invariant under both \(\omega_j\) and \(\lambda\). Keep the baseline \(0\)-slot at every station. Write \(J_i\) for the increasing list consisting of 0 and the surviving tests at \(i\).

Subdivide both selected occurrences as in the triple move. At the first omitted preimage \(\gamma_{i,0}\) insert a consecutive target block \(E_{\rho i}\), listing its omitted slots in \(J_i\) order and then its two selected slots. Here \(\gamma_{i,j}=c_{\omega_j^{-1}i,j}\) and \(J_i=J_{\rho i}\). Send \(\gamma_{i,j}\) to \(c_{\rho i,j}\) and \(E_{\rho i,j}\) to \(E_{i,j}\) for all \(j\in J_i\). Each old input block splits locally into the two oriented noncrossing blocks
\[
 (a_i,b_i,(E_{\rho i,j})_{j\in J_i}),\qquad
 (E_{\rho i,a},E_{\rho i,b},(\gamma_{i,j})_{j\in J_i}).
\]
The exact total number of slots, including old and new blocks, is \(6m+2\sum_j|T_j|\).

The two former singleton relators now give \(E_i x_i=1\). The new baseline slots supply the positive cycle words of \(\lambda\) in the \(E_i\)'s. On the surviving old \(j\)-slots the return is \(\rho\omega_j\), with letters \(x_i=E_i^{-1}\). Inverting the *entire* cyclic word yields the positive cycle word of \(\omega_j^{-1}\lambda\) on the original station names. Outside \(T_j\) this desired permutation agrees with \(\lambda\), so the missing words were already imposed by the baseline. The other new packet words just repeat baseline relations. The full group is therefore
\[
 \left\langle E_1,\ldots,E_m\ \middle|\
     {\rm words}(\lambda),\
     {\rm words}(\omega_1^{-1}\lambda),\ldots,
     {\rm words}(\omega_k^{-1}\lambda)\right\rangle ,
 \qquad {\rm words}((i_1\cdots i_t))=E_{i_1}\cdots E_{i_t}
\]
with one word per cycle, including fixed points.

The registered orientable thickening and its decoder have size linear in the slot count with an absolute constant. In the [vertex-ball construction](projective-plane-cuts-for-registered-returns.md#installing-the-cuts-at-the-presentation-vertex), a tube with \(t\) strips uses a cross-sectional fan with \(O(t)\) triangles and product prisms, the registered end orders agreeing. Vertex-link corners and 2-handle bands have linear total length. Distinguish the two old pins, the baseline and packet roles by a fixed palette. The order of surviving old \(a_i\)'s on the rooted equator identifies stations using the fixed seed. Following the selected two-cycle from \(a_i\) identifies \(E_i\); the new baseline reads \(\lambda\). The individual test numbers need no marks for this inverse. If the group is trivial all boundary components are spheres, and capping gives \(S^3\). The [finite-order transfer](projective-plane-cuts-for-registered-returns.md#what-can-be-removed-and-recovered) also applies. In particular if \(\lambda\) is an involution then \(|T_j|\le2|\operatorname{supp}\omega_j|\). For \(H\) distinct successful involutions on this fixed chart and \(L=m+\sum_j|\operatorname{supp}\omega_j|\), this proves
\[
                         \sum_{n\le C L} S_n \ \ge\ H\exp(-O(L)).
\]

## Two tests that cancel linear free rank

Take \(m=4h+1\). Let \(I,J\) be disjoint ordered arms of \(2h\) stations and \(z\) their common pivot outside the arms. Use \(\omega_1=(z,I)\), \(\omega_2=(z,J)\), fixing all other stations. The two cycle lengths in transposition distance are \(2h\), and \(\omega_1^{-1}\omega_2\) is a full cycle. Hence the plane-chart equality holds. Let \(\lambda\) fix \(z\) and perfectly match all other stations.

For any involution, the baseline kills fixed generators and identifies each matched pair up to inversion. If one endpoint \(b=\lambda(a)\) lies outside \(\operatorname{supp}\omega_j\), then \((\omega_j^{-1}\lambda)(a)=b\); the consecutive letters cancel in that test. A pair not jointly covered by any support contributes an actual free cyclic factor. Here a cross-arm pair would have that property, so any finite-group solution pairs within each arm.

On one arm the corresponding test gives the standard chord-surface presentation. Place the matched slots on its directed circle, identify inversely labelled pairs as oriented edges, and take the orientable ribbon surface of the chords with all boundary components capped. Equivalently the positive test words are the face boundaries of the one-vertex orientable map with rotation the arm cycle and edge involution the matching, reading a letter and its inverse at paired darts. Deleting the fixed \(z\) from the return leaves these words up to orientation. This gives the closed surface group of the chord genus. It is trivial exactly for a noncrossing matching. The other test repeats the baseline on that arm.

Consequently the two tests together produce **exactly \(\operatorname{Cat}_h^2\)** successful perfect matchings with \(z\) fixed. For every one of them, either test by itself leaves the free group \(F_h\) on the opposite arm. The simultaneous test kills both groups. It thus overcomes the one-surface free-summand obstruction on a family of exponential size. The open lower-bound target in this construction is a family with \(\log H/L\) unbounded, where the overlapping tests still admit the prescribed planar seed and jointly kill the moving group.

## A factorial family with an exact sphere test

Fix any labelled tree \(T\) on the \(m\) stations. Take one test \(\omega_e=(u\,v)\) for each edge \(e=uv\), in any fixed order. The plane-chart equality holds. The first and last steps from and to the identity have length one, and the product of two distinct transpositions has length two. This gives total length \(2(m-1)\) for \(m\ge2\). The edge permutations act transitively because the tree is connected.

For a cycle \(C\) of the moving permutation \(\lambda\), let \(d_C\) be the number of connected components of the subgraph of \(T\) induced on its sites. Then the full group is free of rank
\[
                               \sum_{C\in{\rm cyc}(\lambda)} (d_C-1).
\]
Indeed the baseline words permit the free substitution \(E_i=Y_i^{-1}Y_{\lambda i}\), choosing one \(Y=1\) on each cycle. The partial products around each cycle recover every other \(Y\). A test with endpoints on different cycles joins those two cyclic words. Its new relation already follows from the two baseline words, based at the endpoints. A test with both endpoints on the same cycle cuts it into the two segments from \(u\) to \(v\) and from \(v\) to \(u\), each excluding its final site. Their products telescope to \(Y_u^{-1}Y_v\) and its inverse. These are all the relations, so each connected component in \(T[C]\) carries one independent potential, with the root component set to one.

Thus the certificate succeeds precisely when every cycle support is connected in \(T\). The total number of successful registrations on the fixed tree chart is
\[
           \sum_{D\subseteq E(T)}
              \prod_{B\in\pi_0(T-D)} (|B|-1)! .
\]
Every partition into connected pieces is recovered uniquely by cutting its crossing edges. Within a piece any cyclic order works. In particular **all \((m-1)!\) full cycles produce spheres**, and the fixed-role inverse recovers their cyclic orders. For these cycles each of the \(m-1\) tests retains all \(m\) stations, so the mesh recipe starts with exactly \(6m+2m(m-1)\) slots. The factorial numerator therefore gives no superexponential lower bound in tetrahedra with this mesh. For this full-cycle family a uniform marked construction with \(o(m\log m)\) tetrahedra and at most exponential marking loss would suffice.

## What batching the tree tests preserves

Partition the tree edges into \(p\) matchings \(M_j\) and use one row \(\omega_j=\prod_{e\in M_j}e\) per matching. This seed remains planar. For two successive matchings their union is a forest of alternating paths. On a path with \(s\) edges their product is one cycle on its \(s+1\) vertices. Hence transposition lengths add across each step and the total variation, with identity rows at both ends, is twice the tree's edge count.

Consider full cycles \(\lambda\). Put the chords of each \(M_j\) on the circle ordered by \(\lambda\), and let \(g_j\) be the genus after capping the resulting one-vertex orientable ribbon surface. The full group is the free product of the closed orientable surface groups of genera \(g_1,\ldots,g_p\).

To prove this, fix \(Y=1\) at the root station. Orient each tree edge \(uv\) and introduce \(Z_{uv}=Y_uY_v^{-1}\). These edge differences form a free basis because one can recover every vertex potential successively along the rooted tree. For a row \(\omega\) and a cycle of \(\theta=\omega^{-1}\lambda\), substitute \(E_i=Y_i^{-1}Y_{\lambda i}\). Move the first \(Y_i^{-1}\) to the end of the cyclic word. Its successive factors are now \(Y_{\omega v}Y_v^{-1}\), with \(v\) in \(\theta\)-order. A fixed site contributes the identity. Each matched pair contributes opposite letters at its two ends. Removing the fixed sites leaves exactly the face words of the chord diagram with inverse labels at paired darts. Different rows use disjoint subsets of the tree basis. This proves the free product formula and \(b_1=2\sum_jg_j\). In particular the group is trivial precisely when every chord matching is noncrossing.

For the path tree, its two alternating matchings thus give a linear-slot certificate with an exact test on cyclic orders. Its successful rooted cyclic orders grow at most exponentially. On an \(m\)-position circle, record the two noncrossing partial matchings. Each admits an encoding with three symbols per position (first endpoint, second endpoint, unused), using the directed root and nesting to reconstruct pairs. Their union is a path and has at most two identifications with the fixed labelled path. Thus the number of full cycles in this sector is at most \(2\cdot 9^m\). This explains exactly which factorial freedom disappears in passing from one row per edge to the two path rows. To retain a factorial numerator with fewer slots, a construction can exploit overlapping tests or share the long return arcs used by individual tests.

There is also a planar way to reuse an edge. Allow a sequence of matchings of the fixed tree in which each edge is active on a single nonempty interval of row indices. Between successive rows their Cayley distance is the size of their symmetric difference. Common transpositions cancel and the remaining edges form alternating paths. Summing differences, including the empty initial and final rows, gives exactly \(2(m-1)\). The same basis change now puts every row's surface relators on the **same** letters for its persistent edges. This identifies an explicit presentation for testing overlapping rows, where relations from different surfaces can kill each other's generators.

An alternative pays for zero test rows and realizes the missing topological operations by [cutting nested material spheres](nested-sphere-cuts-on-a-factorial-register.md). Every full cycle then yields an actual sphere at linear cost. The inverse must recover the pairing of the surgery caps.

The [standalone verifier](verify_sparse_return_packets.py) checks the literal packet arrows, cyclic words after the sign substitution, slot count and baseline inverse in 1,007 cases, including 478 for which it checks both noncrossing diagrams on the supplied circle. With the command below it also compares the rank formula for individual tree edges against rational elimination on the actual relators in all 15,405 labelled-tree/permutation pairs through five stations. The sphere certificates use the thickening and group proofs above.

    python3 -B worklogs/verify_sparse_return_packets.py --tree-max 5
