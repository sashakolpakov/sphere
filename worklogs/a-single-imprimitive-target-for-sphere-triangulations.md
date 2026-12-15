# A single imprimitive permutation group at each prime

Fix the oriented mother group \(\Gamma=A_4*_{C_3}S_3\), its regular quotient \(Q=S_4\) on the flags of the doubled tetrahedron, and \(K=\ker(\Gamma\to Q)\). For each prime \(p\ge 7\) we specify one group \(P_p\) on \(24p\) letters. Every sphere with \(n\) tetrahedra can be recovered from a sphere with \(2p<48n+24\) tetrahedra whose flag action maps **onto this particular group**, taking \(p\) to be the least prime greater than \(12n+6\). Its order is

\[
                 |P_p|=192\,|A_p|^{24}.
\]

There is an exact counting criterion in terms of epimorphisms onto \(P_p\), and a second one in terms of three permutations of only \(p\) letters. Both include the peripheral normal-generation condition.

## The block action and its signs

The quotient graph of the Bass–Serre tree by \(K\) has two vertices of valence four and four vertices of valence two. Indeed the two finite vertex groups embed in \(Q\) as \(A_4\) and a point stabilizer \(S_3\), and the edge group embeds as their intersection \(C_3\). Suppressing the bivalent vertices gives a graph \(D\) with two shores and four parallel edges. Thus \(K=\pi_1(D)\) is free of rank three. The deck group \(Q\) permutes the four edges faithfully, with an odd permutation also exchanging shores. Fix the four edge names \(0,1,2,3\), a base vertex and a transversal for \(\Gamma/K\). Let \(\chi_c:K\to\mathbb F_2\) record the parity of the number of times a loop traverses edge \(c\).

Take the encoded coloured sphere from the [prime-block construction](prime-block-symmetric-monodromy-for-all-spheres.md). Its cover of \(D\) gives a transitive action \(\theta:K\to S_p\), surjective by that construction. Its flag action is the induced action from \(K\) to \(\Gamma\). This can also be read directly from the flags. The 24 flags of the base determine 24 fibres of size \(p\), and the stabilizer of a base flag transports across the four colours along loops in \(D\). We use the chosen transversal to identify these fibres with the same \(p\)-element set.

For this construction \(\operatorname{sgn}\theta=\chi_0\), with odd sign denoted by \(1\). To check it before the insertions, consider the flag moves for pairs of nonconsecutive ranks \(02,03,13\). Each pair commutes, and each alternating circuit has length four. For \(02\) the two moves are disjoint transpositions inside an old tetrahedron. For \(03,13\) the rank-3 move crosses to the paired local face, whereas the other move stays in the same local face. The action on one shore is therefore a product of \(6n\) transpositions in all three cases. These three pairs connect the four rank names as a tree, so their two-edge loops give a basis of \(H_1(D;\mathbb F_2)\). The initial sign vanishes. Inserting a melon of colour \(c\) lengthens one return cycle by one for every pair containing \(c\), thereby changing its sign. Every other pair acquires a fixed point. The insertion counts in colour order are \(1,2,0,p-12n-3\). Only the first is odd, proving the claim.

Write \(W_p=S_p^{24}\rtimes Q\), where \(Q\) permutes coordinates regularly. Coordinatewise sign defines

\[
 s:W_p\longrightarrow \mathbb F_2^{24}\rtimes Q.
\]

Define \(J\) to be the image of the action induced from \(\chi_0\), using the same transversal and the regular action of \(\mathbb F_2\) on two points. The rule for induced permutations applies \(\theta\) to a word in \(K\) every time an element of \(\Gamma\) transports between two blocks. Taking its sign gives exactly the rule for \(\chi_0\). Thus the induced flag image projects onto the fixed \(J\), for every input sphere. Different choices of transversal just give conjugate models.

The intersection of the four kernels of the \(\chi_c\) is the kernel of \(K\to H_1(D;\mathbb F_2)\). In fact the four edge parities of a closed walk range over the even-weight vectors in \(\mathbb F_2^4\), since the two-edge loops realize every pair vector. Conjugates under \(Q\) supply all four characters. The kernel of the induced sign action is contained in \(K\) by regularity on blocks, and equals this intersection. This gives \(|J|=8\cdot24=192\).

## Independence of the 24 alternating factors

