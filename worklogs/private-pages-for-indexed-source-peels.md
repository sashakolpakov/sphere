# An indexed edge for repeated reads

A generalized triangulation of the sphere with \(2n\) tetrahedra supplies an indexed cyclic list of \(n\) sources on a single physical edge. For \(n\ge3\), every source can be read arbitrarily many times, in any order, for four additional tetrahedra per read. One daughter of the indexed edge continues to carry all the original sources in their original cyclic order. Each read makes a new vertex adjacent to its own source. Until used for a closure, two other physical edges independently collect every new vertex.

## The source pages

Use the disk open book of \(S^3\), with binding the boundary of a triangle \(ABC\). Take \(n\) triangular pages with this common boundary. Consecutive pages form the boundary sphere of a ball, triangulated by coning from its private vertex \(x_i\). Thus each sector contains two tetrahedra \(ABCx_i\). Equivalently, start with the join of the binding triangle cycle and the source cycle. The sector between the fan pages at \(x_i,x_{i+1}\) is a bipyramid over the triangle. Replace its three tetrahedra around \(x_ix_{i+1}\) by the two tetrahedra on opposite sides of a new triangular page. These simultaneous replacements have disjoint interiors and give exactly the stated table. The physical edges \(AB,AC,BC\) are each unique, and the link of \(AB\) reads
\[
 C,x_1,C,x_2,\ldots,C,x_n.
\]
Here the separate occurrences of \(C\) correspond to distinct triangular pages. Mark the original sites, binding roles and a directed start to give the sources permanent names.

## A local read

On the current live \(AB\) take its actual face \(ABx_i\). The singleton slit at \(A\) along that face introduces \(Y\) for two tetrahedra. In the edge link this replaces \(x_i\) by \(x_i,Y,x_i\). Starting at \(Y\), follow the positive cyclic direction through this copy of \(x_i\) to the first occurrence of \(C\). Pillow the live \(AB\) at these actual \(Y,C\) faces for two more tetrahedra. Choose as live daughter the one containing the complementary arc. The retained daughter replaces the removed arc by the one step from \(Y\) to \(C\).

To see that this works on every request, partition the original live ring into the intervals between successive page occurrences \(C\). Each contains exactly one original site in a single occurrence. A read changes only its own interval. In that interval it keeps the other copy of its source and the fresh \(Y\), and it retains a boundary page at the same end. Old receipts in the peeled arc can leave the live ring. Their material edges survive. This proves the interval invariant, including arbitrarily many reads at the same source. The other daughter contains just that one original name. The last live daughter is consequently the unique physical \(AB\) carrying all original names. The cyclic linkage gives their index even when all sources have already been read.

The only original site adjacent to \(Y\) is \(x_i\). The pillow adds the edge \(CY\) and puts \(ACY\) and \(BCY\) on the physical side edges of that chosen \(ABC\) page. No operation on \(AB\) divides \(AC\) or \(BC\). In particular, as long as one of them is still unique, every fresh read supplies a face on it.

## Reading two arbitrary multisets

Run the reads for the first nonempty batch, then slit at \(A\) along the star from the single \(AC\) through its fresh vertices. All star edges are available by the preceding construction. The resulting gate \(G_1\) is adjacent to every first-batch receipt. Its cost is two tetrahedra per receipt. All new tetrahedra in this closure omit \(B\), so the live source bank and the unique \(BC\) survive. Run the second nonempty batch from that same source bank, then close at \(B\) through the unique \(BC\), with gate \(G_2\). The second closure omits \(A\), preserving the source bank again. For batch sizes \(k_1,k_2\) the exact total is
\[
                   2n+6(k_1+k_2).
\]
Each gate has exactly its batch among its receipt neighbours, and each receipt has exactly its requested source among the original neighbours. Fixed cell roles give both indexed multisets and their multiplicities. The inverse discards order within a batch.

