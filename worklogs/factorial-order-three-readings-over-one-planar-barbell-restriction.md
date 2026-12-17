# Factorial order-three readings over one planar barbell restriction

For infinitely many \(n\), a full numerical cycle \(X\) and a fixed reverse-noncrossing permutation \(Z\) on \(8n\) sites have \(\exp(\Omega(n\log n))\) distinct order-three solutions of
\[
 Z=Y^{-1}XYX^{-1}Y.
\]
Each solution has a fixed-point-free Klein-four switch. Thus even when both the restriction and the order of the unknown permutation are prescribed, the exact barbell equation has factorial ambiguity. The normal-generation test detects linear binary homology in this stock. [Barbell transfer and native height presentation](catalan-imprimitive-sphere-lifts-of-the-proper-six-edge-barbell.md) · [Klein switch equation](switches-and-cyclic-fibres-over-the-fixed-barbell-action.md)

## Four circles followed by one seam

Use right-to-left composition. On a set of \(n\) indices choose permutations \(p,b\) with \(p^5=b^2=1\), such that \(s=bp^3\) is full and \(b\) fixes a chosen index \(k\). Then \(v=bp^2=bs^{-1}b\) is full. Write \(r_i\) for role \(r\in\{0,\ldots,7\}\) at index \(i\). The following entries \((r',w)\) send \(r_i\) to \(r'_{w i}\). A bare role means \(w=1\).

| \(r\) | \(X_0\) | \(Y\) | \(C_0=Z_0X_0\) |
|---:|---|---|---|
|0|\((5,p)\)|4|\((4,b)\)|
|1|\((6,p)\)|6|\((5,p^4)\)|
|2|\((0,s)\)|2|2|
|3|\((3,s)\)|0|\((3,s)\)|
|4|\((1,p^4)\)|3|\((0,b)\)|
|5|\((2,p^4)\)|1|\((1,p)\)|
|6|\((4,v)\)|5|6|
|7|\((7,v)\)|7|\((7,v)\)|

Here \(Z_0=Y^{-1}X_0YX_0^{-1}Y\), and the table gives \(c(C_0)=4n+2\). The four circles of \(X_0\) pass through \(0_k,4_k,3_k,7_k\), respectively. Put \(g=(0_k,4_k,3_k,7_k)\), \(X=gX_0\). Thus \(X\) is full and can be taken as numerical successor with first site \(0_k\).

For the new \(Z\), put \(d=Y^{-1}gY=(3_k,0_k,4_k,7_k)\). Then \(Z=dZ_0d^{-1}\) and \(ZX\) is conjugate to \(C_0 q d\), where
\[
 q=X_0^{-1}d^{-1}gX_0=(6_{p^3bk},7_{p^3bk},3_{p^2bk}).
\]
The three sites of \(q\) are in different \(C_0\)-cycles. Right multiplication by \(q\) merges them, including the long circles on roles 3 and 7. Since \(bk=k\), \((0_k,4_k)\) is still a separate 2-cycle. Right multiplication by \(d\) leaves \(0_k\) fixed, inserts \(4_k\) on the new arc from \(3_k\) to the former successor of \(7_k\), and sends \(7_k\) to the former successor of \(3_k\). This splits the merged circle, for a net increase of one cycle in this last step. Hence \(c(ZX)=4n+1\). As \(Y\) has \(2n\) triple cycles and \(2n\) fixed sites, \(c(Z)=4n\), proving the planar equality \(c(Z)+c(ZX)=8n+1\).

The involution \(J\) acts on roles by XOR with 1 at the same index. At each index \(X_0JX_0^{-1}\) acts by XOR with 3, as does \(XJX^{-1}\), since \(g\) commutes with this latter role translation. Also \(YJY^{-1}\) acts by XOR with 2. Thus the Klein switch law holds, giving the distinct second solution \(JYJ\) for the same \(X,Z\).

## Counting the full-cycle inputs and reading them back

Take \(q_0\) vertices with five darts each, so \(n=5q_0\). Choose a rotation of order five at every vertex as \(p^3\), which determines \(p\). Pair consecutive vertices along a fixed path with \(q_0-1\) chosen pairs of darts. Initially \(b\) fixes every unpaired dart. Multiplication of \(p^3\) by these transpositions merges one new vertex cycle at every step, producing a single boundary circle. There are \(3q_0+2\) free darts in this circle. Designate one as \(k\), take the largest even \(t\) with \(2t\le3q_0+1\), arrange \(2t\) other free darts in their circle order as two consecutive lists of length \(t\), and match across the lists. Exactly \(2t!/(t+2)\) cross matchings keep the circle connected. This follows by suppressing the unused darts and applying the two-bank one-face count. [Two-bank calculation](the-split-exterior-clock-and-its-surface-word.md)

All the resulting \(b\) still fix \(k\). To account for unlabelled repetitions of \((p,b,k)\), mark the original path in the final 5-valent graph, its start and the orientation in which it is traced. There are at most \(2n\,5^{q_0}\) choices for this data. A marked path determines its vertices in order, and the path's distinguished incident dart plus the rotation determines the local dart numbering at each vertex. Thus the marked inputs have multiplicity at most exponential on forgetting the path. In particular the rooted triples \((p,b,k)\) have factorial inventory.

From the numerical \(X\)-circle, the first \(3n\) sites occur in triples starting at successive \(0_{s^i k}\), the next \(3n\) in triples starting at successive \(4_{v^j k}\). The remaining two length-\(n\) lists have roles 3 and 7. The \(Y\)-image of the first site of each first-bank triple supplies the matching \(0_i\mapsto4_i\) between its red and blue indices. The second site of the red triple at \(0_i\) is \(5_{pi}\). Its \(Y\)-image is \(1_{pi}\), which is the second site of the blue triple at \(4_{p^2i}\). Thus the numerical charts recover \(p^2\), and \(p=(p^2)^3\). They already give \(s,k\), so \(b=sp^2\) also follows. Finally there are at most \(\mathrm{Cat}_{8n}\) planar \(Z\) relative to the fixed \(X\). Pigeonholing proves the assertion for a single numerical pair. Forgetting the start on the \(X\)-cycle costs at most \(8n\).

## Native binary deficit

The binary height equations are \(h_{Z i}=h_i+h_{X^{-1}Yi}\). First use \(X_0,Z_0\) in this array, and write \(h_r(i)\) for its roles. Take any binary function \(H\) with \(H(bi)=H(i)\) and \(\sum_{j=0}^4 H(p^ji)=0\) for all \(i\). The latter is one constraint per \(p\)-orbit. Put
\[
\begin{aligned}
 h_4(i)&=H(i), & h_7(i)&=h_2(i)=0,\\
 h_5(i)&=H(bp^4i)+H(pi), & h_6(i)&=h_5(i)+h_5(p^4 i),\\
 h_1(i)&=h_5(p^4i), & h_0(i)&=h_6(p^3bi),\\
 h_3(i)&=H(bp^3i)+h_6(pi).
\end{aligned}
\]
Substitution in the eight equations makes rows \(0,1,2,3,4,5,7\) identities. In the remaining row the two sides sum, using \(b\)-invariance, to the sum of the two \(p\)-orbit norms at \(i\) and \(bp^4i\), hence zero. These give a subspace of dimension at least \(c(b)-c(p)\) since \(H=h_4\). Passing to the physical full \(X\) modifies at most four entries of \(X^{-1}Y\) and eight of \(Z=dZ_0d^{-1}\). Thus the actual native binary first Betti number is at least \(c(b)-c(p)-12\). For the path stock \(c(b)\ge n/2\) and \(c(p)=n/5\). The switched reading has the same bound by exchanging roles \(r\leftrightarrow r+4\pmod8\), exchanging \(s,v\) and replacing \(p\) by \(p^{-1}\) in the four-circle model. Only the bounded seam adjustment uses the order of the four circles.

[Executable permutation and height checks](verify_order_three_planar_barbell_fibres.py)
