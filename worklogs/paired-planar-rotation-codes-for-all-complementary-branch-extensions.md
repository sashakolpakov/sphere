# Counting all complementary-tree branch extensions from one coset table

Fix an initial complementary chart \(P_0,S_0,R_0\) on \(h\) named sites. At any step choose an arbitrary permitted corner, a site in its same return orbit, and either diagonal of the [two-edge branch extension](a-two-edge-tree-extension-preserving-all-four-positive-returns.md). The following bound includes all choices of past and present corners, and both directions of the chart involution.

**Theorem.** Up to renaming the new sites, the number of resulting tables from \(m\) extensions is at most \(C^{h+m}\) for an absolute constant \(C\), uniformly in the initial table. The bound holds even when both opposite defects of the initial table grow linearly in \(h\).

Write \(F=SP\). For the two permutations \(Q=P,F\) separately, start with \(H_Q=Q_0\) and \(\rho_Q=1\), and maintain \(Q=H_Q\rho_Q\), with the rightmost permutation acting first. Each extension adds fresh \(e,f\), and extends each \(H_Q\) by \((e\,f)\). In both \(\rho_Q\) insert \(e\) immediately after the chosen \(t\). In the split layer additionally insert \(f\) after \(u\); in the other layer make \(f\) a new singleton.

Indeed, in the split layer this replaces \(t\mapsto Qt,\ u\mapsto Qu\) by \(t\mapsto f\mapsto Qu,\ u\mapsto e\mapsto Qt\). In the other layer it replaces \(t\mapsto Qt\) by \(t\mapsto f\mapsto e\mapsto Qt\). The chart involution interchanges \(P,F\), so these are the update formulas in both directions.

### Counting one layer with its parent marks

The two permutations \((H_Q,\rho_Q)\) give a bipartite rotation system on the darts, with one edge per site and face count \(c(H_Q\rho_Q)\). Initially there is one planar component per old \(Q_0\)-cycle, with the old darts in their known cyclic order at a single black vertex. Each update takes place in one component, since \(t,u\) belong to the same face in the split layer and the other layer uses only \(t\). The new \(H_Q\)-cycle contributes one black vertex. The split layer gains one face, while the other layer gains one \(\rho_Q\)-cycle. In each layer the two additional edges therefore preserve the Euler equality in that component. Every component remains a planar rotation system with its old root dart.

List its components in known initial order, root each at its designated old dart, and read the remaining old darts around that root's black vertex. Each of the other black vertices is a pair \((e\,f)\). Supply one bit at each pair naming the \(e\)-end. Rooted planar maps with \(N\) edges have at most \(C_0^N\) possible tables; a plane spanning tree, its corner positions for the remaining ends, and a noncrossing matching along its contour give such a code. Edge colours and root orientations cost at most a constant per edge. The sizes of the components across \(h+2m\) sites also take \(O(h+m)\) bits in total.

At every white vertex mark a directed arc from \(t\) to its new \(e\), for each time an extension used \(t\) as parent. These arcs are noncrossing in the cyclic \(\rho_Q\)-order. At the time an arc is added its new endpoint is immediately after its old endpoint. A later insertion preserves the cyclic order of all earlier endpoints. On a vertex of degree \(d\) the number of possible directed arc sets of this kind is at most \(C_1^d\). For \(d\ge3\), extend their underlying simple noncrossing graph to a triangulation of the \(d\)-gon, then flag and orient a subset of its edges. The cases \(d=1,2\) have bounded counts. Every local arc and every rotation can consequently be supplied in \(O(h+m)\) bits per layer.

### Identifying the same cosets in both layers

In each layer start from the known old sites. The children of a site \(t\) are the pairs whose \(e\)-end received an arc from \(t\). Order them by following \(\rho_Q\) forward after \(t\), ignoring all other ends. Every new child is inserted before all existing children. The order of the children of \(t\) is therefore the same in both layers, including when many splits and singleton insertions have taken place at that vertex.

Each new pair has a unique parent site older than both its ends. Thus the two layers describe one ordered forest on the same old roots. Starting at each named old site, match the first child pair in one layer to the first in the other, the second to the second, and so on. Identify \(e\) with \(e\) and \(f\) with \(f\), and repeat at both ends. This recovers the common site names up to a simultaneous relabelling that fixes the old sites. No chronology of independent operations is needed.

Now read \(P=H_P\rho_P\) and \(F=H_F\rho_F\) in the common names, and take \(S=FP^{-1}\). Extend \(R_0\) by all the identified \((e\,f)\) pairs to recover \(R\). These are the original three permutations of the final coset table. The two linear-sized descriptions prove the bound.

The proof applies to any input stock, multiplying its number of rooted initial tables of size \(h\) by at most \(C^{h+m}\). In particular, arbitrary branch histories preserve an exponential initial inventory. The common choice of the \(t\)-corner in the two layers is exactly what lets their ordered forests identify all pairs. A construction with independently registered anchors would require a separate normal-generation argument.

The [decoder check](verify_paired_planar_branch_codes.py) independently permutes each layer's site labels, tests the parent arcs for alternation, and rebuilds the common addresses from the two old root lists. It uses 32 mixed histories of 60 extensions each.