Put \(K'=[K,K]\). On each block its image is \(A_p\). We claim the kernels of these 24 epimorphisms \(K'\to A_p\) are pairwise distinct. If two agreed, the projections on \(K'\) would differ by an automorphism of \(A_p\). For \(p\ge7\) this is conjugation by a permutation of the \(p\) letters. After that conjugation the projections agree on \(K'\), hence also on \(K\). Indeed their values at any \(k\in K\) induce the same conjugation on the image of the normal subgroup \(K'\), and \(C_{S_p}(A_p)=1\). [Wilson, *The alternating groups*, automorphisms of \(A_n\)](https://webspace.maths.qmul.ac.uk/r.a.wilson/FSG/notes1.pdf)

Agreement up to relabelling on \(K\) would make the cover of \(D\) isomorphic to its pullback by the deck permutation taking one base flag to the other. This is the classification of connected graph covers by transitive \(\pi_1(D)\)-sets. Changing a path to the base vertex only conjugates the action. In the encoded covering graph, the numbers of opposite chamber pairs joined by three edges with each given colour missing are \(1,2,0,p-12n-3\), all distinct. Any such isomorphism must fix each edge colour, including when it exchanges shores. Only the identity of \(Q\) fixes all four colours. This proves the claim.

A subdirect product of finitely many copies of a nonabelian simple group \(A\), with distinct projection kernels on the source, is the full direct product. Induct on the number of factors. After projecting onto \(A^{r-1}\), the kernel in the final copy of \(A\) is normal there. If trivial, the last coordinate factors through a surjection \(A^{r-1}\to A\). The images of the coordinate factors commute and are normal in \(A\), so exactly one maps onto \(A\), by an automorphism. This repeats a projection kernel. The kernel in the last copy must therefore be all of \(A\), proving the induction. Applying this to \(K'\) yields

\[
          \rho(K')=A_p^{24},\qquad
          \rho(\Gamma)=P_p:=s^{-1}(J)\subseteq W_p.
\]

In particular the 24 alternating factors can act independently inside a *single* flag action.

## Counting epimorphisms on the full flag set

Let \(E_p\) count the epimorphisms \(\Gamma\to P_p\) in its specified permutation representation whose finite vertex groups act freely and whose flag stabilizer is normally generated by its peripheral returns. The latter uses the first return of \(b^{-1}t\) in each cycle, as in the [sphere criterion](mother-group-permutation-coordinates.md#the-exact-sphere-subset). Simultaneous relabelling of the flags identifies two such epimorphisms precisely when they differ by conjugation in \(N_p=N_{S_{24p}}(P_p)\). The centralizer is trivial. A centralizing permutation must preserve the support of each single alternating coordinate and centralize \(A_p\) on it. Hence the number of resulting oriented types is exactly \(E_p/|N_p|\).

The terminal term of the derived series of \(P_p\) is \(A_p^{24}\), because it is perfect and the quotient \(J\) is solvable. Its orbits are the 24 natural blocks. Every normalizing permutation preserves this partition, so \(N_p/A_p^{24}\) embeds in \(\mathbb F_2^{24}\rtimes S_{24}\). In particular

\[
             1\le[ N_p:P_p]\le 2^{24}24!/192 .
\]

Let \(S_n\) count unoriented sphere triangulations. The recoverable encoding and the two possible orientations give

\[
             S_n\ \le\ E_p/|N_p|\ \le\ 2S_{2p}
             \quad\text{for the prime chosen from }n .
\]

The right inequality holds for every prime \(p\ge7\). Thus \(\limsup_n(\log S_n)/n=\infty\) if and only if \(\limsup_{p\ {\rm prime}}p^{-1}\log(E_p/|P_p|)=\infty\), taking \(\log0=-\infty\). The size of \(P_p\) is the scale of *one* relabelling orbit in this formula.

## Counting on one block with six words

There is a smaller search space for the same lower-bound question. Choose one of the four base edges as a tree. Identify its matching with the identity by labelling the opposite shore accordingly. The other three matchings form an ordered triple in \(S_p^3\), giving \(\theta:K=F_3\to S_p\). Normalize the fourth matching as \(x_3=1\). Count labelled triples \(x_0,x_1,x_2\) generating \(S_p\) for which the following six-word test passes, and call the count \(T_p\).

Use a right action, and orient the free generators so crossing from black to white by colour \(i\) and returning by colour \(j\) spells \(w_{ij}=x_i x_j^{-1}\). Put \(U=\operatorname{Stab}_{F_3}(1)\), retaining the generators here as formal free letters. For every \(i<j\) and every cycle of \(w_{ij}\) on the \(p\) sheets, let \(d\) be the length of that permutation cycle and choose a word \(v\) taking sheet 1 to a point on it. Form the quotient

\[
 U\,\big/\,\langle\!\langle v w_{ij}^{\,d}v^{-1}
                 : i<j,\ {\rm one\ return\ per\ cycle}\rangle\!\rangle_U .
\]

Require this group to be trivial. To verify the test, lift \(D\) by the three permutations. Its fundamental group at the chosen sheet is \(U\). A two-colour circuit travels once around the dual polygon of a primal edge. Attaching all these polygons adds exactly the displayed relations. This gives the same fundamental group as the vertex-truncated triangulation in the sphere criterion, so triviality is necessary and sufficient, including for inputs whose vertex links have not been prescreened.

Simultaneous \(S_p\)-conjugation on these triples is free, since the three permutations generate \(S_p\). Its orbits are the covers of the named two-shore graph up to isomorphism. A connected four-coloured triangulation admits at most 24 proper vertex colourings (the colours on one tetrahedron propagate) and at most two choices of black shore. With colours, shore and tetrahedral gluing fixed, the named graph is determined. Conversely it determines the gluing. Therefore

\[
                    S_n\ \le\ T_p/p!\ \le\ 48 S_{2p}
\]

for the encoded prime, with the right inequality valid for every prime \(p\ge7\). For the first inequality every input can be decoded from its output, independently of the chosen chamber labels. Consequently it suffices, and along a subsequence is necessary, to find \(p!\exp(p f(p))\) labelled triples passing the six-word test with \(f(p)\to\infty\). This includes the cost of forgetting the covering map. It leaves the frequency of actual normal generation as the outstanding estimate.
