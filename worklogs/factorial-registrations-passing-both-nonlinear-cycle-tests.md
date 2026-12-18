# Factorially many coset registrations pass both nonlinear clock tests

Use ordinary function composition. In the [two-word action of the three-involution mother](the-triangular-stabilizer-of-two-schreier-clock-words.md), the two return permutations are governed by
\[
 C=b(ba^{-1})b^{-1},\qquad D=a^{-1}C .
\]
Here both \(a,b\) must be full cycles. The necessary gate is \(c(C)+c(D)=n+1\). We construct \(\exp(\Omega(n\log n))\) distinct simultaneous conjugacy classes passing this equality. A single explicit character of the filled stabilizer survives throughout the construction.

### A square root on a periodic set of darts

Take \(k=6j+1\) and \(n=17k\). Number darts in the order of \(b^3\), so \(b\) is addition by \(h=(n+1)/3=34j+6\). Put \(U=\{i:i\equiv0,2\bmod17\}\). Define \(E\) as the product of the disjoint transpositions \((u-1,u)\) for \(u\in U\). Then \(b^3E\) fixes the \(2k\) darts of \(U\) and traverses the remaining \(15k\) in numerical order. On those remaining darts use the unique square root of their cycle, the shift through \((15k+1)/2\) positions. Extend it by the identity on \(U\) to get \(R\).

Choose an arbitrary involution \(M\) supported on \(U\) and set \(r=RM\), so \(r^2=b^3E\). Define \(C=b^{-1}r\) and \(a=b^{-1}r^{-1}b^3\). Then \(C=b(ba^{-1})b^{-1}\), \(D=E\), and \(a\) is conjugate by \(b\) to \(A=M R^{-1}b^2\). Hence \(a\) is full exactly when \(A\) is full, and the gate requires \(c(C)=2k+1\).

Write each dart as \(17i+s\), denoted \(s_i\). Both permutations \(F=b^{-1}R\) and \(G=R^{-1}b^2\) induce the same first return \(\eta\) on \(U\):
\[
              0_i\longmapsto2_i,\qquad 2_i\longmapsto0_{i-j}.
\]
Thus \(\eta\) is a single \(2k\)-cycle. The following table gives the residue paths, including their starts and omitting their ends. Packet shifts are recorded modulo \(k\).

| Permutation | Start | Residues up to the next return | End | Packet shift |
|---|---:|---|---:|---:|
| \(F\) | 0 | 0, 11, 15 | 2 | 0 |
| \(F\) | 2 | 2, 13 | 0 | \(-j\) |
| \(F\) | 1 | 1, 4, 6, 8, 10, 14 | 1 | 0 |
| \(F\) | 3 | 3, 5, 7, 9, 12, 16 | 3 | 0 |
| \(G\) | 0 | 0, 4, 8, 10, 12, 14, 16, 3, 7 | 2 | 0 |
| \(G\) | 2 | 2, 6, 9, 11, 13, 15, 1, 5 | 0 | \(-j\) |

For a direct computation, list the complement residues \(v_0,\ldots,v_{14}\) in increasing order. The move \(R\) sends \((v_t)_i\) to \((v_{t+8\bmod 15})_{i+3j+\lfloor(t+8)/15\rfloor}\), and \(b\) sends \(s_i\) to \((s+6\bmod17)_{i+2j+\lfloor(s+6)/17\rfloor}\). Substitution gives all six rows. Each of the two sets of rows covers all seventeen residues.

It follows that \(C=FM\) has exactly \(2k+c(\eta M)\) cycles and \(A=MG\) has exactly \(c(M\eta)\) cycles. Both requirements are equivalent to \(\eta M\) full. Keep two specified consecutive darts of \(\eta\) fixed under \(M\) and match the remaining \(2k-2=4g\) darts, where \(g=3j\). Deleting the fixed darts from the numerical circle preserves the number of cycles of \(\eta M\). The [one-face matching count](sphere-growth-from-fillings-of-one-maximal-genus-matching.md) gives exactly \((4g-1)!!/(2g+1)\) choices in this subset. The given numerical \(b\) and reconstructed \(a\) determine \(r\) and \(M\). Simultaneous conjugacy costs at most \(n\) choices, the order of the centralizer of \(b\). This proves the asserted count inside the actual weighted-clock program.

### The character of the filled stabilizer

After applying the triangular presentation and relabelling sheets by \(b\), use generators satisfying \(X_{Ai}=X_iX_{bi}\). These rows are equivalent to
\[
                   X_i=X_{b^{-2}r i}\,X_{b^{-1}r i}.
\]
Indeed the triangular rows are \(Y_i=Y_{a i}Y_{a y i}^{-1}\) with \(y=ba^{-1}\); replacing \(i\) by \(ai\) and setting \(X_i=Y_{ai}\) gives \(X_{ai}=X_iX_{bi}\) before the sheet relabelling. Assign the value one in \(\mathbb F_2\) precisely on the residues
\[
                        0,1,2,3,6,7,11,12,15,16 .
\]
For \(M=1\) the seventeen rows are checked with the displayed formula for \(R\) modulo 17. All values are independent of the packet. Both variable residues 0 and 2 have the same value, so permuting the right sides of their rows via \(M\) preserves every equation. This is a nonzero character for every admitted matching and each \(k=6j+1\). The factorial multiplicity therefore occurs among actions satisfying the return-cycle equality with a nontrivial filled stabilizer.

In fact the [flow quotient of the root registration](the-flow-quotient-of-permutation-square-root-registrations.md) gives a free abelian quotient of rank equal to the number of transpositions of \(M\). Assign opposite weights to the two \(r\)-steps at each paired pair of singleton fibres, with one basis vector for each pair. The \(D\)-steps have weight zero and the sole moving \(C\)-cycle visits both ends of every pair. The full \(a\)-cycle also has total weight zero. Each basis vector is realized by the corresponding single \(r\)-step and neutral \(b\)-steps closing it at the base dart. For the one-face matchings counted above the quotient is \(\mathbb Z^{k-1}\).
