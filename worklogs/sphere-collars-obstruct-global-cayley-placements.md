# Repeated surface collars obstruct mean-cost placements in every bounded-degree Cayley graph

There are honest simplicial spheres \(T_k\) with \(N_k\) tetrahedra such that for every fixed \(d\), all placements of their native dual vertices in **any one** \(d\)-generated group satisfy
\[
 W(T_k)+E(T_k)\ \ge\ c_d N_k\log\log N_k .
\]
Here \(W\) sums the group-word distances across the dual edges and \(E=\sum_x m_x\log(1+m_x)\) prices the site occupancies. Both terms are global. The target group can depend on the entire sphere. The same conclusion, with a constant depending on \(\Delta,\epsilon\), holds for every host graph of degree at most \(\Delta\) with at most \(N_k^{1-\epsilon}\) vertex orbits, for fixed \(\epsilon>0\). These include regular covers of bases of that order.

## A bound uniform over the choice of host

In any one degree-\(\Delta\) graph \(Z\) with \(q\) vertex orbits, the number of connected unlabelled cubic graphs on \(k\) vertices admitting a placement of cost \(W+E\le x\) is at most
\[
 q\exp\bigl(C_\Delta(k+x)\bigr).
\]
Fix one representative in each orbit and local port orders throughout \(Z\). Move the image of a guest root to its orbit representative by a host automorphism, then record the resulting routes in the fixed port orders. Encode a rooted plane traversal of a guest spanning tree with its two local slots per tree edge. For each guest slot give its host walk by its successive local ports. Integrating the tree walks gives the host sites of all placeholders. For every slot give the destination placeholder by its ordinal within the known fibre at the walk's terminal site, plus the incident slot at that destination. All walks together cost \(O_\Delta(k+W)\) and these ordinals cost at most \(3E+O(k)\). This bound is uniform for finite and infinite hosts. A Cayley graph has one orbit.

For even \(k=2r\), fix a named Hamilton cycle and add a perfect matching between its first and last \(r\) sites, avoiding the two cycle edges between halves. This yields at least \(r!-2(r-1)!\) assignments. Each resulting connected simple cubic graph has at most \(3^k\) choices of its matching complementary to the distinguished cycle, and at most \(2k\) choices of a cycle origin and direction. Thus the number \(M_k\) of distinct types obtained satisfies
\[
 \log M_k=\tfrac12 k\log k+O(k).
\]
For the upper estimate use \(M_k\le r!\).

## A sphere with disjoint repeated copies of all these guests

For each resulting graph \(G\), thicken any orientable ribbon structure by vertex disks and edge rectangles and cap all boundary components to get a closed surface \(F_G\) of genus \(O(k)\). Give each cubic vertex disk three disjoint port intervals alternating with free boundary intervals. Triangulate these disks and the rectangles with constant-size pieces agreeing on their port intervals. Triangulate each cap by coning its boundary, using fixed subdivisions to make the entire surface honest simplicial if necessary. The coarse surface has \(O(k)\) triangles. Choose one representative triangle in each vertex disk. Paths in its connected triangle dual run to each of its three port intervals; a route across the corresponding edge rectangle reaches the next vertex disk. Thus every edge of \(G\) has a route in the **surface dual** of bounded length and bounded edge congestion, with absolute constants. The cap triangles need not be used by these routes. The representatives are distinct.

The [surface-map Heegaard embedding construction](../surface-map-heegaard-embedding-cost.md) gives two complementary handlebodies in \(S^3\) with this prescribed boundary chart at total cost \(O(k\log(2+k))\). Apply its common-boundary change to the one-skeleton of the coarse surface triangulation itself. If the construction subdivides or stars triangles of this input chart to match vertex counts or to give an honest final pair, the resulting boundary is a refinement with \(O(k)\) triangles. A transition collar restores the *exact* coarse chart on the inside at \(O(k)\) cost: use coarse triangles below their triangulated refinements, triangulate each common vertical edge rectangle compatibly, then cone the boundary of each triangular prism to its own interior point. This correction is used only at the two ends. The estimates for routes in the repeated coarse chart are independent of the filling charts.

Between these two handlebodies insert \(L=\lceil\log(2+k)\rceil\) consecutive copies of \(F_G\times I\). A fixed surface vertex order gives the compatible three-tetrahedron triangulation of each triangular prism in each slab. Inside each representative prism choose a tetrahedron. Lift the surface-dual paths to native dual routes within the slab: a prism has a connected three-vertex internal dual and shares triangular sides with its neighbouring prisms. Their lengths and congestion remain bounded. Distinct slabs have disjoint tetrahedra and their routes use only internal dual edges of their own slab.

