# Counting from the dual graphs of cut boundary surfaces

Use the fixed four-point splitting sphere in the order-four Borromean orbifold. In each connected half cover cut every attaching annulus having at least one boundary circle inessential on its closed splitting surface. Call the other annuli kept. Assume that each product page \(F\times I\) has at most two kept annuli. The splitting surfaces themselves may have arbitrarily high genus.

This note extends the [sphere-and-torus cut count](borromean-toral-cut-count.md) by retaining the internal graph at each higher-genus splitting surface. The separate restriction on kept annuli remains part of every estimate below.

Let \(l_F\) be the covering degree of a product page. On one specified side of a splitting surface \(\Sigma\), take the essential boundary circles of the cut annuli. If nonempty, let \(B_\Sigma\) be their dual graph, with \(e_\Sigma\) edges and cycle rank \(q_\Sigma\). Count the two sides separately, and put
\[
 E(H)=\sum_F 2g(F)\log(l_F+1)
       +\sum_{\Sigma:e_\Sigma>0}q_\Sigma\log(e_\Sigma+1).
\]
For every field \(K\), the number of actual degree-\(n\) subgroups satisfying the kept-annulus hypothesis, \(b_1(Y_H;K)\le b\), and \(E(H)\le E_0\), is at most
\[
                         e^{Cn+E_0}(n+1)^b.
\]
There is also the weighted estimate
\[
 \sum_{\substack{[U:H]=n\\\text{at most two kept annuli per page}}}
       e^{-E(H)}Q^{-b_1(Y_H;K)}\le e^{C'n},\qquad Q\ge n.
\]
In particular fixed bounds on the individual page genera and the individual ranks \(q_\Sigma\) give exponential sphere and rational-homology-sphere counts. A bound on individual splitting genus implies both bounds. The kept-annulus hypothesis is automatic for spheres and tori, but is not asserted for general higher-genus surfaces.

## Boundary graphs and homology

A cut annulus is mixed if exactly one end is essential. Every essential circle under consideration is the unique essential end of a mixed annulus. The edges belonging to different \(B_\Sigma\)'s are therefore disjoint in the local assembly graph \(D_Z\) of a half \(Z\). Annuli with both ends inessential belong to none.

Each \(B_\Sigma\) is connected. If its complementary surface pieces have genera \(g_i\), Euler characteristic gives \(q_\Sigma=g(\Sigma)-\sum_i g_i\le g(\Sigma)\). Cutting additionally along inessential circles leaves exactly one patch containing all essential cuffs of each complementary piece. Every vertex of \(B_\Sigma\) is thus an intrinsic horizontal patch in a component \(C\) of the cut half. Different patches may lie in the same \(C\). Its cuffs form a definite block of mixed ports, ordered in a fixed representative of the local covering data; no arbitrary partition is required.

Construct a ribbon surface \(S_C\) as in the toral proof: solid tori give disks, a page with two kept annuli gives a band, and a page with one gives a band with a free end. An isolated page with no kept annuli contributes zero capped ribbon genus. A continuous function \(F\to[0,1]\), constant on each boundary circle with prescribed values at the kept circles, defines the map of a general page to its band. No disk or annulus assumption on \(F\) is needed. The resulting map \(C\to S_C\) surjects on fundamental groups, sends every old horizontal patch into \(\partial S_C\), and kills the core loop of every cut annulus. Write \(u_C=b_1(\bar S_C;\mathbb Q)\) after capping the boundary.

The selected capped-surface characters lift independently to the half together with its \(d_Z=\beta_1(D_Z)\) graph characters. Their space has dimension \(d_Z+\sum_Cu_C\), and their restrictions to all horizontal patch groups vanish. On a closed splitting surface the restriction therefore factors through \(H_1(B_\Sigma;\mathbb Q)\), of dimension \(q_\Sigma\). This follows from the graph-of-spaces presentation of a surface cut along a multicurve: killing its vertex groups leaves only its dual graph. If there are no essential cut circles, one patch contains the full genus and the restriction is zero.

With \(\beta\) the cycle rank of the original graph of halves, global Mayer--Vietoris gives
\[
 \beta+\sum_Z\left(d_Z-\sum_{\Sigma\subset\partial Z}q_\Sigma
                         +\sum_{C\subset Z}u_C\right)
               \le b_1(Y_H;\mathbb Q)\le b_1(Y_H;K).
\]
Losses are counted separately on the two sides of each surface. Their essential multicurves need not agree.

## Replacing a boundary graph

Replace in \(D_Z\) the edges of one \(B_\Sigma\) by a new node, with one incidence edge for each of its patch vertices, attached to the component containing that patch. Repeated visits to a component remain separate incidences. If the boundary graph has \(e\) edges and \(v\) vertices, the edge count changes by \(v-e\) and the vertex count by one. Connectivity is preserved, so cycle rank drops by \(e-v+1=q_\Sigma\). Applying this to their disjoint edge sets gives rank \(d_Z-\sum_\Sigma q_\Sigma\). Loops, parallel edges and different patches in the same component cause no problem. Since \(v\le2e\) for every nonempty connected boundary graph, the total size remains linear.

Record the connected graph \(B_\Sigma\), with ordered incident ports at its vertices, at the new node. A connected graph with \(e\) edges and cycle rank \(q\) has at most \(C^e(e+1)^q\) such codes. Choose a rooted plane spanning tree, give the positions of parent and children in each full port list, and pair the remaining ports in fixed order. There are \(q\) remaining edges. Tree shapes, degree lists and port subsets cost exponentially in \(e\); the remaining pairings cost at most \((2e)^q\). Number the vertices in a fixed representative of this recorded graph; these are the incidence positions of the new node. The component side supplies a fixed ordered block of pending cuffs for each patch. Match the lists in order, with no additional permutation of the cuffs.

## Completing the count

Each boundary node contributes the factor \((e_\Sigma+1)^{q_\Sigma}\) retained in \(E(H)\). A page cover contributes \(e^{Cl_F}(l_F+1)^{2g(F)}\) by the surface-map count. Choosing at most two kept ports and recording their shifts costs only another exponential factor in \(l_F\). The remaining component encoding costs \(e^{Cl}(l+1)^{u_C}\). These are the local data of the toral proof with the two extra factors retained.

Encode the modified local assembly graph by a rooted plane spanning tree and pair the remaining ports, charging its reduced cycle rank. Expanding the recorded boundary graphs reconstructs all mixed annuli; ordinary edges reconstruct those with both ends inessential. Equivariant annular shifts cost exponentially, since their degrees have linear total. Finally join the original halves along their surface-cover ports, at cost \(e^{O(n)}(n+1)^\beta\). Sums of all local degrees, boundary-graph edges, genus labels and ranks are \(O(n)\), so recording their strata costs \(e^{O(n)}\).

The code count before applying homology is bounded by \(e^{Cn+E(H)}\) times \((n+1)\) to the exponent on the left of the Mayer--Vietoris inequality. That inequality proves the cutoff estimate. Summing the same codes with their reciprocal weights proves the weighted statement, since \((n+1)^k/Q^k\le(1+1/n)^{O(n)}\) for \(Q\ge n\) and all relevant \(k=O(n)\). Fixed page-genus and boundary-rank bounds give \(E(H)=O(n)\) by \(\log(l+1)\le l\), \(\log(e+1)\le e\) and the linear degree sums. Pages with three or more kept annuli remain outside this argument.
