# One endpoint transposition closes the alternating-guard presentation

There is a six-word construction for **every** cyclic order of \(n\) variable pairs. One extra pair of names uses exactly one transposition on each of the two paths. Its two returns force the remaining generator to be trivial. After the indicated occurrence deletions the size is \(O(n)+2I\) columns, where \(I\) has an exact insertion-code distribution. The physical construction costs ten tetrahedra per column. [Native permutation construction](realizing-selected-permutation-cycles-in-the-six-word-action.md)

## The two clocks and the local paths

Use variable labels \(j=1,\ldots,n\), ordinary guard labels \(-1,\ldots,-(n-1)\), and a special guard labelled zero. Every label has two names \(a_j,c_j\); each positive label also has \(x_j,d_j,y_j\). There are \(7n\) names. The fixed permutation \(K\) has two cycles on the neutral names and fixes the other names. Its \(c\)-cycle reads
\[
              0,1,-1,2,-2,\ldots,n-1,-(n-1),n .
\]
In its \(a\)-cycle place zero first, read the positive names in the chosen order, and insert \(-j\) immediately before \(j\) for \(j<n\). The positive order may be rooted at 1. At any time the physical permutation is \(K P\), where \(P\) is a product of permutations on the disjoint label sets. In particular a local step ending at a neutral name exits at its successor under \(K\).

Omit the label subscript in the table. Every unprinted name is fixed. The first path goes from \(B\) through \(H_1,H_2,H_3\) to \(T\). The return goes from \(T\) through \(L_1,L_2,L_3\) to \(B\).

| State | Local cycles |
|---|---|
| \(B\) | \((a\ d\ x)(c\ y)\) |
| \(H_1\) | \((d\ x)(c\ y)\) |
| \(H_2\) | \((a\ x\ d)(c\ y)\) |
| \(H_3\) | \((a\ y\ c\ x\ d)\) |
| \(T\) | \((a\ y)(c\ x\ d)\) |
| \(L_1\) | \((c\ x\ d)\) |
| \(L_2\) | \((a\ d\ c\ x)\) |
| \(L_3\) | \((a\ d\ x)\) |

Consecutive states differ by one right transposition. At an ordinary guard use the identity except for one interval on the return path, when its state is \((a\ c)\). The special guard goes from identity at \(B\) to \((a\ c)\) at \(T\), then back. A variable switches its two neutral exits at \(H_3,L_2\); a guard does so when transposed. Call such labels active. At a stage with exactly two active labels \(i,j\), the return containing the \(c\)-arc \((c_i,c_j]\) also traverses the complementary-bank arc \((a_j,a_i]\). This follows by tracing the two switched exits. Other labels retain their local internal paths.

At \(B\) keep the two complete physical cycles. For each \(a_j\ne a_0\), make an excursion by the transposition of this name with its physical predecessor, retaining the singleton \(a_j\), and undo the transposition. Those \(2n-1\) pairs connect consecutive label sets in \(a\)-order, excluding the wrap at zero.

* On the first path bring every variable to \(H_2\), retaining its \(H_1\) bigon \((x_j,d_j)\). Activate variable 1. Open variable 2, retain the daughter through \(c_2\), then close variable 1 into \(T\). Continue this sliding pair up to \(n\). Open the special guard last, retain the daughter through \(c_0\), then close variable \(n\). Keep the full physical \(T\) cycle.
* On the return path bring all variables to \(L_1\), retaining every \(y_j\) singleton. The special guard is active. In \(c\)-order open the next label, keep the daughter at its \(c\)-name, then close the previous label. A variable closes into \(L_3\). Close the last variable and finish the local transitions into \(B\).

The switches on each positive label connect its five names (already its endpoint difference is a 5-cycle). The switches on each guard connect its pair. The excursions connect these components. The total number of switches is
\[
              8n+2(n-1)+2+2(2n-1)=2(7n-1).
\]
Consequently the schedule is admissible for the native construction. The original \(B\) and \(T\) layers give two circular orders on the same \(x\)-names, the first in the chosen \(a\)-order and the second in the numerical \(c\)-order. Marking the layers and the \(x\)-occurrences and choosing origins recovers that relative permutation. This costs \(O(b+\log n)\) bits on \(b\) physical columns, including a numbered chart reading. Both orders remain readable if other names are later erased from the layers. A common noncrossing order for the occurrence array may be chosen separately for each input.

## The actual group

In the selected positive presentation all \(y_j\) vanish, and \(x_jd_j=1\). All \(a_j\) except \(a_0\) vanish by the excursions. The full \(B\) word on the \(a\)-bank now gives \(a_0=1\), since the inserted \(d_jx_j\) pairs are trivial. On the first path each \(x_j,d_j\) on a selected daughter occurs together in a consecutive pair. Its reduced words are
\[
                      c_{-j}c_{j+1}\quad(1\le j<n),\qquad c_0 .
\]
The full \(B\) word on the \(c\)-bank therefore gives \(c_1=1\).

