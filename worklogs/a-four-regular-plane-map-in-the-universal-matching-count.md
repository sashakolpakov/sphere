# A four-regular plane map in the universal matching count

In the [free matching test](one-free-involution-in-the-flag-mother.md) the two fixed permutations may be required to have **all cycles of length four and eight**, respectively. The free matching interchanges the same two blocks as both fixed permutations. On one block the two fixed permutations agree everywhere. In the equivalent model one step before doubling, the fixed data are the dart reversal and vertex rotation of just one connected four-regular plane map.

## A reversible operation on coset permutations

Use left permutation products. For a permutation \(P\) of \(k\) names, let \(P_+,P_-\) act on the indicated copies of the names and fix the other copy. Let \(J\) swap the copies site by site. Starting with the three rows \((P,Q,R)\), set

\[
      A=P_+J,\qquad B=Q_+J,\qquad C=R_+(R^{-1})_-J .
\]

All three rows interchange the copies. The permutation \(C\) matches \(+i\) with \(-R^{-1}i\). The cycles of \(A,B\) are the old \(P,Q\) cycles with their lengths doubled. In particular the old row letters at \(+i\) and \(-i\) are the same for each of these two rows.

Put \(c(U)=\#\mathrm{cycles}(U)\). The products \(AB^{-1},AC^{-1},BC^{-1}\) preserve the two copies. Their restrictions in positive, negative order are

\[
       (P Q^{-1},1),\qquad (P R^{-1},R),\qquad (Q R^{-1},R).
\]

For each pair the new Euler sum \(c(U)+c(V)+c(UV^{-1})\) is the old sum plus \(k\). Pairwise transitivity is also preserved in both directions. The positive-sheet actions of \(A^2,B^2\) are \(P,Q\); those of \(A^2,AC\) generate \(\langle P,R\rangle\), and those of \(B^2,BC\) generate \(\langle Q,R\rangle\). Each pair interchanges the sheets. Conversely, the two copies of each orbit of the corresponding old pair are invariant.

In the matching group the equations on the pair through \(+i\) are exactly

\[
                a_{[i]_P}b_{[i]_Q}
                 = a_{[R^{-1}i]_P}b_{[R^{-1}i]_Q}.
\]

Introducing one letter per \(R\)-cycle identifies the original [three-row presentation](native-sphere-tables-from-three-set-partitions.md). Pin the two old letters at the reference site throughout. This preserves the full presented group. Cyclically reordering the old rows also preserves the group, since the three letters at the reference triangle all equal the identity and each positive triangular word can be rotated.

From a transitive output choose which sheet is positive. There are at most two choices: fixing the sign of one site and reversing signs along all three generators forces every sign. Pair \(+i\) with \(A(+i)=-i\) to identify the sheets. On the positive sheet \(A^2,B^2\) recover \(P,Q\), and \(A^{-1}C\) restricts to \(R^{-1}\). Thus the original chart up to simultaneous renaming has at most two readings.

## Uniform cycle lengths

Start with any free-matching chart, cyclically reorder it so the matching comes first, and double. The output has one row of uniform length four and one matching. Reorder it in the same way, putting the matching first and the uniform four-cycles second. These two permutations are the reversal and vertex rotation on the darts of a connected four-regular plane map by their pairwise test. The third row is a permutation with even cycles; it can be allowed to vary over all permutations because the three-row transfer applies to every passing triple.

Double this reordered chart again. At \(h=4n\) new sites the rows now have uniform cycle lengths four, eight and two. The two fixed rows agree on the entire positive sheet. Every chart in this last family is an imprimitive permutation action of \(C_4*C_8*C_2\).

More explicitly let \(E_h\) be the maximum matching count on any single fixed pair of these types at \(h\) sites. Require the three pairwise compatibility tests, the two pinned generators and the full group test from the free-matching theorem. One may require the common two blocks, agreement of the fixed generators on a whole block, and that the matching interchange the blocks. With the notation of that theorem, at \(n=12N\),

\[
       S_{N,V} \le 4^{4n}\,4n\,4^{2h} E_h,
                  \qquad E_h\le 48h S_{2h}.
\]

Indeed each original fixed pair has centralizer of order at most \(n\), and at most four old unmarked charts map to a new one. Up to relabelling there are at most \(4^{2h}\) connected compatible fixed pairs, since both rows can be put as noncrossing prefixes of the same named full cycle. The common bipartition is unique up to swapping the two classes by transitivity. Applying the free-matching theorem at each end gives the displayed estimates. Summing over the possible \(V\) costs only a polynomial. Any superexponential growth alternative for the unrestricted problem is therefore equivalent to the same alternative for \(E_h\).

## A cyclic group calculation on two fixed four-cycle rows

Here is a family in which the pinned product equations do not allow even the first three-known-occurrences deduction. On \(2m\) cells in cyclic numerical order, let \(P\) pair each even cell with its successor, and let \(Q\) pair each odd cell with its successor, including the pair across zero. Their union is a single polygon. Colour the cells blue or red, writing \(d_i=1\) for blue and zero for red. Let \(R^{-1}\) cycle the red cells in increasing order and the blue cells in decreasing order. Assume both colours occur and put

\[
                 u=\sum_{i=0}^{m-1}(d_{2i}-d_{2i+1}).
\]

If \(u\ne0\), both \(P\) and \(Q\) have a mixed pair. Both are compatible with \(R\). For example, in \(P R^{-1}\) multiply first by one mixed transposition of \(P\) to join the two colour cycles. Relative to the resulting full cycle, the other \(m-1\) transpositions are disjoint noncrossing chords. A same-colour pair uses consecutive positions of its colour and the chosen seam does not split it. The other mixed pairs join the two runs in opposite orders, since their endpoints are numerical neighbours in disjoint intervals and the second run is reversed. The cyclic version includes the pair across zero. Each remaining transposition therefore splits a cycle and \(c(P R^{-1})=m\). The calculation for \(Q\) is identical. The two colour cycles and the mixed pair prove connectivity. The fixed pair \(P,Q\) is compatible since its alternating polygon gives two cycles of \(P Q^{-1}\).

Double the chart above. Both fixed rows now consist entirely of four-cycles on \(4m\) sites. Suppose cell zero is red, take it as reference, and write \(a_i,b_i\) for the row letters at the \(P\)-pair starting with \(2i\) and the \(Q\)-pair ending with \(2i\), respectively. Every red product is the identity and every blue product is one common letter \(z\). Consequently

\[
          a_i b_i=z^{d_{2i}},\qquad a_i b_{i+1}=z^{d_{2i+1}}.
\]

Eliminating in cyclic order gives \(b_{i+1}=b_i z^{d_{2i+1}-d_{2i}}\). Starting at \(a_0=b_0=1\), the only resulting relation is \(z^u=1\); conversely the displayed formulas recover all letters over that cyclic group. In particular \(|u|=1\) kills the full group.

Require \(d_0=0\), \(d_1=d_{2m-1}=1\) and \(u=1\). Both neighbours of the reference cell now have the other colour. No initial matching equation can have three known occurrences and a fourth unknown one. A repeated pinned \(a_0\) would have to compare the two cells \(0,1\) of its pair; a repeated pinned \(b_0\) would have to compare \(2m-1,0\). Both comparisons are excluded. All equations involving four distinct letters start with at most two pinned letters. The number of these matchings at the fixed labelled pair is

\[
          \sum_t \binom{m-1}{t+3}\binom{m-2}{t}
                  = \binom{2m-3}{m+1}.
\]

The matching recovers the two colour classes, and the reference distinguishes them. The centralizer of the fixed rows has order at most \(4m\). The count thus remains exponential after forgetting labels; it does not supply an unbounded logarithmic rate.

[Permutation and presentation checks](verify_four_regular_matching_double.py)
