# The sphere count with bounded-length edge relators

The exponential sphere-counting problem remains equivalent when the peripheral presentations are required to have every relator of length at most 24. This follows from the [vertex-preserving degree reduction](bounded-degree-one-vertex-recoding.md), and concerns actual normal generation.

Let \(A_g^{24}\) count presentations on \(g\) generators with \(g\) nonempty cyclic relators, subject to the following requirements:

* each generator occurs exactly three times in total, counting inverses;
* every relator has length at most 24;
* the Whitehead graph is the cubic dual of a stacked simplicial sphere, and the recovered pairings of its triangular faces reverse boundary orientation;
* the relators normally generate the free group.

Identify presentations by signed permutations of generators, permutations of relators, cyclic shifts, and inversions of whole relators. The [peripheral reconstruction theorem](sphere-whitehead-presentations.md) applies to exactly these data. In particular the last condition gives a one-vertex sphere triangulation with \(g-1\) tetrahedra, marked by a dual spanning tree. No sphere-recognition assumption is hidden in the preceding combinatorial requirements: triviality of the group forces the reconstructed compact manifold to have one spherical boundary.

Write \(g_N\) for the unlabelled one-vertex sphere count. The reconstruction and the number of choices of a dual spanning tree give
\[
 A_{N+1}^{24}\le {2N\choose N-1}g_N .
\]
Conversely recode each one-vertex sphere with \(N\) tetrahedra into one with \(m\le7N\) tetrahedra and edge degrees at most 24. Choose any dual spanning tree in the output. Each edge relator is obtained from its degree-length dual edge circuit by deleting the tree letters. Its cyclic length is therefore at most 24. The reconstruction theorem shows it is nonempty and cyclically reduced, and that each generator still occurs exactly three times. Hence
\[
 g_N\le\sum_{m=N}^{7N}109^m A_{m+1}^{24}.
\]
These two inequalities prove the claimed exponential-counting equivalence. The bound on word length need not bound the degrees of the reconstructed triangulation in the reverse direction, because tree letters have been omitted; that implication is not used.

Thus both the number of occurrences of an individual generator and the length of an individual relator can be bounded by absolute constants in the full problem. This does not evaluate the number of normally generating systems. The stacked-sphere and orientation conditions remain part of the count.
