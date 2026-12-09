I could not establish a sublogarithmic relative triangulation cost. The high-degree disk block isolates a plausible saving, but its essential triangulation step remains unproved. **No counterexample follows.**

The stationary replacement in the notes passes the relevant algebraic check. For
\[
P_i=(m_i/q,n_i/q),\qquad B=VH,
\]
one has
\[
BP_i-P_i=(n_i,m_i+qn_i)=h_i.
\]
A return path contained in the open fundamental square adds no lattice jump. Thus the stated recurrence preserves the image of the conjugacy record. This supports distinguishability; it supplies no triangulation of the horizontal strip.

The vertical-stage argument uses a geometric feature unavailable horizontally: all occupied coordinates in a column lie in one hole-free sleeve. Subdividing that sleeve into coarse prisms gives bounded local strand complexity. The holes lie in empty complementary blocks, where the \(R\)-dependent base triangulation can be built without carrying the column’s strands through it. Horizontally, selecting different gaps prevents that separation.

Here is the strongest disk-block construction I can formulate, and exactly where it stops.

Take a disk \(D\) with an incoming boundary interval \(I_0\) and \(k\) outgoing intervals \(I_1,\ldots,I_k\), separated by boundary intervals used for attaching the complementary pieces. Set
\[
W=S^1_x\times D.
\]
Choose simple arcs \(\gamma_j\subset D\) from \(I_0\) to \(I_j\). For distinct stations \(x_a\) and a port record \(j_a\), put
\[
\alpha_a=\{x_a\}\times\gamma_{j_a}.
\]
The arcs \(\alpha_a\) are disjoint because their \(x\)-coordinates differ. Tree-shaped arrangements of these blocks can route strands towards the chosen gaps.

This gives an embedding, but not the needed chart. The missing lemma is:

> With the port identifications and product framings fixed, triangulate the pair  
> \[
> \left(W,\bigcup_{a=1}^{n}\alpha_a\right)
> \]
> relative to compatible port and outer-boundary meshes, carrying the arcs as edge subcomplexes, using at most \(a(k)n+b(k)\) tetrahedra, where \(a(k)=o(\log k)\). The triangulated pair must represent the specified page-arcs up to isotopy relative to the marked boundary.

An additive bound \(C(n+k)\), with \(C\) independent of \(k\), would be particularly useful. Allowing an arbitrary coefficient \(C_k n\) does not establish the required saving.

There are three concrete obstacles to proving this lemma by the apparent elementary construction.

1. **Cutting the circle does not finish the problem.** Cutting \(W\) at a station missing the arcs gives the ball \(D\times[0,1]\), containing the prescribed proper arcs. Even granting a boundary mesh with \(O(n+k)\) triangles, coning that boundary only triangulates the ball. It does not make the interior arcs edges. Routing every arc through the cone vertex makes them intersect. Resolving that common vertex while preserving the relative isotopy class is precisely the unpaid operation.

2. **Cutting along page disks repeats the port structure.** Each page-arc can be joined to a boundary path in its page, producing a boundary-parallelism disk. These disks can be chosen disjoint at distinct stations. However, the boundary paths can traverse many intervening port intervals. Making all their traces simplicial has no demonstrated additive bound. Alternatively, cutting into a separate slab for every station and reproducing a \(k\)-port disk mesh in every slab pays \(O(kn)\). A balanced tree avoids that full replication, but retains the logarithmic routing cost.

3. **Matching endpoint counts is insufficient.** A triangulation carrying some disjoint arcs between the selected endpoints need not carry the specified arcs relative to the boundary. Changing their routing can change the tangle. Likewise, simplifying port attachments by unrecorded twists can change the meridian–longitude registration. For the original strip, those registrations determine the fillings \(\mu\pm\lambda\); they cannot be forgotten when attaching the complement.

The exact unproved step in my best candidate is therefore **a simultaneous relative triangulation of the page-arc tangle inside \(D\times[0,1]\), with sublogarithmic cost per selected port and compatible sparse meshes on every attaching face**. Neither disjointness of the embedded arcs nor small boundary size proves that extension bound.

This is a failure of the proposed construction, not a lower bound excluding other three-dimensional constructions. I found no actual saving over the stated logarithmic chart, and no alternative mechanism in the two notes that closes the gap. I made no project changes or censuses.