On the return path an inactive unprocessed label contributes no internal letter on its \(a\)-exit (state \(L_1\)). An inactive processed label contributes \(d_jx_j\) on that exit (state \(L_3\)). An active variable contributes \(d_j\) when entering its \(a\)-name and \(x_j\) when entering its \(c\)-name. The chosen \(c\)-arc contains just the new label. The return words, after the valid group substitutions and up to cyclic order, are thus
\[
                 c_1x_1,\qquad d_jc_{-j},\qquad c_{j+1}x_{j+1}
                    \quad (1\le j<n),
\]
where the first word is included once. Starting from \(c_1=1\) kills \(x_1,d_1,c_{-1},c_2,x_2,\ldots\) in sequence. This proves triviality in the group. In the [oriented flag mother](mother-group-permutation-coordinates.md#the-exact-sphere-subset) the resulting flag stabilizer is normally generated by the returns of the prescribed edge word. The two distinct endpoint states of the special guard account for both \(c_0\) and \(c_1x_1\).

## Exact charged pairs on the second path

Physically erase unprotected copies of \(a_j\) for \(j\ne0\) and of all \(y_j\), using each retained singleton successively on its adjacent occurrences. The inverse uses the \(x\)-orders and needs none of these erased copies. Each daughter has at most one \(a_0\). On the first path the copies of \((x_i,d_i)\) in its daughters are adjacent in the same orientation. The \(H_1\) bigon is earlier than all these daughters, with no intervening unpaired occurrence on this path. Starting at the template, its next copies align on both variable rotations, so erase all these pairs from the daughters up to \(T\). Keep the endpoint layers on the \(x,d\) names. These are operations on the native array; the [singleton and aligned-copy lemmas](projecting-chord-relations-along-a-spanning-tree-of-pins.md#local-version-at-a-singleton-relator) prove existence of a common order after each removal.

There is now only linear cost outside the complete processed pairs \(d_ix_i\) on the second path. Write \(p_j\) for the position of variable \(j\) in the positive \(a\)-order. Define
\[
 u_j=\#\{i<j:p_i\text{ is strictly between }p_{j+1}\text{ and }p_j
                         \text{ in the forward circular order}\}.
\]
The number of complete processed pairs on the second path is **exactly** \(I=\sum_{j=1}^{n-1}u_j\). The step from variable \(j\) to guard \(-j\) has no internal positive point on its \(a\)-arc because the guard immediately precedes \(j\). On the step from that guard to \(j+1\), the internal processed positive points are exactly the ones in the displayed definition. The initial special-guard step has no processed variables. Thus the resulting size is between \(2I\) and \(2I+O(n)\) columns. Each column uses ten tetrahedra.

Given the order on \(1,\ldots,j\), the digit \(0\le u_j<j\) specifies the gap for inserting \(j+1\): count backwards from \(j\). This is a bijection between rooted cyclic orders of the positive labels and all digit vectors. The exact generating polynomial for the charged-pair count is therefore
\[
                    \prod_{j=1}^{n-1}(1+q+\cdots+q^{j-1}).
\]
In particular at most \(\binom{D+n-1}{n-1}\) orders have \(I\le D\). This also bounds a variant in which the ordinary \(a\)-guard positions can be chosen adaptively, when counting positive orders alone at fixed budget: the two consecutive arcs through any placement of \(-j\) together traverse the full backward arc from \(p_j\) to \(p_{j+1}\), possibly with a further winding. Every earlier point on the direct arc contributes at least once. Thus the specific erasures above price arbitrary positive orders at an exponential ceiling in their achieved size. A different physical deletion or a different schedule is needed for a superexponential gain; for the full factorial stock a sub-\(n\log n\) column bound would suffice. The verifier expands the unshortened physical permutations, checks the selected group words and the two recoverable orders, and compares the charged-pair histogram with the product through \(n=6\). [Verifier](verify_alternating_guard_returns.py)

## Halving the non-linear part of the tetrahedron count

Use the \(y\)-names for the inverse instead. The \(B\) layer puts the \(y\)-names in numerical \(c\)-order; \(T\) puts them in the chosen \(a\)-order. Both layers may now lose all their consecutive \(x_i,d_i\) pairs. Keep the two occurrences of every \(y_i\), together with its singleton.

For fixed \(i\), go forward chronologically from its \(H_1\) template. At the later first-path daughters and at \(T\), every occurrence is part of a consecutive \(x_i d_i\). This continues on the second path until tile \(i\) opens; erase these pairs from their common template. Go backwards from the same template through \(B\), where the pair order is \(d_i x_i\), a cyclic rotation of the bigon. On this side its occurrences on the second path after the tile closes are complete \(d_i x_i\) pairs. Erase them until the first unpaired occurrence. For a two-letter template either cyclic starting point is available in either direction of the variable rotations. No other selected row separates just one of the two names before the stated stopping times. An active tile contributes only constantly many unpaired occurrences at its own incident windows. Every \(y_i\) stays fixed at every selected second-path daughter, since all variables are between \(L_1\) and \(L_3\). These operations keep the needed \(y\) readings and preserve the group.

On the first-path window from \(j\) to \(j+1\), a previously closed variable \(i<j\) contributes its \(y_i\) exactly when its \(a\)-site lies on the interior arc from \(p_{j+1}\) to \(p_j\). An unprocessed variable contributes \(y_i\) on its \(c\)-exit; the selected \(c\)-arc contains no unprocessed variable. The opening and closing endpoints cost a constant per step, and the final window to the special guard costs at most \(O(n)\). The forest singletons erase the other \(a\)-occurrences as before. The resulting number of columns is therefore **\(I+O(n)\)**, with one retained \(y_i\) per counted crossing instead of two letters per complete pair. The same insertion digits give the exponential ceiling for this particular size formula. The physical verifier checks both \(y\) readings and the equality of the interior first-path charge with \(I\). The verifier also reconstructs the chronological variable rotations and the cyclic relators before and after both sets of deletions. It checks the Euler equality for each resulting occurrence array.
