# Relative fundamental groups of the Borromean halves

Cut the order-four Borromean orbifold along the four-point sphere. Let \(Z\) be a connected underlying half of a finite covering, assembled from connected products \(F\times I\) and solid tori along annular ports. Form \(Z^*\) by attaching a separate cone to each connected component of \(\partial Z\). Its group is the quotient of \(\pi_1(Z)\) by the normal closure of the boundary-component groups.

Form a graph \(P_Z\) on the components of \(\partial Z\), with one edge per product page running from its lower to its upper horizontal end. Loops and repeated edges are allowed. On each solid torus \(T\), port annuli alternate with complementary annuli in \(\partial Z\). Traversing these annuli in cyclic order, transverse to their circle fibres, gives a closed walk \(\gamma_T\) in \(P_Z\) up to cyclic permutation and reversal. Its raw length \(k_T\) is the number of ports of \(T\). Write \(v_T\) for the positive winding of a port circle in \(T\). Then \(P_Z\) is connected and
\[
 \pi_1(Z^*)\simeq\pi_1(P_Z)/
        \langle\!\langle\gamma_T^{v_T}:T\subset Z\rangle\!\rangle .
\]
Each relator has raw walk length \(k_Tv_T\) equal to the order of the core meridian on that local torus orbit, at most four. For a fixed \(B_{r,s,4}\) the corresponding order divides \(r\) or \(s\) on the appropriate half. [Product and torus pieces](borromean-splitting-surface-count.md) · [Winding calculation](borromean-spherical-cut-topology.md)

## Relative van Kampen calculation

Collapse each old boundary component to a separate vertex. The CW quotient is homotopy equivalent to attaching a cone to each component. First take all products together with the collapsed boundary. Collapsing the two ends of one product to two distinct vertices gives the suspension of the connected page, which is simply connected. Its groupoid on these end occurrences is the interval groupoid. Identifying ends at the old boundary vertices then gives the groupoid of \(P_Z\).

Put a mapping collar on the boundary of each solid torus. Each complementary annulus on the outside of this collar maps to a boundary vertex; each intervening port maps into the suspended product page. Every transverse crossing of one port in a specified direction has the same class between its ends, and its circle fibre is killed. Consequently on the attaching torus the primitive fibre slope maps trivially and a primitive transverse slope maps to \(\gamma_T\). Each torus attaches to one component of the product graph because its transverse walk joins all its ports. Connectedness of \(Z\) gives connectedness of \(P_Z\).

In meridian–longitude coordinates on \(\partial T\), choose a primitive port slope \((u,v_T)\) and a complementary slope \((w,z)\) with \(uz-v_Tw=\pm1\). In \(T\) these represent \(x_T^{v_T}\) and \(x_T^z\) for a core generator \(x_T\). Van Kampen imposes \(x_T^{v_T}=1\) and \(x_T^z=\gamma_T\), after choosing a path to this torus. Since \(\gcd(z,v_T)=1\), eliminating \(x_T\) leaves exactly \(\gamma_T^{v_T}=1\). This includes winding one. Changing the transverse slope by a multiple of the port slope preserves the relative word.

On a local orbit the longitude \(w_0\) and meridian \(s\) generate a transitive abelian permutation group \(D\), hence a regular action. Its ports are the orbits of \(\langle w_0\rangle\), so \(k_T=[D:\langle w_0\rangle]=|\langle s\rangle|/|\langle s\rangle\cap\langle w_0\rangle|\). The intersection order is the winding \(v_T\) by the linked calculation. This proves the length formula.

## A restriction on sphere covers

