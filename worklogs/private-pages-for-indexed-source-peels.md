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
