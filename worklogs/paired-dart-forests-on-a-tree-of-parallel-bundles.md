# The exact group and the remaining planar count on a tree of parallel bundles

Use the [perfect arc matching](perfect-arc-matchings-on-one-plane-map-for-the-sphere-count.md) on a fixed red plane map with \(s=2m\) named directed arcs. Arc \(i:[P^{-1}i]\to[i]\) belongs to the facial cycles of \(P\) and \(\rho=P\sigma\) containing \(i\). Its dual joins these two cycle vertices. Call the pair of these vertices its type, separating the two vertex shores even when the subsets of darts coincide. Merge parallel dual edges. Suppose the resulting bipartite graph \(H\) is a tree. Write \(u=|E(H)|\) and let \(k_a\) be the number of darts of type \(a\in E(H)\).

Every perfect matching \(J\) gives an undirected multigraph \(T\) on the \(u\) types, one edge between the types of each paired pair of darts. Its degrees, counting loops twice, are the \(k_a\). Then the exact signed group is trivial **if and only if \(T\) is a forest**, before testing the blue Euler condition.

Indeed each parallel bundle is a minimal nonempty cut in the full dual: it separates the two components of \(H-a\), and retaining even one of its edges joins them. Its red primal arcs therefore form a simple cycle, including a loop for a singleton bundle. All the arcs travel in the same cyclic direction: the directed facial walks of one family agree with the arc orientations and those of the other family reverse for the coherent surface orientation. Thus all dual edges of this cut point from the same side to the other. Equivalently follow the boundary separating the two components of the dual. It traverses exactly the arcs of the cut.

These \(u\) cycles partition the red arcs. The number of independent loops of the red graph is \(c(P)+c(\rho)-1=u\), by planarity and the tree hypothesis. Removing one arc from each of the edge-disjoint cycles preserves connectivity and leaves a spanning tree. Consequently the cycle words of the bundles impose exactly the integration of the dart differences to vertex potentials: fundamental loops based using that spanning tree run around the respective cycles up to conjugation. Use one free generator for each \(J\)-pair, with inverse signs on its two darts. The full group now has generators the edges of \(T\) and one word at each vertex of \(T\), containing each incidence once, with opposite signs at the two ends of an edge. A leaf gives a unit equation on the incident generator. Peeling the leaves kills every generator of a forest. Conversely the exponent matrix is the oriented vertex-edge incidence of \(T\), up to row orientation, so its cokernel on edge generators has free rank \(m-u+c(T)\). Any cycle, including a loop or a parallel pair, prevents triviality.

## Exact count before the second Euler test

Let \(\mathcal P\) range over unordered set partitions of the **named** type set such that each part \(C\) has at least two types and satisfies
\[
              \sum_{a\in C} k_a=2(|C|-1).
\]
The number of perfect matchings killing the actual group is precisely
\[
              \left(\prod_a k_a\right)
                    \sum_{\mathcal P}\prod_{C\in\mathcal P}(|C|-2)! .
\]
In fact a tree on \(C\) with these degrees has a Prüfer word with \(k_a-1\) copies of each type \(a\), hence \((|C|-2)!/\prod_{a\in C}(k_a-1)!\) possibilities. This includes a single edge. Given the forests, distribute the named darts at each type onto its incident edges in \(k_a!\) ways. These assignments recover exactly the matching. In particular, when \(u=m+1\), the pool requiring one tree has exactly \((u-2)!\prod_a k_a\) members. The next planar check still depends on the assignments.

## Which forest matchings give spheres?

Project the edges of \(T\) onto each shore of \(H\). On the first shore the endpoints of a pair are the \(P\)-cycles of its darts, with rotation \(P\). On the other shore use the \(\rho\)-cycles and rotation \(\rho\). Reversing *all* rotations on a shore gives the same component genera. Write \(k_P,k_\rho\) for the component counts of these two rotation systems, and \(g_P,g_\rho\) for their total genera. Build a bipartite multigraph \(Q\) with the projected components as its vertices and one edge for each component of \(T\). This is well-defined, as the edge types in a \(T\)-component all project into a single component on each shore. The projection from the connected tree \(H\) onto \(Q\) shows that \(Q\) is connected.

For a forest matching the sphere condition is exactly
\[
                    Q\text{ is a tree and }g_P=g_\rho=0 .
\]
To verify it, the group criterion forces blue connectivity: the mixed words are sums of blue arc differences after abelianizing; assigning a different site constant on a disconnected blue component would give a nonzero character. The remaining blue equation is \(c(P^{-1}J)+c(\rho^{-1}J)=c(P)+c(\rho)=u+1\). Because \(J=J^{-1}\), these cycle counts equal \(c(PJ),c(\rho J)\) respectively. Euler on the two projected maps gives
\[
      c(PJ)+c(\rho J)=2m-(u+1)+2(k_P+k_\rho-g_P-g_\rho).
\]
A forest on \(u\) types with \(m\) edges has \(h=u-m\) components. Hence the blue equation requires \(k_P+k_\rho-g_P-g_\rho=h+1\). The connected graph \(Q\) has \(h\) edges, so \(k_P+k_\rho\le h+1\), with equality precisely for a tree. This proves the criterion and keeps the two planarity costs separate from the raw factorial count.

