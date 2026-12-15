# Exact count of single-generator insertions in a six-word action

Let a transitive triple of permutations \(x,y,z\) on \(n\) letters give a named action of the free kernel of the mother group. Write \(G\) for its point stabilizer modulo the first returns of \(x,y,z,xy^{-1},xz^{-1},yz^{-1}\). Words here act from left to right. The established criterion identifies \(G=1\) with a sphere, assigns \(2n\) tetrahedra to the action and bounds the number of named actions per unoriented triangulation by 48. This last bound uses transitivity, which suffices to propagate the colours. [Mother-group dictionary](a-single-imprimitive-target-for-sphere-triangulations.md#counting-on-one-block-with-six-words)

Choose a set \(I\) of sources of \(y\)-arrows. Subdivide the arrow from each \(i\in I\) by a fresh letter \(t_i\). Extend \(x\) to fix all fresh letters. On those letters prescribe \(z^{-1}(t_i)=t_{S(i)}\) for an arbitrary permutation \(S\) of \(I\). All original \(z\)-arrows are retained. The extension is transitive. It adds exactly \(|I|\) letters. Conversely, a union of whole \(z\)-cycles consisting of \(x\)-fixed letters can be removed this way if each removed letter has old predecessor and old successor in \(y\).

Let \(F\) be the first return to \(I\) under the old \(yz^{-1}\) permutation, omitting old orbits disjoint from \(I\). Products of permutations of \(I\) in the following cycle formulas are ordinary function composition. Write \(c(P)\) for the number of cycles of \(P\).

**Theorem.** The extended action passes the six-word test exactly when the old action passes and both of the following conditions hold.

1. \(S\) preserves each cycle \(D\) of \(F\) setwise.
2. On each such cycle, with \(k=|D|\), one has \(c(S|_D)+c((S\circ F)|_D)=k+1\).

When the two conditions hold the extended stabilizer quotient is isomorphic to \(G\), for any old action. When either fails the extended quotient has a homomorphism onto \(\mathbb Z\). The new permutation thus admits exactly \(\prod_D \mathrm{Cat}(|D|)\) choices for any specified set of marked old arrows over a successful action.

## The presentation after substitution

Work with the directed Schreier graph, imposing each return as a closed path. Keep the old \(yz^{-1}\) returns disjoint from the marks. Temporarily leave the other \(yz^{-1}\) returns open. Collapse a spanning tree of the old graph to a vertex \(o\), writing \(H\) for this old partial presentation.

A subdivided \(y\)-arrow is the product of its two new halves. Use the old arrow and its first half as generators. The \(x\)-loops at the new letters are individually trivial. The new \(y\) and \(xy^{-1}\) returns therefore give exactly the old relations for those families. The new \(z\)-cycles contribute one vertex \(v_B\) for each cycle \(B\) of \(S\) after their transports have been contracted. The extra \(xz^{-1}\) returns there repeat the \(z\) relations. This leaves one arrow \(a_i:o\to v_{[i]_S}\) per mark, given by the first half of the original subdivision and the chosen tree transports.

Let \(w_i\) be the old \(yz^{-1}\) path from \(i\) up to its next mark \(F(i)\), read in \(H\). From \(t_i\) the new return first travels the second half of the old \(y\)-arrow and continues along the old circuit until it enters the first half at \(F(i)\). It then takes its new \(z^{-1}\) step. The successive index is \(S(F(i))\) and the word for this segment is
\[
                  a_i^{-1} w_i a_{F(i)}.
\]
There is one relator per cycle of \(S\circ F\), multiplying these segments in order. This calculation retains the old noncommuting paths.

## Necessity and the integral obstruction

Quotient further by killing \(H\). The graph now has one old vertex \(o\) and the clock vertices. Temporarily split \(o\) into one vertex per \(F\)-cycle and attach \(a_i\) at the vertex indexed by \([i]_F\). All displayed relators still close before identifying these split vertices, since \(i,F(i)\) belong to the same cycle. The split graph has \(h\) components, the joint orbits of \(F,S\). Identifying its \(f=c(F)\) split vertices creates a free factor of rank \(f-h\). For example, one can impose the identifications by joining the split vertices to a new vertex by \(f\) edges, then contracting these edges. Relative to the old components, precisely \(f-h\) of the new edges close independent cycles and none occurs in an old relator. In particular mixing different \(F\)-cycles gives a map onto \(\mathbb Z\).

Otherwise fix one \(F\)-cycle of length \(k\). Its graph has \(k\) edges, \(s+1\) vertices and cycle rank \(k-s\), where \(s=c(S|_D)\). The \(d=c((S\circ F)|_D)\) relators use every arrow twice with opposite signs. Their exponent vectors have rank exactly \(d-1\). Indeed the row matrix is the signed incidence matrix on the \(d\) relators, with the column for \(a_j\) joining the relator containing \(j\) to the relator containing \(F^{-1}(j)\). That graph is connected because the successive powers of \(F\) visit all the indices. The abelianization consequently has free rank \(k+1-s-d\). The cycle identity in the theorem is necessary.

## Sufficiency with the old words retained

On one \(F\)-cycle choose a starting mark and substitute \(a_i=p_i^{-1} b_i\), with \(p_i\in H\). Start at \(p_i=1\) and use \(p_{F(i)}=p_i w_i\) up to the final step. This makes all intervening coefficients in the return segments the identity except the coefficient at the last mark. Its value \(W\) is precisely the original return word around this old circuit.

Normalize one \(b_i\) per clock vertex as a tree edge. In the graph on the \(d\) relators, the remaining edges connect all vertices. Otherwise a nonempty proper cut in that graph would give a nonzero signed sum of relator boundaries supported on the normalized tree. Such a sum is an integral circulation in the original graph, and a tree supports only the zero circulation. Under \(s+d=k+1\) the remaining edges number \(d-1\), so they form a tree. Root it at the relator containing \(W\). Each other leaf relator eliminates its single remaining edge, with exponent \(+1\) or \(-1\). After peeling all leaves the root gives exactly \(W=1\). This replaces the new equations by the old one for each \(F\)-cycle independently, proving the claimed isomorphism.

On a cycle of length \(k\), the equality \(s+d=k+1\) characterizes permutations on a shortest transposition path between the identity and the inverse cyclic order. These are the noncrossing partitions of the cycle with their prescribed block orientations and there are \(\mathrm{Cat}(k)\). [Minimal factorization count used in the repo](sphere-lifts-of-a-star-with-one-ramified-return.md#the-remaining-group)

## Counts after forgetting labels

If the old \(yz^{-1}\) orbits have lengths \(\ell_1,\ldots,\ell_b\), the number of choices with exactly \(k\) new letters over a *fixed labelled* successful action is
\[
 L_k=[u^k]\prod_{j=1}^{b}\left(
       \sum_{h=0}^{\ell_j}\binom{\ell_j}{h}\mathrm{Cat}(h)u^h\right).
\]
Here \(\mathrm{Cat}(0)=1\). If \(x\) fixes \(a\) old letters, an unlabelled output has at most \(\binom{a+k}{k}\) candidate sets of fresh letters. Having chosen that set, first return recovers the old triple, each chosen source is the old predecessor of its fresh letter, and \(z^{-1}\) recovers \(S\). The automorphism group of the old transitive named action acts freely on its letters and has order at most \(n\). Thus
\[
           S_{2(n+k)}\ \ge\ \frac{L_k}{48n\binom{a+k}{k}}
\]
from this one parent. For \(x=z=(1\,2\ldots n)\), \(y=1\), \(n\ge2\), the old relations kill \(y\), identify the \(x,z\) arrows and kill the remaining single cycle. Here \(a=0\) and \(L_k=\binom nk\mathrm{Cat}(k)\). For \(k=o(n)\) the site choices alone contribute \(k\log(n/k)+O(k)\) to the logarithm. The parent costs \(2n\) tetrahedra. The formula counts one enrichment and gives no multiplicative independence across successive enrichments.

The independent checker builds boundary vectors from the six lifted words on the full Schreier graph. It verifies equality of nullities over \(\mathbb F_2\) in all 2,080 compatible cases and positive nullity in all 859 incompatible cases for transitive old triples on up to three letters, using every nonempty subset and every clock permutation. It also checks the single-orbit count through seven marks. The nonabelian assertion follows from the elimination proof above. [Verification script](verify_clock_cycle_substitution.py)
