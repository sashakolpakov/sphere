# Sphere transports that preserve the incidences of a bipartite tree

Fix a bipartite tree with \(p\) edges and a cyclic order at every vertex. Label its edges, write \(R\) for the red rotation and \(V^{-1}\) for the blue rotation, and compose permutations from right to left. On the black and white shores of a four-coloured tetrahedral table use the normalized matchings
\[
                        (R,TV,1,T).
\]
For each \(T\) the black shore has the prescribed map. The white shore has rotations \(R,TV^{-1}T^{-1}\). Match each red star to itself and each blue star to its image by \(T\). An incidence is a red and a blue star that meet in an edge.

**Theorem.** Among the registrations in which these star correspondences preserve all incidences of the tree, the sphere test has exactly
\[
                       \prod_{v}\operatorname{Cat}_{\deg v}
\]
solutions \(T\), out of \(\prod_v (\deg v)!\) candidates. Counts here fix the labelled black pair. If its centralizer is trivial, all are distinct named, shore-designated covers. The white rotations can vary in this theorem. For a double star, both unlabelled maps can be prescribed in advance and the same exact count holds over **all** their transports.

## Factorization and the two vertex links

Let \(P\) preserve each red star as a set and \(Q\) each blue star as a set. All incidence-preserving registrations are precisely \(T=PQ\), and the factorization is unique. For a given \(T\), the white edge \(Te\) joins the red star of \(Te\) to the registered blue star of \(e\). If the registered incidences agree, there is a unique old edge \(Qe\) between those two old stars. This defines a bijection, since each incidence occurs exactly once in the tree and once on the registered side. Now \(P(Qe)=Te\) defines the required red-star permutation. Conversely a factorization gives that incidence correspondence. This proves the factorial candidate count.

Write \(c(U)\) for the cycle count of a permutation. The following identity applies to **arbitrary** permutations \(A,B\) preserving individual red and blue stars respectively:
\[
 c(AB)=o(A,B)=c(A)+c(B)-p ,
\]
where \(o\) counts joint orbits. To see this, split each vertex of the original tree into one vertex per cycle of the corresponding permutation while keeping its incident edges. Splitting vertices of a tree gives a forest. Each component has one face in the ribbon structure read from \(A,B\), so the cycles of \(AB\) are precisely its components. Counting vertices minus edges gives the formula.

