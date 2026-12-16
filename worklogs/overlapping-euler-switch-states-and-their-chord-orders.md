# Overlapping Euler switch states and their chord orders

Three additional switch states can kill chord systems of arbitrarily large chromatic number in the native four-state construction. For all its globally or component-wise compatible quadruples containing an Euler state, however, the number of successful transporter diagrams on \(2n+1\) rooted circle sites is \(\exp(O(n))\). The binary homology test in this class is sufficient for full nonabelian normal generation. [Four-state realization and component exchanges](four-compatible-binary-states-in-one-imprimitive-action.md) · [Euler chord basis and binary test](four-euler-switch-states-on-an-alternating-path.md)

## Two noncrossing states are forced

Measure switches from the Euler state, so it is the zero state. Bits may have been complemented at individual vertices to do this, preserving the unordered two-against-two patterns. Name the three other supports \(S_1,S_2,S_3\). Under the global compatibility condition a two-against-two partition is absent. Name \(S_1,S_2\) as the pair on the side opposite the Euler state in that partition. Then \(S_1\cap S_2\subseteq S_3\).

Write \(V_X\) for the binary coordinate space on \(X\), \(A\) for the alternating chord matrix and \(K_i=\operatorname{rad}(A|_{V_{S_i}})\), extended by zero. A successful table must satisfy \(K_1+K_2+K_3=V\). It follows that all chords occur in the union and every triple member crosses no chord, since its unit coordinate pairs trivially with all three radicals. Set these isolated coordinates aside. Now \(S_1,S_2\) are disjoint; discarding those zero rows preserves the span condition.

Let \(D=S_1\cap S_3\), \(F=S_2\cap S_3\). The full span implies
\[
 V_{S_3}=K_3+(K_1\cap V_D)+(K_2\cap V_F).
\]
Indeed any decomposition of a vector supported in \(S_3\) must have its first two summands vanish separately outside \(S_3\), by their disjoint supports. Pass to the nondegenerate alternating space \(V_{S_3}/K_3\). The images of the last two summands are isotropic and together span it. Each is therefore Lagrangian, of half the total dimension. Every vector of \(V_D\) is orthogonal to the first image and hence maps into that Lagrangian. In particular \(A|_{V_D}=0\). Likewise \(A|_{V_F}=0\). Every vector of \(V_{S_1}\) differs from an element of \(K_1\) by a vector in \(V_D\), by projecting a full-span decomposition to \(S_1\setminus S_3\). Thus \(A|_{V_{S_1}}=0\); the same proof gives \(A|_{V_{S_2}}=0\). Restoring any isolated chords preserves these conclusions. Both supports are noncrossing in the original Euler order.

Under the component-wise compatibility test, choose a pair decomposition and the corresponding exchanges on joint dart components. The pair containing the Euler state has just one component because that state is a full cycle. Its exchange is therefore a global swap. The adjusted four states still include the same Euler state and their circuit families collectively are unchanged. They satisfy the global bit condition, so the proof applies equally to their adjusted supports.

## Exact test and count after killing the first two states

The boundary words for each noncrossing state kill all its chord letters by successively eliminating leaves of the disk-region tree. Put \(W\) equal to the chords outside \(S_1\cup S_2\), all belonging to \(S_3\), and \(H=S_3\setminus W\). After killing the first two families, the remaining words are exactly the \(S_3\)-boundary circuits with only the letters of \(W\) retained. Each edge \(w\in W\) has one occurrence on each of its two band sides. Build a graph with one vertex per boundary circuit and one edge per \(w\), allowing loops. Its binary incidence rows are precisely these exponent sums. The rows span the whole \(W\)-space exactly when the edge graph is a forest, including isolated vertices. In that case each leaf word contains only its single incident letter to exponent \(1\) or \(-1\). Successively killing these letters gives the trivial group over the integers and nonabelianly. This proves sufficiency as well as necessity.

