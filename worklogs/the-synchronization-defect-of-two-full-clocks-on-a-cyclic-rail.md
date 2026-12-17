# The synchronization defect of two full clocks on a cyclic rail

Take the table with reference identity, a pure cyclic shift from one layer of \(d\) sites to the next around \(r\ge2\) layers, and two layer-preserving rows \((B_t),(C_t)\). The shift returns every address to itself. Let \(P=B_1\) and \(Q=C_2\) be full cycles. Other layer pairs may be disconnected, have fixed sites, and use arbitrarily many cycles. The two full clocks can initially be in any relative order.

For a permutation \(B_t\), write \(U_t\subset\mathbb F_2^d\) for the space spanned by \(e_i+e_j\) whenever \(i,j\) belong to the same cycle. Define \(V_t\) similarly from \(C_t\), and put \(W_t=U_t\cap V_t\). Set
\[
 e=\dim U_2+\dim V_1-2\dim(U_2\cap V_1).
\]
For fixed \(r,d\), sphere tables with \(e\le E\) have at most
\[
                 \exp\bigl(O(rd+E\log(2+d))\bigr)
\]
simultaneous conjugacy classes, with specified layer roles. In particular, if the two opposite perturbations \(B_2,C_1\) have the same unordered cycle partition, then arbitrary choices in *all* other layers contribute at most exponentially. More generally the same holds for \(E=O(rd/\log(2+d))\). The argument allows all three set partitions to vary.

### What each full clock reads

Write \(|p|=d-c(p)\). The map of the shift and the \(B\) row is connected because of \(P\). Its Euler equation reads
\[
             \sum_t |B_t|+ |B_*|=2(d-1),
\]
where \(B_*\) is the product of the layer permutations along the return of the inverse shift times the \(B\) row. Choose the origin so that \(P\) is the leftmost factor, and write \(B_*=P w\). Then
\[
         \sum_{t\ne1}|B_t|+|Pw|=d-1.
\]
The triangle inequality applied to \(P=(Pw)w^{-1}\) forces \(|w|=\sum_{t\ne1}|B_t|\) and puts \(w\) on a transposition geodesic to \(P^{-1}\). Each individual \(B_t\) is also on this geodesic: if \(w=u B_t v\) additively then \(|B_t^{-1}w|\le|u|+|v|\), with equality by minimality. Thus the numerical \(P\)-clock reads each \(B_t\) other than itself as a noncrossing permutation, with the orientation of \(P^{-1}\). It also reads \(C_1\) from the planar pair \((P,C_1)\), in the positive orientation. The \(Q\)-clock similarly reads all other \(C_t\), as well as \(B_2\). Both lists in their own numerical coordinates cost \(O(rd)\) bits using Catalan codes. In particular
\[
       \sum_{t\ne1}\dim U_t\le d-1,\qquad
       \sum_{t\ne2}\dim V_t\le d-1.
\]

### Rank at an arbitrary number of layers

Use the [cone presentation of the native group](summing-the-symmetric-sphere-fibre-over-three-unordered-partitions.md). The target has one vertex for the shift with the \(B\) row and one for the shift with the \(C\) row, by their full clocks. The \(d\) shift cycles give parallel edges indexed by the addresses. Each connected component of a \((B_t,C_t)\) incidence graph maps its edges, by address, onto those target edges, and the cone fills its fundamental group. The binary cycle space of this incidence graph comprises exactly the vectors of even parity in each \(B_t\)-block and each \(C_t\)-block, namely \(W_t\). The parallel-edge graph has cycle space \(V=\{x:\sum_i x_i=0\}\). Therefore its native first homology over the binary field has dimension
\[
                 d-1-\dim\sum_t W_t .
\]
In particular spherehood requires \(\sum_tW_t=V\), while \(W_1=V_1\) and \(W_2=U_2\). Taking dimensions and using both preceding budgets gives
\[
       \sum_{t>2}\big(\dim U_t+\dim V_t-2\dim W_t\big)\le e.       \tag{1}
\]

### Recovering the alignment on every remaining site

