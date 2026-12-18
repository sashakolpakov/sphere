# Counting individual interval comparisons from the target matching

Use the two-half registration with a permutation \(g\) of equal-length intervals and zero internal shift. After the old endpoint returns, the positive sites of source interval \(i\) have a common letter \(Y_i\), and their matched sites in its target interval have letter \(Y_i^{-1}\). Knowing where one interval goes determines every one of its site images under the matching \(\pi\). Let \(k\) denote the total number of sites. [Endpoint calculation including the zero seam](the-old-endpoint-rows-as-a-single-permutation-commutator.md)

### Reading a two-state return on both shores

Use the signed splice with \(Q=T\pi\), where \(T\) is the forward site clock. Its cuts form a partial noncrossing matching, with a specified orientation on each edge. Write a cut as \((r,l_r)\) and put \(\phi(r)=T l_r\). The new return from \(N_r\) reads precisely \(A_r^{-1}A_{\phi(r)}\) in two states if the cut at \(\pi r\) is present and \(\phi(\pi r)=Q\phi(r)\). Thus its actual mate cut has endpoints

\[
                  (\pi r,l_{\pi r})=(\pi r,\pi\phi(r)).
\]

In particular, if \(r,\phi(r)\) are in the source shore, the two endpoints of this second cut lie at the matched target slots of the two letters identified by the return. This is exact even at the last site of an interval. [Mixed successor and arbitrary nested cuts](switching-signed-returns-across-numerical-schreier-intervals.md)

**Counting direct comparisons.** Choose any set of these two-state returns with both letters on the source shore. Form a graph on the \(b\) source intervals by joining the two intervals in each chosen comparison. If this graph has \(c\) components, the number of registrations admitting these comparisons with that component count is at most \(C^k c!\).

Encode the source and target cut diagrams, their orientations, and which source cuts give the chosen comparisons. Endpoints adjacent to a shore boundary can be encoded in the full site circle. This data costs at most \(C^k\) possibilities because each diagram is a partial noncrossing matching. The source graph and the two offsets used by each of its edges now follow from \(r,\phi(r)\). Once the target interval of one incident vertex is known, the slot at its end of the target chord is known. Following that chord identifies the target interval of the other vertex. Starting at one chosen root per component recovers the whole registration. There are at most \((b)_c=\binom bc c!\) ways to assign distinct target intervals to those roots. This proves the bound even if several diagrams witness the same registration.

### The stock with a matching on interval boundaries

Let \(t\) be the forward source interval clock and \(D\) the target interval clock in source names. Use the additional distinguished zero interval when present. In the endpoint calculation the permutation on interval boundaries is \(U=tD\). Indeed \(D\) follows the reverse target order transported by \(g\), and the forward source step follows it. The corresponding boundary letters are \(V_i=Y_{t^{-1}i}^{-1}Y_i\). Interior singleton rows have already identified the letters within each ordinary interval. Consider the stock with \(U\) an involution. Its old nontrivial boundary cycles pair the corresponding \(V\)'s.

Suppose individual two-state comparisons on the source shore certify \(V_i=1\) at one or both ends of some \(U\)-transpositions. If \(s\) transpositions have no such witness, the number of registrations is at most

\[
                 C^k(2s-1)!!\ \le\ (2C)^k s! .
\]

Encode the target cut diagram in target order and, for each witnessed pair, select one mate cut. Mark the end at interval \(i\). The other end lies in \(t^{-1}i\), since the direct comparison used the two adjoining source letters. The identity \(t^{-1}i=D(Ui)\) means that going back one target interval recovers \(Ui\). This gives all witnessed pairs in target coordinates. Mark the remaining moved points at exponential cost and pair them in at most \((2s-1)!!\) ways. Every other point is fixed. If the zero interval is handled separately it costs at most polynomially many choices to mark its position and its possible mate. The source clock is now \(t=UD^{-1}\). Choosing an origin for this cycle recovers the numerical interval names, and the target order specifies \(g\) up to at most a cyclic choice of origin. The estimate covers unbounded nesting depth and arbitrary packet pairings. Additional relations supplied by longer mixed cycles or independent word systems can affect the final quotient beyond this count.

For the short direct condition \(U(i+1)=U(i-1)-1\), there is also a test using no cut data. Set \(v=tU\). The condition says \(tUt(i)=Ut^{-1}(i)\), or \(vt(i)=v^{-1}(i)\). Since \(t=vU\), it is equivalent to \(U(i)=v^{-3}(i)\). Testing at either endpoint therefore selects pairs at distance three in the cyclic orders of \(v\), allowing either orientation. Those pairs have an exponential description from the abstract cycles and the chosen endpoints, the remaining \(s\) pairs again cost at most \((2s-1)!!\), and the original clock is recovered as \(vU\).