This supplies a two-batch version of the mixed-pole read with a smaller seed and a persistent source bank. Closure generally splits the collector that it uses. After the two closures the indexed source bank still supplies four-cell reads, but the relevant \(AC\) and \(BC\) faces can lie on different daughter edges. Further common receivers with sublogarithmic mean cost on a high-entropy stock would be needed for a superexponential lower bound. [Prior mixed-pole receipts](single-pole-folds-and-ordered-receipts.md)

The occurrence checker compares every slit and pillow with Regina, tests the sphere and exact sizes, tracks the original cyclic index, and checks the two multisets by their actual adjacencies. The fixtures include alternating source positions and repeated reads across closures. [Native checker](verify_private_pages_for_indexed_source_peels.py)

## Repeated extraction when the original positions can be released

In the same book take \(n\) data sites and one distinguished extra site \(s_0\). Given any ordered list of \(b\) nonempty, disjoint batches of data sites, there is a sphere with
\[
                2(n+1)+2(R+b)
\]
tetrahedra, where \(R\) is the total number used. It contains one gate per batch, a path from \(s_0\) through the gates in order, and a material edge from each used site to its gate. One physical \(AB\) is available again after every batch. The original positions of the extracted sites in the indexed circle are released.

For a batch of size \(k\), mark an actual occurrence of the preceding gate \(s\) on the live edge, initially \(s=s_0\). Slit at \(A\) on the \(k+1\) spokes from \(B\) to \(s\) and the chosen original sites. This costs \(2(k+1)\) tetrahedra. The new gate is adjacent to these spokes' tips and occurs on every resulting \(AB\) daughter. There is one daughter for each gap between consecutive cut sites. [Physical edge circles of a star write](transverse-edge-links-and-batched-permutation-reads.md)

At each selected original site \(x_i\), take its two original sector tetrahedra and their boundary faces opposite \(x_i\). Before the slit these were two \(ABC\) page triangles around the private ball at \(x_i\), on the same physical \(AB,AC,BC\). The slit separates their \(AB\) directions. Their \(AC,BC\) directions still agree. Split \(C\) along the corresponding two-edge cycle in its spherical link and flatten the newly created degree-two bridge. This fuses the two incident \(AB\) daughters at zero net cost. The split isolates the \(C\) corner of the private sector at \(x_i\). The other \(C\) daughter retains the corners of every unconsumed sector. [Bigon fusion](wall-axis-fusion-by-splitting-the-bin-vertex.md)

More explicitly, the \(C\)-link initially has a two-triangle disk per sector between parallel edges from the \(A\) to the \(B\) direction. The gate slit omits \(C\) from every new tetrahedron. The split and flatten separate the selected two-triangle disk from this cyclic list and pair its two boundary banks on the small side, and the remaining two banks on the large side. Thus the large \(C\) still has precisely the original sector disks of the surviving sites in cyclic order, including the fixed original \(s_0\) sector. Neighbouring selected sectors can share a page at the beginning of the batch. At the later fusion use that sector's own old tetrahedron-side occurrence to get its current page. Taking the junctions of all cuts except \(s\) gives a path on the gap daughters. Fusing any initial part of that path leaves the two ends of every unused path edge distinct, which proves legality throughout the batch. The inserted gate tetrahedra survive. The single resulting \(AB\) again sees the new gate and every unconsumed source.

Later moves preserve the material edges between used sites and gates. The marked gates induce exactly the chronological path, with \(s_0\) adjacent to the first gate. The inverse recovers membership of every used vertex in its batch. All vertices and their surviving incidences are taken in the actual final table.

The geometry moves a selected sector to the unfused sentinel. For example, at \(n=9\) the assignments \((147,25,3689)\) and \((245,19,3678)\) give isomorphic final marked triangulations, even fixing the distinguished initial sentinel, the two working endpoints and each chronological gate. The order of the unconsumed sectors and the order of the inputs within a gate survive, while the old interleaving can be lost. The two guarding \(ABC\) triangles of an unconsumed sector form a separating two-sphere. Any independently prepared material edge from a site in its interior to the exterior must end at one of the three boundary vertices or intersect this sphere. This restricts the possibility of carrying another shared index through these particular private sectors. [Native extraction and isomorphism checks](verify_private_extraction_fusions.py)
