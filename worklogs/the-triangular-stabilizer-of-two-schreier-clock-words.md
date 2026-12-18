# A triangular stabilizer presentation for two clock words in every permutation order

Fix the full cycle \(a:i\mapsto i+1\bmod n\). Compose sheet permutations from right to left. For every full cycle \(b\), put
\[
 y=ba^{-1},\qquad C=byb^{-1},\qquad D=a^{-1}C.
\]
Write \(c(P)\) for the number of cycles, including fixed points. Let \(Q(b)\) be the filled point stabilizer in the [two-word family of the three-involution mother](two-weighted-clock-words-from-five-slot-types.md). Then

1. The free abelian rank of \(Q(b)\) is at least \(n+1-c(C)-c(D)\).
2. If \(c(C)+c(D)=n+1\), its exact nonabelian presentation is
   \[
       Q(b)=\langle Y_i\ (0\le i<n)\mid Y_i=Y_{a i}Y_{a y i}^{-1}\ (0\le i<n)\rangle .
   \]

The sum of the cycle counts is always at most \(n+1\). The number of named successful clocks is therefore the sum over \(C\) on the transposition geodesic from \(1\) to \(a\), counting full cycles \(b\) with \(b^2=Cba\) and trivial triangular presentation. There are at most \(4^n\) such \(C\)'s. Their cycles are the blocks of an oriented noncrossing partition in the order \(a\). Consequently this family has unbounded logarithmic count per site exactly when its largest successful fibre over a single \(C\) does. For a fibre of size \(L\), the [unmarked four-side reading](five-block-imprimitive-lifts-of-the-four-positive-cycle-systems.md#a-direct-four-side-table) gives \(S_{4h}\ge L/(96h)\) for \(h=10n+16\). The slot types and the fixed origin of the target clock recover \(b\) from the partner permutation.

## Reading the return words in the point stabilizer

The construction assigns weight one to every forward \(a\)-step and one independent free name to each forward \(b\)-step. Read words as sequences of steps from left to right, with capitals denoting inverses. The sequence \(A b\) acts by \(y\). Assign its path out of \(i\) the weight \(Y_i\). These weights rename the free \(b\)-edge basis. The return word \(B a\) traverses \(y^{-1}\), so its rows impose the product of the \(Y_i\)'s around each \(y\)-cycle.

The second sequence is \(B A b b A\). Its first four steps are \(B (A b) b\), acting by \(C\), and its last neutral step is \(A\). Let \(U_j\) be the weight of those first four steps out of \(j\). A \(C\)-cycle carries a conjugate of the corresponding \(y\)-cycle product because the final forward \(b\)-path and the next backward \(b\)-path cancel. Replace the first set of relators by products of \(U_j\)'s around the cycles of \(C\). The second set reads products of the same \(U_j\)'s around the cycles of \(D\). Each position occurs once in each set. The sums of the two collections of abelian relator vectors coincide, leaving at most \(c(C)+c(D)-1\) independent rows on \(n\) free names. This proves the rank bound.

Form a bipartite multigraph with the \(C\)-cycles on one shore and the \(D\)-cycles on the other. For each position \(j\) add an edge between its two cycles. The graph is connected because \(CD^{-1}=a\) is transitive. Hence \(c(C)+c(D)\le n+1\), with equality exactly when the graph is a tree. At any leaf its relator gives \(U_j=1\). Delete that edge from the adjacent row. Successive leaves prove that the two sets of rows normally generate precisely the normal closure of all \(U_j\)'s. This works even though the \(U_j\)'s are words in a shared alphabet.

Set \(j=y a k\). Starting at \(j\), the backward \(b\)-step traces a backward \(y\)-step then a neutral \(a^{-1}\)-step, ending at \(k\). The subsequent \(y\)-step ends at \(yk\). The final \(b\)-step is a neutral \(a\)-step followed by a \(y\)-step. Hence
\[
              U_{y a k}=Y_{ak}^{-1}Y_kY_{a y k}.
\]
This proves the presentation. Each original \(y\)-cycle row also telescopes directly in it. The equation \(b^2=Cba\) is equivalent to \(C=b(ba^{-1})b^{-1}\).

## Reconstructing the arrows

For fixed \(C\), the unknown \(y\) satisfies \(y a y=C y a\). If \(j=y(i)\), then
\[
                       y(aj)=C\,y(ai).
\]
This is the same triple of positions \(i,ai,aj\) as in the group relator. Given the arrow at \(i\) and either successor arrow, the equation determines the other. Given the arrow at \(ai\), if \(C y(ai)\) already has a known preimage \(u\), it determines \(y(i)=a^{-1}u\). Each extension is required for any completion of the partial injection.

Specify the fixed-point mask of \(y\), so its arrows \(i\mapsto i\) are known. Give up to \(t\) further arrows. For a clock whose whole table follows from these rules this specifies \(y\) uniquely. Padding the supplied arrows to exactly \(t\le n\) gives at most
\[
                      2^n\binom nt(n)_t
\]
tables per \(C\), with \((n)_t=n(n-1)\cdots(n-t+1)\). At \(t=O(n/\log n)\) the count is exponential even after summing over \(C\). This includes propagation which marks the third position in a relator after two distinct positions have been marked. A proof of triviality in the group can also use relations that supply no such arrow.

[Direct signed-word check](verify_triangular_schreier_clock.py)
