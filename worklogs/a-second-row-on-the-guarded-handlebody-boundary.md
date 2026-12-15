# A second missing-colour row on the guarded handlebody boundary

Let \(\pi\in S_g\), \(p=12g+2\), and take the [guarded sibling handlebody](paired-guards-for-chapuy-triple-gluings.md). Its genus-\(g\) boundary \(S_\pi\) has \(4p\) triangles. For every \(g\le4\) and every \(\pi\in S_g\), there is a second row on these very triangles for which the two fillings give a triangulation of \(S^3\) with \(12p\) tetrahedra. This includes every permutation of four partners, among them the interlaced order \(1302\). The finite statement uses [explicit rows](fixed_boundary_guarded_witnesses.json) and a [verifier](verify_fixed_boundary_guarded_fillings.py).

## Realization and recovery

The black and white triangles of \(S_\pi\) each have \(2p\) site labels, in old and new banks. Write \(f_0,f_1,f_3\) for the black-to-white matchings along its three side colours. Take the product of the boundary surface with an interval. At height zero, glue each black triangle to the white triangle of the same site, respecting the vertex colours. At height one, use the matching \(K\) instead. A staircase subdivision by the global order of the three triangle vertices takes three tetrahedra per prism. At an end of the product, the gluing is precisely the missing face identification in a tetrahedral table with the colour-2 vertices removed. One sees this by cutting each original tetrahedron near its colour-2 vertex: its truncated part is a triangular prism, with the face of colour 2 opposite the cut. All edges have circular links, since the identifications respect the distinct vertex colours and heights. Removing nonspherical vertex links gives an orientable compact 3-manifold. The bottom filling is the stated handlebody.

The original data can be recovered from a decoration of the output with at most a fixed number of choices per tetrahedron. Record the three ordered spatial vertex colours and heights on its four vertices, the black or white shore, and which of the three prism cells it represents. The two internal triangular shapes determine how to reassemble each prism, after which the three side matchings and the bottom matching recover the native table with its colour labels. The red-blue path recovers the partner order up to reversal as in the guarded chart. Thus if \(M_g\) partner orders admit a sphere row there are at least \(M_g/C^{12p}\) unmarked sphere triangulations at this size for an absolute \(C\). This estimate also applies when the choice of \(K\) depends on the entire input.

## A presentation for any second row

Let \(X_i,Y_i\) be the solved old and new letters of the bottom handlebody. Their values in the free generators \(h_1,\dots,h_g\) are, in the notation of the guarded chart,
\[
 X_{r(u_i)}=X_{\ell(v_i)}=h_i^{-1},\qquad
 X_{r(w_{\pi i})}=X_{\ell(w_{\pi i})}=h_i,\qquad
 Y_{Bi}=X_{Ji}^{-1}.
\]
All other old letters vanish. In the gauge which uses the two red-blue trees, the colour-0 and bottom colour-2 edges have word one. The word of a black-to-white edge of colour 1 or 3 is the old or new letter at its **white** endpoint. In fact the black 13 paths have word one in this gauge, which assigns the same word to the 1 and 3 edges entering each white chamber. Denote the resulting white-site labels by \(t_j\), with \(t_0=1\).

Attach a top edge with letter \(k_i\) from black \(K^{-1}i\) to white \(i\). There is one such generator per white triangle. For each \(j\in\{0,1,3\}\) and cycle of \(d_j=f_j K^{-1}\), add the relator
\[
                  \prod_{i\text{ in }d_j\text{-cycle}} k_i^{-1} t_j(d_j i).
\]
Together with the free bottom generators these present the group of the union with vertex links truncated. Indeed the two truncated fillings share the 013 dual graph and its face disks. Starting from the bottom dual spine, the added edges are exactly the new colour-2 edges. The remaining disks are the three families of alternating top-2 and old-colour bigons, with boundary words as displayed. Gluing the two spines along their common boundary cellulation gives the same fundamental group by van Kampen.

Triviality suffices. By orientable manifold duality, the sum of its boundary genera is at most its first Betti number. All links must therefore be spheres. Filling them gives a closed simply connected 3-manifold, hence \(S^3\). The verifier uses whole group relations. With the optional argument `--native` it also constructs the prism triangulations and recognizes them directly.

For reading the data, the reference matching in old and new banks is \((RJ,VA^{-1})\). Each list in the file gives disjoint cycles on the \(2p\) **source** labels. Compose the reference on the right with those cycles. For example the identity order on two partners needs the transpositions recorded under `01`; the reverse order `10` uses the reference itself. The verification considers every permutation in each of the four degrees and requires an empty-generator presentation after Tietze simplification. The input specifies no switch path and no random seed.

## How far the second row must reach

Map the bottom spine onto the [two-path graph](paired-guards-for-chapuy-triple-gluings.md#which-boundary-curves-could-fill-it) \(H_\pi\). Each old boundary dual edge travels at most one graph edge. Write \(v_i\) for the graph position of a chamber at site \(i\) on either shore. If the union for \(K\) is a sphere, then
\[
     \operatorname{mcb}(H_\pi)\le 6p +3\sum_i d_{H_\pi}(v_{K^{-1}i},v_i),
\]
where \(\operatorname{mcb}\) is the minimum total length of a binary cycle-space basis.

To prove this, extend the old map to every added \(K\)-edge by a shortest path between its endpoints. Factor the free group of the target graph by the images of the added bigon boundaries. The union now maps to this quotient and the map remains surjective because its restriction to the bottom was already surjective. Hence the added boundary words normally generate the target. Their projected cycles span the binary cycle space. Each of the \(2p\) added edges occurs three times and there are \(6p\) fixed-colour steps in total. Decomposing the cycles into simple cycles and choosing an independent subcollection gives the bound.

The minimum basis has length \(\Omega(g\log g)\) with high probability for a uniform partner order by the calculation for \(H_\pi\). Thus the second row must move a typical collection of partners through a total distance of order at least \(g\log g\) in the first handlebody graph. The cost of *specifying* such a row in the prism construction is still just \(12p\) tetrahedra. The open counting step is to produce superexponentially many partner orders with a successful row.
