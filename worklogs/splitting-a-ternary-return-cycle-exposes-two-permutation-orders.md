# Splitting a ternary return cycle exposes two permutation orders

Every permutation \(\sigma\) of \(k\) letters has a \(15k\)-square table with two planar pole links, a connected genus-\(k\) fourth link, and material group \(F(t_0,\ldots,t_{k-1})\). Two actual faces expose the same zero flags in the same cyclic order, alternating with flags of weights \(t_i\). If \(C(i)=i+1\bmod k\) and \(\theta=\sigma^{-1}C^{-1}\), the two orders of the weighted flags differ by exactly \(\theta\).

This gives genuine sphere tables for every product of the inverse of one noncrossing permutation with another. The surgery joins pairs of ordinary flag cycles. Each pair has size six after joining, and the original input remains recoverable with exponentially bounded multiplicity. The tables also have admissible joins outside these two faces.

## The root and the group

Use the factorial family and notation \(A_i^t,B_i^t,S_i,U,V,W,P,Q,\pi,\gamma\) from the [ternary return presentation](ternary-square-returns-and-the-rational-triangle-test.md). Write \(0\) for an active superscript, \(1\) for the other one. Use one root cycle whose successive blocks, in **decreasing** \(i\bmod k\), are
\[
 A_{c_i}^1,\ B_{c_i}^0,\ S_{b_i},\
 A_{b_i}^1,\ B_{b_i}^0,\ A_{b_i}^0,\ B_{c_i}^1,\
 A_{c_i}^0,\ B_{b_i}^1,\ S_{c_i},\
 A_{a_i}^1,\ B_{a_i}^0,\ A_{a_i}^0,\ B_{a_i}^1 .
\]
The other \(k\) root ports \(S_{a_i}\) are singleton cycles. Here a root port means slot 0 of its square. Write \(R\) for this permutation on root ports. Both polar charts are connected since every singleton root is sent into the large root by each of \(U,V\). For a direct planarity check one may first append \(S_{a_i}\) after each displayed block. For that full cycle \(\widehat R\), \(U\widehat R\) has three transpositions per index, on \(B_{a_i}^0,B_{a_i}^1\), on \(B_{b_i}^0,B_{b_i}^1\), and on \(S_{b_i},S_{c_i}\); all other sites are fixed. The cycles of \(V\widehat R\) local to one index are
\[
 (A_a^0,B_a^1,A_a^1),\quad (A_b^0,B_c^1,B_c^0,A_b^1),\quad
 (A_c^0,B_b^1,A_c^1),\quad (B_a^0),\quad (B_b^0),\quad(S_b).
\]
The remaining single cycle alternates \(S_{a_i}\) with \(S_{c_{i-1}}\) in decreasing index. These counts are \(12k,6k+1\), the two planar Euler equalities since \(c(U)=3k+1,c(V)=9k\). Detaching a single port into a separate vertex in either plane chart is done inside its old vertex disk. This preserves planarity for the required \(R\).

In the split table both original poles remain connected, so take the large root as the spanning-tree edge. Each singleton root now occurs in exactly its own row; eliminate its letter and that row. The resulting presentation is the old one with precisely the \(k\) square rows at \(S_{a_i}\) removed. In the variables \(Z_i=x_{Qi}\), put \(z_i=Z_{A_i^0},d_i=Z_{A_i^1},s_i=Z_{S_i}\). All transposed \(P\)-pairs still have inverse values. The retained fixed-site rows give \(s_{b_j}=s_{c_j}=1\). The active rows and the transposed dummy rows give, respectively,
\[
          d_i=z_{\pi^{-1}i}^{-1}z_{\pi i}^{-1},\qquad
          d_i=s_i z_{\pi^{-1}\gamma i}^{-1}.
\]
For the second identity use the remaining positive row \(Z_j=Z_{Vj}Z_{Qj}\) at \(j=A_i^1\), since \(Vj=S_i,\ Qj=B_{\gamma i}^0\). For an upper presentation bound these identities already suffice. At \(i=b_{\sigma j},c_{\sigma j}\) they give \(z_{b_{\sigma j}}=1\), \(z_{c_{\sigma j}}=z_{a_j}^{-1}\). The identity at \(a_j\) then gives \(s_{a_j}=1\). Thus every removed row already holds. The group is exactly the old \(F_k\).