One can recover the possible \(W\)'s directly from \(H\). Remove the bands of \(W\) from the one-disk ribbon diagram on \(S_3\). Deleting an edge of the dual forest merges two distinct boundary circuits. It contracts that forest edge for all subsequent deletions, so every step merges two distinct circuits. Reversing these operations, each band of \(W\) splits one current circuit. A pair of endpoints on distinct boundary circuits of \(H\) could never become joined after splitting only. Within any initial circuit, two alternating pairs could not both split circuits: the first separates the second pair. Thus \(W\) is a noncrossing matching on each boundary order after smoothing just \(H\). Conversely such matchings can be inserted by innermost pairs, splitting a circuit at every insertion, and their dual edges form a forest.

To count, specify the set-membership bits of every chord endpoint along the rooted Euler circle. Each of \(S_1,S_2\) is a noncrossing matching on its own specified endpoint set and hence has at most \(4^{|S_i|}\) choices. A chord in both sets is already specified and cannot increase this upper bound. The marks identify which of these helpers belong to \(H\). Smoothing their known pairs gives explicit cyclic boundary orders on all remaining endpoints. The product of the Catalan bounds for \(W\) on those separate circuits is at most \(4^{|W|}\). Unswitched endpoints belonging to a killed chord outside \(H\) merely subdivide the circuit. All counters cost \(\exp(O(n))\) in total. The states before any allowed component exchanges could also be recorded by one bit per joint component, at most exponentially many choices. A different initial convention for unswapped transitions costs one bit per paired site. This proof covers even arbitrarily many auxiliary chords provided their number is charged in the size.

## An unbounded crossing clique in valid native spheres

Use the following cyclic list on \(6k+1\) sites, rooted at \(z\):
\[
 z,\ r_k,\ldots,r_1,\quad (d_i,f_i,w_i,e_i)_{i=1}^k,\quad y_1,\ldots,y_k .
\]
Let \(a\) fix \(z\) and pair \(D_i=(d_i,e_i)\), \(F_i=(r_i,f_i)\), \(W_i=(w_i,y_i)\). Let \(\pi\) advance around the list. The two matchings \(a\) and \(s=\pi^{-1}a\pi\) form the required alternating path. Starting with \(s\) at \(z\), the path visits
\[
 z,\ d_k,e_k,\ f_1,r_1,w_1,y_1,\quad
 (f_i,r_i,d_{i-1},e_{i-1},w_i,y_i)_{i=2}^k .
\]
Each successive \(s\)-step takes the successor of the starting site, applies its \(a\)-mate and then takes the predecessor. This verifies the list, including its final \(s\)-fixed endpoint \(y_k\). Thus all sites occur and the transporter meets the actual incidence condition. All \(k\) of its \(W_i\)'s cross one another.

Take the four states to be the Euler state, \(D\), \(F\), and \(D\cup F\cup W\). The \(D_i\) are disjoint short intervals and the \(F_i\) nest. The helpers are globally compatible. In the binary interlacement matrix
\[
 A_{DF}=A_{DW}=I,\qquad A_{DD}=A_{FF}=0 .
\]
The matrix \(M=A_{WF}\) has \(M_{ij}=1\) precisely when \(j>i\): the local \(F_i\)-endpoint is before \(w_i\). Thus \(A_{WW}=M+M^\top\). The \(D,F\) principal block is its own inverse, and its Schur complement on \(W\) is zero. For every prescribed \(W\)-coordinate vector there is accordingly a vector of the full radical with those coordinates. Together with the \(D,F\) radicals this gives the full span. The forest argument above proves nonabelian triviality, so the native table is a sphere on exactly \(24(6k+1)\) tetrahedra. The chromatic number is at least \(k\), even though all the \(W\)'s become noncrossing when read after the helper switches. This separates the three-colour hypothesis from the actual overlapping-state criterion without evading the counting bound.

The direct verifier follows the shifted matching, reads the signed chord words and eliminates all three sets of letters. It checks the actual four native state families on clique sizes 1, 2, 4, 9 and 19. [Native and chord checks](verify_overlapping_euler_switch_states.py)