Write \(\beta\) for the cycle rank of the graph of connected halves and lifted splitting surfaces in \(Y\). Killing all splitting-surface groups in the graph-of-spaces presentation gives an epimorphism
\[
          \pi_1(Y)\twoheadrightarrow
          F_\beta * \mathop{*}_Z\pi_1(Z^*).
\]
This construction also works for compressible surfaces. Thus when \(Y=S^3\) the specified powered walks normally generate \(\pi_1(P_Z)\) in *every* half. For a rational homology sphere, their signed edge vectors span the graph cycle space over \(\mathbb Q\). If \(b_1(Y;\mathbb F_2)=0\) in the order-four case, the winding-one walks alone span over \(\mathbb F_2\), since the other winding numbers are even. The quotient forgets the gluing information carried by the splitting-surface groups; these are necessary tests for the indicated global conditions.

## Counting when a surface meets at most three product ends

In \(B_{4,4,4}\), suppose that on each specified side of each lifted splitting surface at most three horizontal product ends occur. Count both ends when a product returns to the same surface. Use the essential cut graphs of the [connector-rank theorem](borromean-connector-rank-count.md) and put
\[
 E_{\mathrm{loc}}=\sum_F 2g(F)\log(l_F+1)
             +\sum_\Sigma q_\Sigma\log(e_\Sigma+1).
\]
The number of actual index-\(n\) rational-homology-sphere covers in this sector with \(E_{\mathrm{loc}}\le E_0\) is at most \(e^{Cn+E_0}\), with arbitrary solid-side connector rank. A fixed individual splitting-genus bound gives an exponential estimate under the three-end condition, for every value of that genus bound.

In a rational homology sphere the relative presentation shows that cycles of length at most four span the cycle space of every \(P_Z\). Indeed a closed walk of length at most four decomposes in graph homology into simple cycles no longer than the walk. The maximum degree of \(P_Z\) is three by hypothesis. Such multigraphs have uniformly bounded treewidth, as do all their subgraphs. To see this, use the [short-cycle classification and decomposition](short-cycle-cubic.md#triangles-and-quadrilaterals). Delete bridges and suppress degree-two paths in bridgeless blocks; single-vertex and cycle blocks have treewidth at most two. The cubic multigraphs still have full short span by cycle projection and path expansion. Split maximal series classes using the same projection, producing cubic 3-edge-connected atoms with full short span. A cubic 3-edge-connected multigraph with parallel edges must be the two-vertex three-edge graph, since otherwise the parallel-pair endpoints have an outgoing cut of size at most two. The simple atoms belong to the list \(K_4,K_{3,3},Y_3,Q_3\) and have at most eight vertices. To reverse a series-class split, use a polygon with alternating port edges; join the closed blocks along their virtual edges to those port edges, then delete the joined edges. For each edge identification join tree decompositions at bags containing both endpoints. Polygon width is two, so the resulting width is at most seven. Edge subdivisions and attachment of bridges preserve the bound; loops contribute no width.

The large-page pairing graph in the connector-rank decoder is a subgraph of \(P_Z\). Thus each of its components is subcubic and has treewidth at most seven, even if deleting the other pages destroys its short-cycle span. Such unlabelled graphs cost exponentially in their sizes. A width-\(w\) simple graph is a spanning subgraph of a \(w\)-tree for sufficiently many vertices: fill the bags in a width-\(w\) decomposition and extend the elimination order to a maximal partial \(w\)-tree. Encode the construction by its rooted plane tree of \((w+1)\)-cliques. Each new vertex attaches along a \(w\)-vertex face of a parent clique; recording the face and an order of its vertices costs a constant depending on \(w\). Mark the original graph edges amongst the \(O(wn)\) supergraph edges. Smaller graphs, loops and parallel multiplicities in the subcubic multigraph, and local port orders cost exponentially as well.

Use this bound on each component of the large-page pairing graph in place of its ordinary pairing factor \((a_i+1)^{p_i}\). The recorded local list of at most three large horizontal patches on a surface matches its graph incidences in at most \(3!\) ways. All other reconstruction steps and both local entropy terms are those of the connector-rank decoder. The coarse restriction inequality for a rational homology sphere forces \(\beta+\sum_Z(d_Z-\sum_i j_i+\sum_Cu_C)=0\). Thus the remaining costs give the claimed estimate. The short-cycle span here follows from the topology of the covering manifold.
