# Replicating the minimum corner-graph genus on sphere triangulations

For a closed connected orientable tetrahedron table \(X\), let \(p(X)\) be the minimum orientable genus in the [all-marked corner-graph count](intersection-rank-in-marked-corner-pairings.md#marking-every-primal-edge). Choose a spanning tree \(T\) of the tetrahedral dual. On the \(4N\) individual tetrahedron corners let \(I_T\) consist of the six tetrahedral rungs in each tetrahedron and the three links across each face pair of \(T\). Let \(D_T\) contain the three links across each remaining face pair. Minimize the genus of \(H=S\cup D_T\) over all \(T\) and all spanning trees \(S\) of \(I_T\).

The following statements are equivalent, on all generalized sphere triangulations:

1. \(p(X)\log(p(X)+1)=O(N)\) uniformly.
2. \(p(X)=o(N)\) uniformly.
3. Every sphere triangulation satisfies \(p(X)≤3\).

In particular a single finite sphere with \(p(X)>3\) would force linear genus in every opening and every physical tree of infinitely many spheres. The existence of such a seed has not been established. In that branch the sphere-counting problem persists even after restricting to tables with \(p(X)≥\delta N\) for some fixed \(\delta>0\). This last conclusion follows by adjoining an arbitrary sphere input to the repeated copies with a controlled inverse. It makes no assumption on the actual rate of sphere growth.

## Inserting a triangular pillow

Cone a two-triangle sphere to a vertex \(o\), writing \(a,b,c\) for the boundary vertices. Keep the common side \(oab\) of the two cone tetrahedra and detach the other two shared side faces. The parameter bipyramid has tips \(c_0,c_1\). Make the relative \(2\to3\) replacement along \(oab\), inserting \(c_0c_1\), then restore the other two side-face pairings on its unchanged boundary. The result is still a three-ball. Its two outer faces \(abc_0,abc_1\) now belong to the same tetrahedron \(abc_0c_1\). They share two physical sites \(a,b\); the two \(c\)-sites are distinct in that tetrahedron.

Insert this pillow between the sides of any face pair of \(X\), respecting their original corner correspondence. First join the pillow along one triangle to one parameter tetrahedron. This gives a ball with the same four marked triangular boundary faces as before, so the subsequent original boundary identifications preserve the topology even if the chosen faces belong to the same tetrahedron. In one of the other two new tetrahedra perform four successive \(1\to4\) moves, keeping a child omitting one more original vertex each time. The final tetrahedron has four fresh interior vertices. Remove its open interior to give a punctured copy of \(X\) with an embedded tetrahedral boundary. All original tetrahedra survive.

## Recovering the old corner graph

Glue the punctured copy into a connected closed triangulation \(Y\). For arbitrary global trees \(T,S\), retain from the global graph \(S\cup D\) its edges on the old sites and its interface links to \(abc_0c_1\), together with their incident sites there. Call this subgraph \(J\). Omit all rungs and other links in that pillow tetrahedron; unselected links of a tree face are not edges of \(J\). We prove

    p(X) ≤ γ(J) + 3,                                                (1)

where \(\gamma\) sums the minimum orientable genera of graph components. Each added edge costs at most one genus. Disjoint subgraphs of an embedded graph have total \(\gamma\) at most the ambient genus, by using disjoint regular neighbourhoods and their symplectic bases.

The global opening restricts to \(c=1\) or \(2\) dual-tree components among the old tetrahedra. Each component has an interface in the global tree. Both interfaces lead to the same outside tetrahedron, so two from the same component would form a cycle. Exactly \(c\) interfaces were in the tree. Restore the old face as a cotree face when \(c=1\) and as a tree edge joining the two components when \(c=2\). All other old faces retain their status. Write \(j\) for the number of physical-tree links across these interfaces. Each of the \(t\) restricted physical-forest components is incident with one of them, so \(t≤j\).

If \(c=1\), one interface has all three residual links. At the other, at least \(j-1\) of the selected physical links meet the two shared sites \(a,b\). Following each such link and then the corresponding residual link realizes the old residual edge as a two-edge path. Keep these internally disjoint paths along with the edges on the old sites and suppress the degree-two middle vertices. This yields a minor of \(J\), including in case of coincident old endpoints. Add \(t-1\) edges to extend the restricted physical forest to a spanning tree of the restored connected permitted graph. Supply any remaining residual links across the old face. At most \((t-1)+3-(j-1)≤3\) new edges are needed.

If \(c=2\), both interfaces are tree faces. Let \(h\) count the shared sites used on both sides by \(S\). There are at most four crosslinks without any double use, so \(h≥j-4\). The paths through these \(h\) sites belong to the physical tree and have distinct internal vertices. Their suppression gives eligible old tree-face links extending the restricted forest without a cycle. All old residual links already occur. At most \(t-h-1≤3\) new tree edges complete the restoration. This proves (1).

## Repetition and the count inverse

There are simplicial three-spheres of \(O(k)\) tetrahedra with \(k\) disjoint closed tetrahedra for holes. For example fix a simplicial sphere with three closed tetrahedra in disjoint regions, available by fixed subdivisions of the boundary of a four-simplex. Take \(k\) copies in a connected-sum chain using two of those tetrahedra for the internal chain interfaces and reserve the third tetrahedron in each copy as a hole. Glue one punctured copy of \(X\) into each hole by a simplicial identification with the boundary of its interior tetrahedron. All interfaces are spheres. When \(X\) is a sphere the resulting \(Y_k\) is a sphere with \(kN+O(k)\) tetrahedra, with an absolute implied constant.

Take any opening and physical tree of \(Y_k\), and a minimum-genus drawing for those choices. The \(k\) retained subgraphs \(J_i\) in (1) have disjoint vertex sets: sites are tetrahedron corners even when true manifold vertices agree. Applying (1) in the separate regions gives

    p(Y_k) ≥ k max(0,p(X)−3).

This holds after minimization over both trees. If one finite sphere has \(p(X)>3\), the right side is linear in \(|Y_k|\), with a constant depending only on the seed. This proves \(2\Rightarrow3\). Bounded genus gives statement 1, and \(p\log(p+1)=O(N)\) implies \(p=o(N)\).

For the counting assertion fix such a seed, and for an arbitrary \(n\)-tetrahedron sphere \(Z\) use \(k=n\) seed copies and one additional hole for a punctured copy of \(Z\), prepared by the same relative replacement. The output has at most \(an\) tetrahedra for a fixed \(a\), and its \(p\) is at least \(n(p(X)-3)\). To recover \(Z\), mark its old tetrahedra and specify the affine identification of their two exposed faces. The subset mask costs \(O(n)\) bits and the final choice costs a constant. All other face pairs remain in the old table, including self-pairings. Thus, writing \(S_m^{\ge\delta}\) for the number of unlabelled \(m\)-tetrahedron spheres with \(p≥\delta m\), some constants \(a,C,\delta>0\) depending only on the seed give

    S_n ≤ C^n ∑_{m≤an} S_m^{≥δ}.

The converse inclusion is immediate. The distinction between a uniform exponential count and unbounded exponential rate therefore survives this restriction.

## Changing the trees on a fixed table

At a fixed opening, a single graphic basis exchange on \(S\) changes the minimum orientable genus of \(S\cup D_T\) by at most one. Both graphs arise by adding one edge to their common subgraph. Full physical trees are connected by such exchanges. Even the edits can be confined to one tetrahedron or two adjacent tetrahedra. Root the opening tree and process leaves upwards. In a current leaf tetrahedron, merge two internal physical-tree components by adding a tetrahedral rung between them. The resulting unique cycle traverses an interface link to the parent, one of which can be removed. Already processed descendant subtrees attach by only one link and cannot be used by that cycle. Repeat until the four corners are connected internally. If several links to the parent remain, keep one and, for each other, add the rung in the parent joining their two parent endpoints and remove that other link. The child tree gives the unique former path between those endpoints, so the replacement is valid. This leaves a local tree inside each tetrahedron and one link per opening face after \(O(N)\) operations. The local trees and single links can then be changed to any prescribed choices within this form, by exchanges in the same one or two tetrahedra. Reversing the process reaches any second physical tree. An edit here specifies which two edges to change; the spanning-tree test need not examine only those two tetrahedra.

For a dual-tree exchange, let a face leave \(T\) and another enter it. The departing face carries \(j\) links of \(S\), where \(1≤j≤3\), since it crosses a cut of the dual tree. Remove these \(j\) links and extend the physical forest to a tree of the new permitted graph with \(j\) repair edges. At least one repair edge crosses the old dual-tree cut, necessarily on the incoming face. That edge already belonged to \(D_T\). All \(j\) removed physical links remain available in the new residual graph. The number of edges newly added to \(S\cup D_T\) is therefore at most \((3-j)+(j-1)=2\). In both directions the optimized genus at a specified opening changes by at most two.

Finally, let \(b\) count the physical interface links of \(S\) in excess of one per opening face. It also equals the sum, over tetrahedra, of the number of internal physical-tree components minus one. Retain one existing link per opening face and complete each local forest internally, using exactly \(b\) added rungs. The resulting corner graph contains the tetrahedron dual as a minor. Thus every choice satisfies

    genus(tetrahedron dual) ≤ genus(S ∪ D_T) + b.

The same repair gives \(\operatorname{tw}(\text{tetrahedron dual})\le\operatorname{tw}(S\cup D_T)+b\). Adding one edge raises treewidth by at most one, since adding one endpoint to every bag of a tree decomposition accommodates that edge. Also, \(b\) is the minimum number of graphic basis exchanges to a tree with connected local tetrahedral trees: each exchange can add at most one missing local rung, and the repaired tree differs in precisely \(b\) edges. In particular, on sphere duals of linear treewidth, any witness excluding a fixed clique needs \(b=\Omega(N)\) at every opening, since the fixed-minor separator bound gives its treewidth \(O(\sqrt N)\). [Excluded-minor treewidth bound](residual-minor-count.md#uniform-bound-for-variable-excluded-cliques)

The [disk open-book spheres](disk-open-books-with-planar-corner-trees.md) have planar choices despite linear genus of their tetrahedron duals, so splitting many local tetrahedral trees is sometimes necessary. These exchange bounds apply to any orientable manifold table. They supply no monotone sequence of improving exchanges from sphere normal generation.