The colours \(0,2,3\) give closed orientable vertex-link surfaces from the three matchings \(R,1,T\). Their components correspond to \(\langle R,T\rangle\)-orbits. These coincide with the \(\langle R,Q\rangle\)-orbits, since \(PQ(e)\) and \(Q(e)\) are in the same \(R\)-star and \(R\) is transitive within each such star. Thus the number of components is \(c(R)+c(Q)-p\). The sum of their Euler characteristics is \(c(R)+c(T)+c(R^{-1}T)-p\), by the three bicoloured cycle counts. Apply the forest identity to \(PQ\) and \((R^{-1}P)Q\). The sum \(g_R\) of the genera satisfies
\[
  2g_R=c(R)+p-c(P)-c(R^{-1}P)
       =\sum_{v\ {\rm red}}\bigl(\deg v+1-c(P_v)-c(R_v^{-1}P_v)\bigr).
\]
Here the subscript denotes restriction to the incident edges. Each summand is nonnegative. For a cyclic order \(D\) on \(d\) letters, the permutations \(L\) with \(c(L)+c(D^{-1}L)=d+1\) are exactly the noncrossing partitions read in the order \(D\), of which there are \(\operatorname{Cat}_d\). [Biane's geodesic characterization](https://doi.org/10.1016/S0012-365X(96)00139-2)

Use colour 3 as identity on the \(1,2,3\) link family. Its permutations are \(V,T^{-1},1\), with \(T^{-1}=Q^{-1}P^{-1}\). The same argument with the two colour classes interchanged gives
\[
  2g_V=\sum_{w\ {\rm blue}}
       \bigl(\deg w+1-c(Q_w^{-1})-c(V_w^{-1}Q_w^{-1})\bigr).
\]
Thus these two link families are spherical precisely when every \(P_v\) is noncrossing for \(R_v\) and every \(Q_w^{-1}\) is noncrossing for \(V_w\).

## Why the local condition gives the three-sphere

In the dual spine the two link families intersect in disjoint disks. There is one disk for each alternating \(2,3\) circuit, including its cap. The incidence graph of the union has \(c(T)=c(P)+c(Q)-p\) edges. The two sides have \(c(R)+c(Q)-p\) and \(c(V)+c(P)-p\) vertices respectively. It is connected because the union contains the full dual graph and \(\langle R,V\rangle\) acts transitively. Since \(c(R)+c(V)=p+1\) for the original tree, this graph has one fewer edge than vertices and hence is a tree.

If all the local tests pass, we can glue these simply connected surfaces along their disks in tree order. Their union is simply connected by van Kampen. Attaching the remaining \(0,1\) disks gives the full dual spine and preserves triviality of its fundamental group. The truncated-manifold sphere criterion now gives \(S^3\). Conversely, if any local test fails, one of the actual vertex links has positive genus. This proves necessity and sufficiency and gives the stated product by independence of the factors. [Dual-spine criterion](mother-group-permutation-coordinates.md#the-exact-sphere-subset) · [Two link families and their common disks](two-planar-permutation-maps-and-the-remaining-sphere-relators.md)

## Two fixed rigid maps with many actual vertex bijections

Take \(p=r+s+1\), \(r,s\ge1\), sites \(\{0\}\sqcup X\sqcup Y\) with \(|X|=r,|Y|=s\). Take \(R\) to be one cycle on \(\{0\}\cup X\) and \(V\) one cycle on \(\{0\}\cup Y\), each fixing the other letters. The plane tree has a red hub and a blue hub with one edge between them and all other vertices are leaves. Prescribe this very same plane map on **both** shores. Each shore is rigid. Indeed a colour-preserving map automorphism fixes both hubs and their shared edge, and preservation of cyclic orders then fixes all edges. Moreover \(\langle R,V\rangle\) contains \(A_p\): the commutator is a 3-cycle on \(0,R(0),V(0)\). Conjugating by powers of \(R\) and \(V\) supplies a connected collection of triples, whose 3-cycles generate \(A_p\). In particular the group is \(S_p\) if either \(r\) or \(s\) is odd. Balanced odd \(r,s\) can be used along all sufficiently large odd primes. [Connected-triples argument](prime-block-symmetric-monodromy-for-all-spheres.md)

In the two-map coordinates the transports are \(a=R^u\alpha\) and \(b=V^v\beta\), where \(\alpha\) permutes \(Y\) and \(\beta\) permutes \(X\). Normalizing \(f_2=a\) gives \(T=a^{-1}b=PQ\), with
\[
           P=R^{-u}\beta,\qquad Q=\alpha^{-1}V^v.
\]
The transport parameters range bijectively over all \(P\) on \(\{0\}\cup X\) and all \(Q\) on \(\{0\}\cup Y\). Indeed \(P(0)\) determines \(u\) and \(Q^{-1}(0)\) determines \(v\). Consequently the exact sphere count on these two **fixed** maps, with all phases allowed, is
\[
 \boxed{\operatorname{Cat}_{r+1}\operatorname{Cat}_{s+1}
          \quad\text{out of}\quad (r+1)!(s+1)! \text{ transports}.}
\]

The completed counts also measure how many different *vertex bijections* work. At zero hub rotations the two factors fix 0. Removing that singleton from either noncrossing partition leaves precisely an arbitrary noncrossing permutation on the remaining \(r\) or \(s\) letters. These choices give \(\operatorname{Cat}_r\operatorname{Cat}_s\) different pairs of leaf bijections. With any hub phases allowed the number of viable vertex bijections is between this and \(\operatorname{Cat}_{r+1}\operatorname{Cat}_{s+1}<16\operatorname{Cat}_r\operatorname{Cat}_s\). At balanced \(r,s\), the logarithm of the actual sphere count is \(p\log 4-3\log p+O(1)\), and forgetting the colours and shore costs at most 48. The candidate count in the same case has logarithm \(p\log p-O(p)\).

Over all \(p\)-edge trees the sharp maximum in the labelled incidence-preserving sector is \(\operatorname{Cat}_p\), attained by a star. Indeed the Catalan ratios \(\operatorname{Cat}_{k+1}/\operatorname{Cat}_k=(4k+2)/(k+2)\) increase, so \(\operatorname{Cat}_a\operatorname{Cat}_b\le\operatorname{Cat}_{a+b-1}\) for \(a,b\ge1\). Apply this repeatedly using \(\sum_v(\deg v-1)=p-1\). In the unrestricted [two-map lower-bound problem](two-planar-shore-maps-for-the-sphere-count.md), transports may change which pairs of vertices meet, and the maps may have cycles. The count proved here is exponential and leaves these further sources of entropy unresolved.

The [Regina check](verify_tree_incidence_transports.py) tests the predicted verdict for every incidence-preserving registration on all 64 rooted plane trees of one through five edges. All 1,665 verdicts agree, with 1,136 sphere-producing registrations counted across these rooted trees.
