# Two moving root gates as an edge fold of a planar graph

The [four-star construction](independent-root-channels-and-a-nonorientable-surface-group.md) gives two independent noncrossing permutations \(p,b\) on a common cyclically ordered set of \(2m\) darts. They use separate star positions. Let \(\rho\) exchange the two darts of each matched pair. Give these two darts opposite readings \(x_i,x_i^{-1}\). For each cycle of \(\rho p\) and \(\rho b^{-1}\) the word is the product of its dart readings in cyclic order. Denote the resulting group by \(G\). Replacing \(b^{-1}\) by \(b\) gives the same normal relations. Indeed \(\rho b^{-1}=\rho(\rho b)^{-1}\rho\), and applying \(\rho\) inverts each letter.

## Planarity is necessary in both gates

For a gate \(a=p,b\) consider the oriented ribbon map with edge pairing \(\rho\) and vertex rotations \(a\). Let \(g_a\) be the sum of its component genera. Thus
\[
  2g_a=2o(a,\rho)-c(a)+m-c(\rho a).
\]
Then
\[
                             b_1(G)\ \geq\ g_p+g_b.                         \tag{1}
\]
In particular a sphere requires both ribbon maps to be planar.

Let \(\gamma\) be the full physical cyclic order, and form the closed oriented genus-\(g\) surface \(S\) of the chord map \((\gamma,\rho)\). The free edge generators of the one-vertex map surject onto \(\pi_1(S)\). Inside its vertex disk split the incident band ends into the cycles of \(a\). Since \(a\) is noncrossing in the forward angular order, use a little disk around each polygon or connecting tree of its block, with the ends in their prescribed cyclic order. Keeping all the edge bands gives an embedded oriented subsurface \(S_a\) with component genera summing to \(g_a\). Its boundary curves read the cycles of \(\rho a\) up to direction and cyclic shift. Their homology classes in \(S\) span an isotropic subspace. Also they are orthogonal to \(2g_a\) handle classes supported in the interior of \(S_a\). These handle classes span a nondegenerate symplectic subspace, since their standard intersection matrices in the components persist in \(S\). Consequently the boundary classes span at most \(g-g_a\) dimensions over the rationals. In \(H_1(S)\), the relators of the two gates together span at most \(2g-g_p-g_b\) dimensions. The resulting quotient is a quotient of \(H_1(G)\), proving (1). The same argument works over any field.

For the sparse order-three transport and first angular gate \(p=s_L\oplus s_R^{-1}\), the first ribbon map is connected, \(c(p)=2\) and \(c(\rho p)=m-4r\). Thus \(g_p=2r\). Any noncrossing second gate on the independent fixed star retains first Betti number at least \(2r\). The explicit mirror gate attains equality and leaves one additional element of order two in the abelianization. A moving-gate search can check both genus formulas before computing the group.

## An exact graph criterion after the planar tests

Construct a planar bipartite graph \(D\) with black vertices the \(p\)-cycles, white vertices the \(b\)-cycles and one edge per dart \(d\) between its black and white vertices. To see planarity, draw the \(p\)-blocks and their spokes in one hemisphere and the \(b\)-blocks in the other, meeting at the darts on the equator. Identify each pair of edges \(d,\rho d\) respecting the colours, also identifying the corresponding endpoints. Write \(H\) for the quotient graph and \(f:D\to H\) for the quotient map. Each edge of \(H\) has exactly two edge preimages.

**If both ribbon maps are planar, then \(G=\pi_1(\operatorname{Cone}(f))\)**, where the mapping cone attaches the base of a single cone on \(D\) to \(H\) by \(f\). In particular when \(D\) is connected the sphere criterion is
\[
          \langle\!\langle f_*\pi_1(D)\rangle\!\rangle_{\pi_1(H)}
                                  =\pi_1(H).
\]
A sufficient condition is that \(f_*\) be surjective.

To prove the formula, orient the edge read by dart \(d\) in the first ribbon map from \(P(\rho d)\) to \(P(d)\), where \(P(d)\) denotes its \(p\)-cycle. This orientation makes the word around each \(\rho p\)-cycle a closed face walk. Since each component is planar, imposing all its face words expresses every dart value in the form \(u_{P(\rho d)}^{-1}u_{P(d)}\), with the vertex potentials free and one fixed to the identity per component. This follows by integrating along a spanning tree and contracting the tree in the capped sphere. In the second map the value is likewise \(v_{B(\rho d)}^{-1}v_{B(d)}\). Equating the two expressions gives precisely
\[
              u_{P(d)}v_{B(d)}^{-1} =
              u_{P(\rho d)}v_{B(\rho d)}^{-1}.                          \tag{2}
\]
The black, respectively white, vertices of \(H\) correspond to the components used to gauge these potentials. In the mapping cone take one radial edge per \(H\)-vertex into a spanning tree, leaving the potentials on the other radial edges. The two triangles for an \(H\)-edge express its label using either preimage. Eliminating that label gives (2), proving the identification. If \(D\) has several components, the group is the free product of the normally quotiented \(H\)-component groups and a free group of rank \(c_0(D)-c_0(H)\). This follows by joining the component apices of the cones at their common apex.

A simple certificate uses ordinary graph folds. Whenever two paired edges have a common black end in the current graph, identify these edges and their white ends. Use the reverse-colour rule as well. Each such fold is surjective on fundamental groups: any path through a newly identified vertex lifts after inserting the path between its preimages along the two folded edges, whose image backtracks. If \(D\) is connected and the folds reach \(H\), they prove spherehood. Normal generation in the displayed criterion allows other certificates.

The [mod-two verifier](verify_planar_edge_fold_gate_criterion.py) checks every bipartite pairing and every unordered pair of noncrossing gates up to three block pairs. At size three it checks (1) on 52,668 combinations. For all 46,180 combinations with both ribbon maps planar it separately computes the graph mapping-cone homology by mapping the fundamental cycles of a spanning forest of \(D\) into \(H\). This agrees with the rank from the original orbit words in every case.
