# Balanced cycle partitions on the numerical donor edge

The registered [private beta product](the-surface-product-inside-the-private-beta-fillings.md) realizes the cycle partition of any permutation of \(k\) *numerical positions* by distinct true edges. Transferring a coarse version of this partition to spheres would give a superexponential lower bound. The transfer only has to keep an unbounded number of distinguishable choices per tetrahedron; it can lose most of the original permutation.

## The material incidence

In ball \(i\), call \(x_i\) the direct \(QD\) edge common to its \(A^+\) and \(B^-\) panels. At numerical position \(j\), the global gluing puts \(A^+_j\) against \(B^-_{p^{-1}(j)}\), giving \(x_j=x_{p^{-1}(j)}\). The second direct edge touches the other two panels and never contributes another identification of the first kind. The distinct edges \(x_j\) are therefore in bijection with the cycles of \(p\). This is also the odd-dart orbit calculation for the face permutation in the product construction.

The station tip \(v_j\) in that panel occurs in both a \(QD v_j\) triangle on \(x_j\) and a \(VU v_j\) triangle on the oriented numerical edge. Thus the station and its cycle edge meet a common true face. If finite vertices are preferred, one barycentric subdivision gives a two-edge path from the midpoint of \(x_j\), through the centre of that face, to \(v_j\). Fixed simplex-dimension and panel marks specify the path and the numerical sectors. The [native check](verify_suspension_of_private_fillings.py) compares the partition by true \(A^+\) edge identities directly with the permutation orbits.

## A counting threshold

Set \(k=Lm\). Restrict \(p\) to have \(L\) cycles of length \(m\). There are \(k!/(m^L L!)\) such permutations and
\[
                         \frac{k!}{(m!)^L L!}
\]
different unlabelled partitions of the numbered sites. Every balanced partition occurs. The multiset of component sizes suffices to define the input class.

Suppose each such partition can be taken to a sphere with at most \(Ck\) tetrahedra, with \(C\) independent of \(L\). From fixed finite marks and a numerical root, suppose the output recovers a partition of the same sites which refines the input partition and has at most \(k-q\) components. For a given decoded refinement with \(b\) components, assign each component one of \(L\) colors. The number of compatible original partitions is at most \(L^b/L!\): all \(L\) colors must occur, so forgetting their distinct names groups assignments in orbits of size \(L!\). After allowing the exponentially many decorations and possible sizes,
\[
  \log\!\sum_{n\le Ck}S_n
     \ \ge\ q\log L - O\!\left(k+L\log(m+1)\right).
\]
Indeed Stirling's bounds give \(\log(k!/(m!)^L)\ge k\log L-O(L\log(m+1))\). Even disjoint retained same-color pairs are enough if their number \(q\) satisfies \(q\log L/k\to\infty\). For a positive fraction of retained pairs, \(L\) can grow arbitrarily slowly. A numerical order and a coarse refinement must both be decoded on the same sphere for this implication to apply. The cycle-edge incidences above establish them on the surface product.