Inside one \((B_t,C_t)\) orbit with \(m\) sites, \(b\) cycles of \(B_t\) and \(c\) cycles of \(C_t\), the spaces \(U_t,V_t,W_t\) have dimensions \(m-b,m-c,m-b-c+1\), respectively. The summand of (1) on this component is \(b+c-2\). If \(b=c=1\), the two full cycles on that orbit coincide: planarity forces their quotient to have \(m\) cycles. For all other components \(b+c\le3(b+c-2)\). There are therefore at most \(3e\) cycles on the two shores of the exceptional components over *all* layers \(t>2\).

In each clock mark which cycles in its recorded list belong to the exceptional components. This costs \(O(rd)\) bits. Record these exceptional connected plane maps, separately at each layer, as ordered rooted maps of total size at most \(rd\), again costing \(O(rd)\) bits. For each \(B_t\)-cycle of a recorded map, send the numerical \(P\)-image of one dart; for each \(C_t\)-cycle send its numerical \(Q\)-image. Each image now extends around the entire specified cycle in its given direction. Every occupied site of the map obtains both numerical addresses. These \(3e\) images cost at most \(3e\log_2 d\) bits.

The two copies of \(B_2,C_1\) must intertwine under the unknown address bijection. So must each remaining \(B_t=C_t\) on its nonexceptional sites; which numerical sites and their full cycle actions are already known on each list. Propagate any known address pair under these simultaneous permutations, including inverses. A propagation component disjoint from all exceptional sites is invariant under every \(B_t,C_t\) for \(t>2\) and under \(B_2,C_1\). Its indicator is then orthogonal to every \(W_t\), including \(W_1=V_1,W_2=U_2\). Since the \(W_t\) span \(V\), such a nonempty component must be the whole address set. Thus either the exceptional address pairs determine the full alignment, or just one freely chosen initial image is needed. This reconstructs every row up to simultaneous conjugacy and proves the count.

### Common orders from parallel cells

There is a second estimate that can apply at large \(e\). In each extra layer group its sites into cells with identical \(B_t\)-part and identical \(C_t\)-part. On one such cell the induced cyclic orders of the two actual row permutations agree: restrict the planar pair graph to just those parallel edges. At a vertex the partition by its opposite neighbours is noncrossing in its rotation. To see this, retain only its incident edges and their opposite endpoints, remove a small disk about the vertex, and observe that the other endpoint stars are disjoint inside the complementary disk.

Write \(G_t\) for the permutation cycling each cell in this common order. On the \(P\) chart first read \(B_t\), then send the cell partitions of its cycles by Catalan codes costing \(O(d)\) bits in the layer. The resulting permutations \(G_t\) can be recorded at the same cost on the \(Q\) chart using \(C_t\). Let \(z\) count the joint orbits of all \(G_t\) for \(t>2\), together with \(B_2,C_1\). The number of alignments from these two lists is at most \(z!\,2^d\): match their orbits and give one image in its assigned orbit for one dart of each. Their size product is bounded by \(2^d\). Consequently the logarithmic inventory bound also holds with \(E\log(2+d)\) replaced by \(z\log(2+z)\) on a subfamily of bounded \(z\).

The sphere condition bounds \(z-1\) by the sum of the cycle ranks of the *simple* bipartite support graphs of the extra layers. Project \(V\) onto the even subspace on the \(z\) orbits by summing coordinates in each orbit. The projection kills \(W_1,W_2\). On each remaining \(W_t\) it factors through the cycle space of the simple graph, since a cell has just one orbit label. The required surjectivity follows from \(\sum W_t=V\). Thus both an appreciable discrepancy between the end partitions and many independent cycles surviving parallel-edge collapse are needed for growth beyond an exponential.

The rank criterion is necessary and integral spherehood is stronger. The [checker](verify_shift_rail_clock_synchronization.py) compares the rank to the actual native abelianization and tests the propagation directly with the two numerical charts independently numbered. At the three tested sizes it checks all 1,864 pair-planar inputs and reconstructs the alignment in all 552 zero-binary-rank cases.
