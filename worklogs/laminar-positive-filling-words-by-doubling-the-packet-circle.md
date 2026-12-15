# Two chains of positive filling words on a doubled circle

Let \(K\) be the numerical \(n\)-cycle, and write \(A\le B\) when \(A\) lies on a shortest transposition path from the identity to \(B\). Suppose two chains in \([1,K]\) each have at most \(r\ge1\) elements. Their lengths and the permutations inside them can differ. Let \(T\) be any permutation on the same numbered set. Form a presentation on letters \(y_i\) with one cyclic positive word for each cycle of \(PT\), for \(P=1,K\) and for each member of either chain.

**If this presentation is trivial, there is a triangulation of \(S^3\) retaining \(T\) of size at most \(Cnr\) for an absolute constant \(C\).** In fact the construction before capping has exactly the prescribed fundamental group. It uses one [native four-system row](four-independent-face-systems-on-doubled-partner-words.md), at increased degree. No shared material between different heights of the circle is assumed.

## Folding the ends of an interval

Replace each slot \(i\) by \(e_i,o_i\), in that order. Thus the new full cycle \(K'\) sends \(e_i\) to \(o_i\) and \(o_i\) to \(e_{Ki}\). Define

\[
  T'(e_i)=o_{Ti},\quad T'(o_j)=e_{T^{-1}j},\qquad
  L(B,A)(e_i)=o_{B^{-1}i},\quad L(B,A)(o_j)=e_{Aj}.
\]

The new permutation \(T'\) is an involution. Its positive cycle relations eliminate \(x_{o_{Ti}}=x_{e_i}^{-1}\). Write \(y_i=x_{e_i}\). Both shores are preserved by \(L(B,A)T'\). The even shore reads \(AT\). On the odd shore, labeling \(o_{Ti}\) by \(i\), it reads \(T^{-1}B^{-1}=(BT)^{-1}\). Since each odd letter is \(y_i^{-1}\), the odd cycles give inverses of precisely the words of \(BT\), up to cyclic rotation. Taking \(L(1,K)=K'\) gives the two original endpoint families \(T,KT\). These observations are Tietze eliminations, so they preserve the whole presentation.

For permutations on \(q\) sites use \(|P|=q-c(P)\) and \(d(P,Q)=|P^{-1}Q|\), where \(c\) counts cycles including fixed points. Counting first returns gives

\[
   c(L(B,A))=c(AB^{-1}),\qquad
   c(L(B,A)^{-1}K')=c(B)+c(A^{-1}K).
\]

Thus \(L(B,A)\le K'\) exactly when \(1\le B\le A\le K\), by the triangle equality from \(1\) to \(K\). For each such interval, \(|L(B,A)|=n+|A|-|B|\). Moreover the product comparing two lifts preserves the shores and

\[
 d(L(B,A),L(C,D))=d(B,C)+d(A,D).
\]

For two admissible intervals the rank difference between the second lift and the first is \((|B|-|C|)+(|D|-|A|)\). Each term is bounded by its respective distance in the last formula. Consequently the first lift precedes the second precisely when \(C\le B\le A\le D\).

## Iteration and reading

Pad both input chains by repeating endpoint or chain elements to length \(2^s\), where \(s=\lceil\log_2 r\rceil\). For a chain \(P_1\le\dots\le P_{2k}\) create the \(k\) lifts

\[
  L(P_k,P_{k+1}),\ L(P_{k-1},P_{k+2}),\ \dots,\ L(P_1,P_{2k}).
\]

They form a chain in \([1,K']\), by the interval-containment test just proved. A cycle-word family for every lifted element supplies the two indicated previous families. Fold *both* chains on the same doubled circle and use the same \(T'\). After \(s\) doublings there is just one multiplier for each chain. They independently pass the native noncrossing test on the circle of \(2^sn<2nr\) sites. The original four-system construction on that circle has an absolute linear cost and caps its sphere boundaries at linear additional cost when the presentation is trivial.

The native decoder retains the final numbered permutation. With \(n,s\) fixed for the stock and its numerical origin chosen, recover the preceding permutation from \(T'(e_i)=o_{Ti}\) and iterate. There is no choice of a different origin for each intermediate circle: numbered positions \(2i,2i+1\) at every stage determine the preceding numbering. The palette and the unmarking allowance are those of the original native row. The proof prices a chain of \(m\) cuts on a circle of \(O(m)\) sites at \(O(m^2)\). The [factorial family with a fixed prefix sweep](factorial-partner-orders-killed-by-one-prefix-sweep.md) needs a different estimate to save the logarithmic factor.

The [finite verifier](verify_laminar_positive_folding.py) checks the equivalence with interval containment, the order on every pair of lifted intervals, and the cyclic signed words for every \(T\) in each degree through five.