For any root permutation \(R\), the subgraph of the fourth link on its root-port edges has components indexed by the orbits of \(UR,R^{-1}V\). Those orbits coarsen the \(W\)-orbits because the product is \(W\). After contracting these root components, the middle slots give a quotient of the connected incidence graph of \(U\)- and \(W\)-cycles, just as in the full-root proof. All other vertices attach by left-slot edges. Hence the fourth link is connected here too. The square spine has two vertices, \(15k+k+1\) edges and \(15k\) squares. Its Euler characteristic \(1-k\) gives boundary genus \(k\).

## Two literal circles

For an ordinary label \(x_j\), use the middle flag of its square \(j\). Two such flags \(s,t\) can join their distinct label cycles by exchanging their two images under the flag rotation \(c\). In the A-link this is planar when \(s,t\) belong to the same cycle of \(Ac\). Indeed the change splits one face while merging two vertices. The B-link has the same criterion using \(Bc\). Both polar components remain connected. Distinct pairs in one original face that are noncrossing can be joined in any order. Each join cuts that face along its chord, leaving each later chord in one of the resulting pieces.

Define the zero flag \(L_i\) to be the middle flag of \(A_{c_{\sigma i}}^0\). Define \(Y_j\) to be the middle flag of \(S_{a_{1+\sigma j}}\). Their ordinary edge labels have values \(1,t_j\), respectively. This follows directly from \(x_l=Z_{Q^{-1}l}\), since
\[
 Q^{-1}A_{c_{\sigma i}}^0=S_{a_i},\qquad
 Q^{-1}S_{a_{1+\sigma j}}=B_{a_j}^1 .
\]
In the A face the return on middle flags is \(Q^{-1}=PU^{-1}P\). Conjugation by \(P\) sends the squares of \(L_i\) and of the middle flag of \(S_{a_i}\) to \(B_{a_i}^0\) and \(S_{a_i}\). On the large \(U\)-cycle the successive pieces are
\[
 S_{a_i}, B_{a_i}^0, A_{a_i}^1, S_{b_i}, B_{c_i}^0, A_{c_i}^1,
 \quad S_{a_{i+1}} .
\]
Thus the selected A-circle reads \((L_i,Y_{\theta i})_{i\ \mathrm{decreasing}}\).

On the B face the return on middle flags \(l\) is \(PQRQ^{-1}l\), conjugate by \(Q^{-1}\) to \(VR\). In these conjugated coordinates the selected sites are \(S_{a_i}\) for \(L_i\) and \(B_{a_j}^1\) for \(Y_j\). The actual \(VR\)-cycle has successive pieces
\[
 S_{a_i}, A_{a_i}^1,A_{a_i}^0,B_{a_i}^1,S_{c_{i-1}},
 \quad S_{a_{i-1}} .
\]
This gives the B-circle \((L_i,Y_i)_{i\ \mathrm{decreasing}}\).

## A counted sphere filling

Let \(\mathcal N_k\) consist of the permutations \(f\) whose chords \(Y_iL_{f(i)}\) are noncrossing in the alternating model circle \((L_i,Y_i)_{i\ \mathrm{decreasing}}\). There are \(\mathrm{Cat}(k)\) of them: a noncrossing perfect matching on alternating points always pairs opposite colours, since each side of any chord contains an even number of remaining points. The joins \(Y_iL_{f(i)}\) pass both face tests exactly when \(f,f\theta\in\mathcal N_k\). The joined label cycles are disjoint pairs of length-three cycles. Their \(k\) identifications impose \(t_i=1\) for every \(i\), giving trivial fundamental group. The changes preserve all three ordinary link types. The remaining compact orientable manifold has trivial fundamental group, so its boundary components have genus zero, by the homological boundary rank inequality. Cap its boundary to obtain \(S^3\).

Hence this two-circle test passes precisely \(\theta\in\mathcal N_k^{-1}\mathcal N_k\), between \(\mathrm{Cat}(k)\) and \(\mathrm{Cat}(k)^2\) named inputs. More generally, after any succession of true cycle joins, the original cycles form a noncrossing partition of each final cycle. One join concatenates cyclic readings of two disjoint sets, preserving noncrossing partitions of the sets by induction. At most \(4^n\) inverse partitions suffice on \(n\) flags. With the four slot roles from a finite palette and the root distinguished, the original table determines \(P,Q\), hence \(\sigma\) up to the \(15k\) possible images of a root in the fixed return map. This also gives the inverse bound for successful certificates using more faces or longer sequences of joins.

[Literal flag and group verifier](verify_split_ternary_return_folds.py)
