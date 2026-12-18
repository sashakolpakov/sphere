# Retaining cyclic conjugation rows while anchoring their controls

In the [positive Nielsen mother](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md), there is a repair that keeps all old return orders, including the indices used in a discarded equation. Its cost is two sites per equation. It gives a chord test for using the repair on a propagating cycle with arbitrary remote conjugators.

Write \(t,v\) for the row and letter permutations on \(m\) sites, each having \(q\) cycles. Write \(C=t^{-1}vtv^{-1}\). To replace one row by the condition \(x=1\), introduce a private letter \(z\) at any chosen gap of that old row; also add a one-letter row \(x\) at any chosen gap of the old \(x\)-cycle. The private letter occurs exactly once. Eliminating it deletes precisely the chosen old equation; all other old equations survive and \(x=1\) holds. Distinct old rows may be replaced simultaneously. If several replacements force the same letter to be one, the statement about presentations still holds, although the resulting abelian relation matrix will be singular in a balanced trivial example.

All of the old positions retain their two cyclic orders under first return. When neither bank originally has fixed points, the new private sites are precisely the fixed points of \(v'\), and the new singleton sites precisely the fixed points of \(t'\). Thus the augmented table determines the entire old pair, including the cyclic record even of every replaced row, by deleting these sites in both banks. For \(k\) repairs one has \(m'=m+2k,\ q'=q+k\), so the required commutator cycle count \(m+2-2q\) is unchanged. Every new site belongs to a cycle incident to an old site, preserving connectedness.

## The exact switch at a chosen gap

Let a private site \(s\) be inserted immediately after old site \(i\) in \(t\), with \(v(s)=s\). Separately, let a singleton site \(a\) be inserted immediately after \(j\) in \(v\), with \(t(a)=a\). For either operation extend the old permutations by the identity on fresh sites. The individual new commutators are
\[
 \begin{aligned}
    C_s&=C(s,C^{-1}i)(s,vi),\\
    C_a&=C(a,vt^{-1}j)(a,vj).
 \end{aligned}
\]
The first identity follows by putting \(t'=t(s,i)\), the second by putting \(v'=v(a,j)\). For distinct old endpoints \(b,c\), first return of \(C(e,b)(e,c)\) on the old set is \(C(b,c)\); the new point \(e\) belongs to a cycle meeting the old set. If \(b=c\), the new site is fixed and the old circuits stay intact. Consequently each insertion increases the cycle count by one when its endpoints are in the same old \(C\)-cycle, and decreases it by one otherwise. One can always apply these tests successively on the current table.

There is also a simultaneous sufficient test using only the original \(C\). For each chosen row gap take the chord \(\{C^{-1}i,vi\}\), and for each chosen singleton gap take \(\{vt^{-1}j,vj\}\). Suppose their old endpoints are disjoint between different insertions. If each chord lies within one \(C\)-cycle and the chords in each such cycle are noncrossing, then all \(2k\) insertions increase the count, giving \(c(C')=c(C)+2k\). Indeed, in the product for the new commutator the four groups of factors, after moving \(C\) to the left, are the private first ends, singleton first ends, private second ends, and singleton second ends. Distinct old endpoints allow the factors of different insertions to commute. After suppressing the fresh sites one is left with the disjoint old transpositions. Every noncrossing chord splits a cycle regardless of their application order. A chord with coincident ends contributes its own fixed site.

## A cyclic normal-generation certificate

Fix any permutation \(P\) on \(d\) indices. Take letters \(x_j,y_j\), the inverse-pair rows \(x_jy_j\), and one propagation row per index imposing
\[
          x_{Pi}=W_i^{-1}x_i^{\epsilon_i}W_i,\qquad
                  \epsilon_i\in\{1,-1\}.
\]
Spell it as a positive cyclic word using the inverse pairs. Each \(W_i\) may visit any sequence of controls, with signs and repetitions. Select at least one propagation row from every cycle of \(P\), applying the repair to each selected \(i\) with singleton at \(x_{Pi}\) or \(y_{Pi}\). Then the **full nonabelian group is trivial**, for all choices of the words and all placements of the new sites. After eliminating the private letters and the inverse pairs, the surviving arrows break each \(P\)-cycle into directed paths whose initial values are one. Conjugation and inversion preserve one. Following the paths kills all old generators and then all fresh letters.

When the old table is connected and the number of selected rows is
\[
                 k=\frac{m+2-2q-c(C)}2,
\]
the simultaneous chord test above suffices to produce a flag sphere with \(30(m+2k)\) tetrahedra. This is an actual transfer for every input satisfying the test. It leaves the remote addresses in \(W_i\) readable by first return even at the selected indices. To obtain a superexponential lower bound this way one still needs a sufficiently large stock of old pairs admitting the indicated chords, or comparable placements passing the exact successive tests.

## Ramification check for a uniform cyclic block

A separate arithmetic restriction applies before any exceptional rows are anchored. Suppose a fixed connected base pair of size \(m_0\) has \(q_0\) cycles in each bank and \(c_0=m_0+2-2q_0\) commutator circuits. Lift it using sheet permutations from a group \(L\), with trivial return on every row and letter, so that in degree \(d\) the two banks have \(dq_0\) cycles. Let \(b_j\in L\) be the ordered product of sheet transports along the \(j\)-th base commutator circuit. A connected lifted pair has
\[
        c(C_d)=\sum_j c(b_j),\qquad
        \dim H_1(\text{positive presentation};\mathbb Q)
            \ \ge\ d-1-\tfrac12\sum_j(d-c(b_j)).
\]
Here the second inequality follows by applying the [permutation incidence-rank bound](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md#an-incidence-rank-bound-purely-from-permutation-matrices) to the lift and subtracting its incidence rank from \(dq_0\). In particular, if triviality is asserted uniformly over all connected finite actions, each connected regular action from a finite quotient \(G\) must satisfy
\[
       \sum_j \left(1-\frac1{\operatorname{ord}_G b_j}\right)
                       \ \ge\ 2-\frac2{|G|}.
\]
For example two inverse meridian words and otherwise identities violate the inequality in any such quotient in which the meridian has order strictly less than \(|G|\). A proof of triviality that uses a specific full cycle, such as the path certificate above, has different hypotheses and need not pass this uniform test.
