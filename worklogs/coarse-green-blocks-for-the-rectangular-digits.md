# Reading the rectangular insertion digits to within a rank block

Divide the \(m\) green ranks into \(B\) consecutive nonempty intervals of lengths \(n_1,\ldots,n_B\). Read red slots in decreasing column order. A sufficient record is the sequence of green interval indices at those slots. At each insertion count the preceding slots with strictly smaller interval index. This underestimates the [exact insertion digit](insertion-digits-from-one-meridian-class.md) by the number of preceding smaller ranks in its own interval. Summing over all insertions, the error counts a subset of the unordered pairs in each interval, so

\[
                      D\le\sum_b\binom{n_b}{2}.
\]

This worst-case bound is sharp even at a fixed interval word. Insert the ranks of every interval in increasing order to attain equality. Balanced intervals give \(D\le m\lceil m/B\rceil/2\). Exactly \(m!/\prod_b n_b!\) interval sequences occur. Thus at linear tetrahedron cost, with at most exponentially many charged readings, any unbounded number of balanced intervals suffices. A rank block may also be represented by a single shared hub. Two marked ordered cycles of lengths \(m\) and \(B\ge3\) with one marked cross edge from each chronological station to its interval hub give this record directly. Registering both cycles, their orientations and their origins, and the union of the chosen edges costs \(\exp(O(N))\) possibilities in an \(N\)-tetrahedron table. The edges have distinct chronological endpoints, so their individual names are recovered. Each balanced word lifts to \(\prod_b n_b!\) distinct original rectangular permutations by distributing ranks within the intervals.

There are actual sphere realizations of this weaker record. For interval indices \(b_1,\ldots,b_m\) the [successive-page construction](trees-in-successive-pages-of-a-sparse-circle-join.md) keeps both cycles and all cross edges in a sphere at cost

\[
       O\!\left(m+B+\sum_{t=1}^m\log(1+d_{\rm cyc}(b_t,b_{t+1}))\right),
       \qquad b_{m+1}=b_1.
\]

Its general cost for balanced words is \(O(m\log B)\). The same worklog gives a bounded-degree route encoding of linear length in its construction budget. Thus its currently proved accounting cannot supply a superexponential number of readable interval sequences at linear size.

## Price of literal green-bank gaps

In the [rightmost exchange tower](which-spoke-rows-survive-the-rightmost-star-exchanges.md), keep one ordinary bank side just past the green slot of rank \(q\), before the next green slot. Its angular sector is the released prefix precisely at exchanges of rank greater than \(q\), for the southeast prefix ending at the slot of the exchanged leaf. Consequently its exact number of prefix rows is \(m-q\), independently of the column permutation. This counts actual rows where the supported split and archive hypotheses hold. For gaps at \(q_b=n_1+\cdots+n_b\), the sum of the counts is

\[
                   W=\sum_{b<B}(m-q_b)=\sum_{b=1}^B(b-1)n_b.
\]

Paying those rows individually prevents this particular price from working even for highly unequal intervals. An interval sequence is uniquely described by the \(m\) nonnegative entries \(b_t-1\), of total \(W\). At fixed lengths the number of readings is at most \(\binom{m+W-1}{m-1}\le 2^{m+W}\). This is a restriction on the stated price. For adjacent gaps their full branch histories differ only on exchanges in the intervening interval. The sum of those Hamming differences is at most \(m\). Realizing that latter price geometrically requires control of the true angular sectors and their retained marks.

There is a related restriction on batching. If the word has \(T\) prescribed chronological groups and its interval indices within each group must be nondecreasing, the \(T\times B\) table of multiplicities determines the whole word. There are at most \(\binom{m+TB-1}{TB-1}\le2^{m+TB}\) such tables, even with variable group sizes. This accounts for the entropy lost when budgeting one incidence for every group and interval.

A sparse alternative keeps the exact endpoints of selected strands and individually pays their unrefunded prefix rows. Suppose \(r\) strands are retained and their paid row count is \(C\), including the previously identified prefix occurrence for each inverted pair of retained leaves. The induced permutation of their \(r\) green and red positions then has at most \(C\) inversions. Choosing their two index sets costs at most \(4^m\) possibilities, including a sum over \(r\). For fixed index sets there are at most \(\binom{C+r}{r}\) possible permutations, by their nonnegative inversion digits of total at most \(C\). Consequently all such partial endpoint records together give at most \(4^m 2^{C+m}\) possibilities, even when the choice of retained strands depends on the input. Using unprotected geometric information or refunding these pair rows would change this estimate's premises.
