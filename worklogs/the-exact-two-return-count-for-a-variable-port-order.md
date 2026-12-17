# The exact two-return count for a variable port order

Let \(a,b\) be the two first returns on a named set of \(q\ge1\) ports. Orient each return so the planar completion condition for a cyclic order \(e\) is
\[
                 C(a)+C(a^{-1}e)=q+1,
                  \qquad C(b)+C(b^{-1}e)=q+1 .
\]
Here \(C\) counts cycles, including fixed points. If an input convention puts a return on the opposite shore, invert that return before applying the formula. Write \(N(a,b)\) for the number of full cyclic orders meeting both equations, \(Z(a,b)\) for the simultaneous centralizer, and \(\mathcal P_q\) for noncrossing partitions of \(1,\ldots,q\) written as permutations with each block in increasing cyclic order. Then exactly
\[
 \frac{N(a,b)}{|Z(a,b)|}=
    \frac1q\#\{(u,v)\in\mathcal P_q^2 : (u,v)\simeq(a,b)\} .                 \tag{1}
\]
Isomorphism here means simultaneous conjugacy. In particular the sum of (1) over all simultaneous types is \(\mathrm{Cat}_q^2/q\). At cycle counts \(i,j\) it is \(\operatorname{Nar}(q,i)\operatorname{Nar}(q,j)/q\), with \(\operatorname{Nar}(q,i)=\binom qi\binom q{i-1}/q\). These are exact weighted sums, including disconnected types and their automorphisms.

To prove (1), send a named order \(e\) to the standard cycle by a bijection. The Euler equalities say precisely that the two transported permutations are the oriented cycles of two noncrossing partitions. Indeed their cycles can be drawn as disjoint polygons inside a disk with boundary order \(e\) exactly under the displayed planar equality. Every admissible order has \(q\) choices of the bijection. Conversely a permissible ordered pair in the standard coordinates has \(|Z(a,b)|\) bijections from the given pair, and the inverse image of the standard cycle gives the admissible order. Double counting gives (1). If the pair acts transitively then \(|Z(a,b)|\le q\), since the image of one point determines an equivariant bijection. Its named order count is therefore at most \(\mathrm{Cat}_q^2\).

## Decoding an adaptive order on the main component

Suppose a connected component of the old joint returns carries a based chart identifying the numerical names of the registered arms. Its based isomorphism type is known at the given input size. The cyclic completion on the reference edge may now be chosen separately for each input. From a single retained pole link mark the reference edge and its orientation. Suppress any inserted marked corners to read the old cyclic order along it. Mark the subsequence belonging to the main component and the position of its base port. In that induced cyclic order store the noncrossing partitions of the two old returns on the component. Restricting to a union of cycles removes polygons from either disk and preserves the property used in (1). The marked subsequence costs at most one bit per old port. The two partitions cost at most \(\log_2(\mathrm{Cat}_q^2)\le 4q\) bits, in addition to the root position. The two permutations can now be read at the actual ports. Starting at the root, propagate using these permutations and their inverses to identify every port of the based reference component. No ordering of the other components is needed.

In the [private height register](inversion-fibres-of-the-private-height-register.md), the two numbered slots are recovered from base flag zero on the main component. That component has a based identification on the reference and permuted inputs, including the full numerical loop. The total number of old ports is linear in the input size. Thus the [sphere transfer for raw comparisons](sphere-transfer-for-comparisons-of-two-raw-height-letters.md) still costs \(\exp(O(k))\) in markings when the entire common reference-edge rotation is chosen adaptively. It suffices to find some simultaneous valid completion for each retained matching. The two marked rosters must still lie on the specified based component with the stated identification. Formula (1) counts a single full port order. The conjugator in the [unrestricted inverse slice](the-inverse-conjugate-slice-contains-every-sphere.md) can exchange many disjoint pairs of triples, so (1) alone supplies no bound on those exchanges.
