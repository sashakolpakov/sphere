# Three phases give a full contour in the two-word mother

Use right path products. In the [one-tetrahedron flag subgroup](a-universal-two-word-return-test-in-the-one-tetrahedron-sphere.md) set \(x=at^{-1}\), \(y=t\). The two peripheral conjugacy classes are \(xy\) and \(x^2y^3\). The original longer word \(tat^{-1}at\) is \(yx^2y^2\), a cyclic shift of the latter. The following construction makes the original \(t\) a full cycle. It preserves the nonabelian filled stabilizer and has an intrinsic inverse on the unrestricted sphere stock.

Start with a transitive pair \(P,Q\) on \(d\) sites and test it at the first returns of \(P,Q,[P,Q]\), writing these permutations also for the respective generator actions. Define
\[
                R=P^{-2}Q,\qquad V=B=P,\qquad U=R^{-1}P^{-1}.
\]
Use three copies of the sites, numbered \(0,1,2\). Let \(y\) advance one phase with identity transports at \(0,1\) and transport \(R\) at \(2\). Let \(x\) send phase \(0\) to \(1\) by \(U\), \(1\) to \(0\) by \(V\), and \(2\) to itself by \(B\).

The \(F(x,y)\)-action is transitive: in phase one the words \(a=xy\) and \(y^3\) act by \(P,R\), which generate the old transitive permutation group. The \(y\) arrows reach both other phases. Its \(y\)-cycles have three times the lengths of the \(R\)-cycles. In particular if \(P^3=1\) and \(PQ\) is full, \(R=PQ\) as a permutation and \(t\) is full on \(3d\) sites.

## Equality of the filled stabilizers

The index-three coarse stabilizer is free on \(U,V,B,R\). Indeed the two initial \(y\) edges give a spanning tree, the third gives \(R\), and the three directed \(x\) edges give \(U,V,B\). Reading the coarse peripheries on this tree gives five words:
\[
\begin{array}{c|c|c}
 \text{periphery}&\text{coarse orbit from phase}&\text{word}\\ \hline
 xy&1&V\\
 xy&0\ \text{(two steps)}&U B R\\
 x^2y^3&0&U V R\\
 x^2y^3&1&V U R\\
 x^2y^3&2&B^2 R .
\end{array}
\]
For any further action on a fibre, the fine relations are exactly the based first returns of this list at every fibre site. A coarse cycle must first return to its starting phase, and the fine cycle then repeats that same word until it returns to its starting site.

Here \(UBR\) and \(UVR\) act as the identity. Their coarse normal closure is already killed in the fine stabilizer: each coarse conjugate of one of these words is a based first return at the corresponding fine sheet. Thus we may first impose \(UBR=UVR=1\) in the free coarse group. Eliminating \(U\) and \(B\) gives the free group on \(V,R\), with \(B=V,\ U=R^{-1}V^{-1}\). Change free basis to
\[
                             P=V,\qquad Q=V^2R .
\]
The remaining three words become \(P,Q, P Q^{-1}P^{-1}Q\). The last is conjugate to \([P,Q]^{-1}\), where \([P,Q]=PQP^{-1}Q^{-1}\). Cyclic shifts, inversion and conjugation leave the based first-return normal closure unchanged. This proves the claimed group equality even for unsuccessful inputs. The word substitution uses \(R=P^{-2}Q\) in the **free group**. The additional equality \(R=PQ\) is used only on permutations when \(P^3=1\).

## Unmarked sphere inputs and their recovery

The [full-product pure-triple reduction](recoverable-mergers-and-the-pure-triple-sphere-fraction.md) encodes any \(N\)-tetrahedron sphere by a degree-\(3m\) origami pair, with \(12N\le m\le19N-1\). Take its triple permutation for \(P\) and its other permutation for \(Q\). In right path order \(PQ\) acts by the other permutation applied after the triples, which is the prescribed full product. Swapping the generator names only changes the commutator by inversion. The input triangulation is recoverable from its unlabelled origami. Our action therefore has degree exactly \(9m\), at most \(171N-9\), over the fixed one-tetrahedron base.

The original \(a=xy\) on phase one is \(P\), consisting entirely of triples. Its two-step return on the other two phases is the identity \(UBR\), so every one of those sheets lies in a transposition of \(a\). Hence the set of all sheets in \(a\)-triples is **exactly phase one**, visible without labels. Recover \(P=a|_1\), \(R=t^3|_1\), and \(Q=P^2R\). In particular no choice of phase or cyclic root is required to recover the simultaneous conjugacy class. Also \(x^2y^3\) fixes every sheet of phase zero.

The degree-\(3d\) action is imprimitive above the transitive three-point \(S_3\) action whenever \(d>1\), but its maximal regular quotient is trivial. Indeed the two return permutations have cycle-length gcd one: \(a\) has both lengths two and three, and the longer word has fixed sheets. The ambient normal closure of the sheet stabilizer therefore contains both \(a\) and \(x^2y^3\) by taking gcd powers of their conjugate returns. Their quotient of \(F(x,y)\) is trivial, since \(xy=1\) gives \(x=y^{-1}\) and then \(x^2y^3=y\). Thus excluding nontrivial regular quotients does not exclude this universal imprimitive stock.

If \(H_k\) counts unrooted passing one-tetrahedron subgroup actions on \(k\) sheets satisfying these full-\(t\), short-return and fixed-sheet conditions, the transfers give
\[
                 S_N\ \le\ \sum_{12N\le m\le19N-1} H_{9m},
                 \qquad H_k\ \le\ 24k S_k.
\]
This proves equivalence for both growth questions. The [fifth reflection in the six-role periodic chart](the-cyclic-quotient-for-imprimitive-periodic-extensions.md) uses exactly this full-\(t\) two-word mother.

[Direct checks of the Schreier words, the full contour and recovery after arbitrary renaming](verify_three_phase_full_contour.py).