The [verifier](verify_tree_of_parallel_bundles.py) exhausts the 105 matchings on each of five eight-dart templates. It checks the free abelian rank against the original signed presentation, simplifies every predicted trivial group to zero generators, compares the forest inventory to the Prüfer sum, and compares the projected tree and genus criterion to the literal blue connected Euler test. On a path, a star and a fork with the same multiplicities \((1,2,2,2,1)\), the raw count is 48 in each case; respectively 22, one and 14 matchings also pass the blue check.

## Encoding the passing forest matchings, including a cyclic dual core

For an arbitrary fixed red template write \(H\) for its simple bipartite dual and \(\ell=|E(H)|-|V(H)|+1\) for its cycle rank. Among the templates of size \(s\) with \(\ell\le L\), all actual sphere inputs together, up to simultaneous dart relabelling, have inventory at most
\[
                             \exp(O(s))\,L!.
\]
The same estimate holds for named matchings on one fixed rooted red substrate. In particular the tree-of-bundles family has only exponentially many passing matchings, including when its raw Prüfer pool is factorial.

First, \(T\) must be a forest on actual successes even for general \(H\). If it contains a cycle of \(k\) matching pairs, their \(2k\) arcs have dual graphic rank at most \(k\), since they use at most \(k\) parallel classes. Delete these arcs from the primal. Planar graphic duality gives \(1+2k-r\) remaining components for dual rank \(r\): a primal spanning forest of the deletion extends to a spanning tree, and its complementary dual tree restricts to a maximum forest on the deleted edges. Give the sites arbitrary rational potentials constant on each remaining component, modulo constants on the full graph. The only possibly nonzero paired row sums on this space come from the \(k\) selected pairs. Their sum vanishes since the arc set is balanced at every site. Thus they cannot kill the \(2k-r\ge k\) dimensional potential space. This also rules out a loop or two parallel edges in \(T\).

Next the two projected rotation systems must have total genera zero. The abelian presentation on the \(m\) edge generators using only the \(K\)-cycle words has rank \(m-c(K)+k_K\): the exponent matrix is the oriented incidence of the graph of \(K\)-cycles and paired sides, with \(k_K\) components. Joining the two abelian presentations identifies their edge generators with \(m\) equations. The blue Euler equality and the two projected Euler formulas give
\[
 (m-c(P)+k_P)+(m-c(\rho)+k_\rho)-m=g_P+g_\rho.
\]
This lower bounds the joint first Betti number. On success, both projected maps are planar and \(k_P+k_\rho=c(P)+c(\rho)-m\). There are \(h=|E(H)|-m\) components of the forest \(T\). Consequently the connected projection graph \(Q\) above has cycle rank
\[
                    h-(k_P+k_\rho)+1=\ell .
\]

Root each projected planar map and record its dart pairing and rotation system. These data cost \(O(s)\) bits altogether: for a connected plane map one can store a rooted plane spanning tree, the additional half-edge slots on its contour and a noncrossing matching of those slots. At a projected map vertex record the partition of its incident darts by dual type. This is noncrossing in its rotation, because two parallel edges from this vertex to a neighbour enclose a Jordan curve; incidences to a different neighbour cannot occur on both sides. Thus all local partitions also cost \(O(s)\) bits. Split each map vertex according to this partition, preserving the restricted cyclic orders. The map splits exactly into plane trees indexed by the \(T\)-components. The two projected copies of a type have the same restricted cyclic order in the \(P,\rho\) convention: delete other edges from the red dual to leave a single dipole. The two endpoint rotations of parallel edges in a plane dipole are opposite in coherent surface orientation, while in the directed polygon convention one of the shore rotations is reversed. An optional overall orientation choice per chart would have only exponential cost.

Choose a rooted spanning tree of \(Q\). Mark each projected component's ports (its split trees) belonging to tree edges, and its incoming port when nonroot. Traverse in the ordering of the outgoing ports given by first dart in a rooted traversal of that component map. Store the projected component records in this order. Their incidence along spanning-tree edges is recovered: each child record belongs to the next open child slot and specifies its incoming port. The \(\ell\) left surplus ports and \(\ell\) right surplus ports remain; their bijection costs at most \(\ell!\). On every tree or surplus edge of \(Q\), specify the image of one flag of its common split tree. Since the tree is connected with fixed rotations and edge involution, this propagates to the entire dart identification. The product of these choices costs \(\exp(O(s))\), because the split trees on each shore partition the darts. The two reconstructed shore rotations and the common edge involution recover \(P,\rho,J\). Choosing a labelling against one fixed red template costs at most \(s\) isomorphisms by red transitivity.

Therefore, to get an unbounded logarithmic count per dart, the cyclic rank of the *simple* dual must satisfy an unbounded \(\ell\log(2+\ell)/s\) along the proposed sequence. The same necessary condition holds with the colours exchanged. The tree decoder bounds successes in the batch; it does not price how many of the surplus bijections in a cyclic dual yield spheres.

For all 61 passing matchings in the five templates above, the checker also encodes the separate rooted projected maps and their local split rotations, discards the original dart identification, and reconstructs the full rooted triple \((P,\rho,J)\) by traversing \(Q\). For each tree edge the child root uses the dart corresponding to the parent's first dart at that slot, so no extra flag field is needed in this implementation.