Take the connected sum of the resulting spheres over all \(M_k\) graph types using simplicial tetrahedron balls in the filling regions, away from every marked slab. Disjoint sum balls, if needed, are supplied by bounded local refinements there. The coarse collar is an honest simplicial product; relative fillings, and a fixed derived subdivision if needed at interfaces, preserve the size, distinct representatives and constant route congestion. A connected sum of spheres is a sphere. Its tetrahedron count satisfies
\[
 c k L M_k\le N_k\le C k L M_k .
\]
The lower bound already follows from the \(k\) distinct tetrahedron representatives in each slab. The upper bound includes every handlebody, collar and sum ball. In particular \(\log N_k=\log M_k+O(\log k)\), and \(\log k=\Theta(\log\log N_k)\).

## Averaging the guest costs in the same host

Fix one host \(Z\) and any placement of all of \(T_k\). In each slab place \(G\) using its representative tetrahedra. Summed over all slabs and graphs, the induced \(W_G\)'s total at most \(C W(T_k)\), by bounded dual-edge congestion and the triangle inequality. The sum of the induced \(E_G\)'s is at most \(E(T_k)\). The representatives are disjoint and \(a\mapsto a\log(1+a)\) is superadditive on nonnegative integers.

For \(q\le N_k^{1-\epsilon}\), we have \(\log M_k-\log q\ge(\epsilon/2)\log M_k\) for large \(k\). The per-host bound shows that fewer than half of the \(M_k\) types admit a placement in this \(Z\) at cost at most \(c_{\Delta,\epsilon} k\log k\), taking the constant sufficiently small. Every other type has \(L\) expensive slabs. Using the summed costs and upper bound on \(N_k\) gives \(W(T_k)+E(T_k)\ge c'_{\Delta,\epsilon} N_k\log k\). In the Cayley case take \(q=1\), \(\Delta\le2d\). The choice of a different ambient group for each \(T_k\) has no effect on the argument.

**Persistence under local recodings.** Suppose a linear-size sphere recoding represents distinct old tetrahedra by distinct new ones, and the old dual edges have routes of bounded congestion in the new dual. Every new placement then pulls back to the old representatives at cost at most a constant times the new cost. Thus the obstruction also occurs on [uniformly expanding sphere duals](expanding-sphere-enrichment.md): on the input side of that construction every old tetrahedron retains a nonempty bounded connected cluster, and every old face retains a neighbouring pair between its clusters. Connecting representatives takes bounded walks; each fixed new edge has bounded load from the four old dual edges incident at each nearby representative. The subsequent marking-removal replaces tetrahedra by bounded connected clusters once more. Further applying the [annular edge normalization](expanding-torsion-generated-subgroups.md#why-the-annular-retriangulation-preserves-dual-expansion) gives uniformly expanding sphere duals whose every primal-edge degree lies in \(\{4,5,6,9\}\): its representative and bounded-load route assertions are explicit and require no bound on old vertex degree. All sizes remain comparable to \(N_k\); when transferring the orbit bound \(q\le N_{\rm new}^{1-\epsilon}\), use \(q\le N_k^{1-\epsilon/2}\) for large \(k\).

This rules out a universally linear budget for the [variable-group development code](developing-sphere-dual-graphs-in-variable-groups.md) on the original triangulation and on those route-preserving recodings. The regular-cover version there allows as many as \(N/\log N\) base types, which exceeds the orbit range of this obstruction. A reconstruction that records repeated collars once may be substantially cheaper. This family gives a placement-cost lower bound, not a superexponential count of sphere triangulations.

## A cheap multi-type host must use a base of large treewidth

Take the expanding version of \(T_k\) above, still writing \(N=\Theta(kLM_k)\). Give its native dual edge expansion constant the name \(h_0>0\). Let its placement with cost \(X=W+E\) be routed in a connected regular graph cover \(Z\to B\) of maximum base degree \(\Delta\). Restrict the base to the union \(B_0\) of the projected walks, including the root site. It is connected and has at most \(1+W\) vertices. All the used lifts belong to one component over \(B_0\). That component is a regular cover of \(B_0\): a deck transformation taking one point to another over the same vertex and in the same component preserves that whole component. Thus only the visited base matters.

Give each vertex of \(B_0\) the mass of the tetrahedra projecting there. Take a nonempty separator \(S\) of size at most \(\operatorname{tw}(B_0)+1\) for which every remaining component carries at most \(N/2\) mass. To see existence, take a tree decomposition, assign each mass to a bag containing its vertex, and use a mass centroid of that tree. The bags of each remaining component lie on a single side of the centroid once vertices of the centroid bag are removed, by the defining subtree and edge properties. The one-site case uses the site itself.

For each component \(C\) and integer \(j\ge1\), consider the guest vertices projecting inside \(C\) at distance at least \(j\) from \(S\). Expansion applies to each such set since its mass is at most \(N/2\). For a guest edge with both projections in one \(C\), its total contribution to all these edge cuts is the difference of the two endpoint distances in absolute value. With endpoints in different components it is the sum of their distances, since any projected walk joining them visits \(S\). Endpoints in \(S\) have distance zero and obey the same inequality. Consequently
\[
 h_0\sum_{v\in T_k^{(3)}} d_{B_0}(f_B(v),S)\ \le\ W.
\]
Choose \(R=\lceil C_1(1+W/N)\rceil\) for a large absolute constant depending on \(h_0\) and the retained proxy density. Fewer than \(kLM_k/4\) guests then lie farther than \(R\) from \(S\). Fewer than a quarter of the slabs can have all \(k\) of their distinct proxy tetrahedra outside this neighbourhood. Also fewer than a quarter have induced cost greater than \(C_2 k(1+X/N)\), by the earlier cost sum. At least \(M_k/2\) different graph types therefore have a cheap copy with **some** root projecting within \(R\) of \(S\). This costs no choice of a prescribed root of a guest type.

In the per-host code these roots need only use the at most \(|S|(1+\Delta)^{R+1}\) corresponding deck orbits. Hence
\[
 \log M_k\ \le\ \log(\operatorname{tw}(B_0)+1)
          +O_{\Delta,h_0}\bigl(k(1+X/N)\bigr).
\]
In particular \(X=O(N)\) forces \(\operatorname{tw}(B_0)+1\ge N\exp[-O(\log N/\log\log N)]\). If \(\operatorname{tw}(B_0)\le N^{1-\epsilon}\), the full \(\Omega_{\Delta,\epsilon}(N\log\log N)\) obstruction holds.

For a planar base this last lower bound holds regardless of its initial size. If \(W\ge N^{3/2}\) it is immediate. Otherwise \(B_0\) is planar on at most \(1+N^{3/2}\) vertices and has treewidth \(O(N^{3/4})\). The treewidth estimate follows by recursively applying balanced planar separators, adding each separator to its descendant bags and summing a geometric series of square roots along each branch. Loops and parallel edges do not change treewidth. This rules out even an unlimited planar dictionary for this regular-cover placement strategy; the unrestricted near-linear base could itself have large treewidth. [Lipton and Tarjan, planar separator theorem](https://doi.org/10.1137/0136016)

Root independently audited the complete argument, including the constant-size routes in vertex disks and edge bands, the exact coarse-chart transition collars, the common logarithmic repetition count, disjoint representatives, superadditivity of fibre entropy, and the uniform count for hosts with several vertex orbits.

Root also independently checked the later separator argument: restriction to the connected visited base preserves a regular covering component, the weighted tree-decomposition centroid gives the needed separator, each projected walk pays for all its threshold cuts, and a positive density of distinct proxies supplies at least half the graph types with a cheap rooted copy near the separator. The two cases for W justify the planar conclusion without assuming a linear budget first.

## A multi-type cover can absorb the repeated slabs

Before expander enrichment take \(L=\lceil k\log^2(2+k)\rceil\) identical coarse slabs for each cubic input. The same averaging proof gives \(W+E=\Omega_d(N\log\log N)\) for every single \(d\)-generated target group. Indeed \(N=\Theta(M_k kL)\), the slab proxies still have positive density, and \(\log N=\Theta(k\log k)\).

These spheres also have an injective placement in a regular cover of a bounded-degree base with \(q\log(2+q)=O(N)\). Use one base vertex per tetrahedron position of a single product slab for each \(G\), and a separate vertex for each tetrahedron in the end charts, fillings and connected-sum collars. Thus \(q=O(M_k k\log(2+k))\). Repeat the same prism triangulation in every layer, including any fixed subdivision. Give the tetrahedron in copy \(\ell\) of a slab position integer coordinate \(\ell\); give singleton types coordinate zero. Retain one base arrow per repeated facet rule with its layer change, one separate arrow for an end exception leading to a filling, and one arrow for each remaining singleton crossing. The base degree is bounded since each slab facet position has a fixed number of rules including both end exceptions.

Use the integer changes as edge voltages. Each actual dual edge traverses one arrow in the integer-voltage derived graph. Its connected component containing the guest covers the base regularly, since translations taking points in one fibre of that component to each other preserve it. Each tetrahedron has a distinct pair (type, coordinate), so \(E=N\) under the binary convention and \(W=2N\). Finally \(\log q=O(k\log k)\), so even a complete numbered base description costs \(O(M_k k^2\log^2(2+k))=O(N)\) bits. The voltage values need not be transmitted. This separates one homogeneous group from the [multi-type regular-cover criterion](developing-sphere-dual-graphs-in-variable-groups.md) at its full raw base-table price. It uses periodicity before expander enrichment and makes no claim of such periodicity afterwards.
