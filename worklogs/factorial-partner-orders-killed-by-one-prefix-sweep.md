# A fixed prefix sweep kills a factorial family of partner orders

Take the positive cycle-word model with generators \(x_s\) indexed by a circular row. For a permutation \(B\), let \(W(B)\) consist of one positive word listing the letters around each cycle of \(B\), in order. Permutations compose right to left. We give \(m!\) distinct involutions \(T\) on \(n=4m+1\) numbered sites for which a single fixed noncrossing permutation and a single fixed nested chain give the trivial group. Both witnesses are independent of the permutation encoded by \(T\). Of the nested chain only \(m\) cuts need to be retained.

List the sites in the order
\[
 0,\ L_1,\ldots,L_m,\ u_1,r_1,v_1,\ u_2,r_2,v_2,\ldots,u_m,r_m,v_m .
\]
Fix \(0\). For any \(\pi\in S_m\) take the transpositions \(E_i=(L_{\pi(i)},r_i)\) and \(D_i=(u_i,v_i)\), and let \(T\) be their product. The involution reads back \(\pi\) from the sites \(r_i\). Let \(U=\prod_i D_i\). Its disjoint short chords make it noncrossing. Let \(A_i\) be the prefix from \(0\) through \(r_i\), inclusive. Write \(K_A\) for the forward cycle on \(A\) fixing every other site. Then
\[
 \left\langle x_s\ \middle|\ W(T),\ W(UT),       W(K_{A_i}T)\quad(1\le i\le m)\right\rangle=1.
\]
In particular the same holds on adjoining the full-cycle family \(W(KT)\). Each \(K_{A_i}\) is noncrossing, and the \(K_{A_i}\) occur along one increasing chain from the identity to \(K\) in transposition distance.

## Reading one prefix

The relations \(W(T)\) kill \(x_0\) and identify the two ends of every transposition as inverse letters. For a prefix \(A\) keep only those transpositions with both ends in \(A\). Attach their untwisted edge bands to a disk in numerical cyclic order. After using \(W(T)\), the nontrivial candidate words of \(W(K_A T)\) are precisely its oriented boundary words, recording a band letter for one side of a band and its inverse for the other. To check the reading, a pair wholly outside \(A\) gives its old inverse-pair relation. From its inside end a pair meeting \(A\) once jumps to the outside end and then to the numerical successor of the inside end. Its two consecutive letters cancel. A completed band jumps across and takes the numerical successor there, exactly the boundary return. The dummy site contributes the identity. The case where no completed band survives gives the boundary of a disk and the empty word.

For every subset of complete pairs \(\{E_i,D_i\}_{i\in I}\), this band surface has one boundary component. Indeed core loops based in the vertex disk form a basis of its mod-two first homology, and two distinct loops intersect modulo two precisely when their ends alternate. Each \(D_i\) crosses just \(E_i\), irrespective of \(\pi\). Thus the intersection matrix in the two types of loops is
\[
  \begin{pmatrix}H&I\\ I&0\end{pmatrix},
\]
which is nonsingular for every \(H\), including the empty case. On a connected orientable surface with boundary, the radical of the intersection form has dimension one less than the number of boundary components. Equivalently, capping the boundary kills exactly the span of its boundary classes, which have their one sum relation, and gives a nonsingular form on the resulting closed surface.

## Killing all letters

The words of \(UT\) include both singleton letters of each \(D_i\). Set all these letters to the identity. Just before \(r_i\) the only completed pairs are \(E_j,D_j\) for \(j<i\). Their band surface has one boundary component. Including \(r_i\) attaches the orientable band \(E_i\) with both ends on that component. The boundary splits in two; each new boundary word traverses the new band exactly once. All its other letters come from earlier completed pairs. Induction using either boundary word sets \(E_i=1\). This proves triviality in the group itself, with no homology-sphere inference.

The \(m\) cuts are independent even as nonabelian relations. Orient \(L_{\pi(a)}\) positively on \(E_a\). In a prefix containing both \(E_a,D_a\), the return starting at \(L_{\pi(a)}\) reads three consecutive sites
\[
                 L_{\pi(a)},\quad v_a,\quad r_a
\]
and continues at the forward successor of \(L_{\pi(a)}\). After setting the guard letters to the identity this reads \(E_a E_a^{-1}\). The remaining site \(u_a\) reads a guard and continues at the successor of \(v_a\). Deleting these four sites therefore has exactly the effect of deleting this complete pair from the numerical circle and from the band diagram. One-ended pairs also read the empty word as above. At the prefix through \(r_i\), only the band \(E_i\) is left after these deletions. Its annulus has boundary words \(E_i\) and \(E_i^{-1}\). At the full circle every pair is complete and all boundary words disappear. Consequently if just the prefixes indexed by \(J\subseteq\{1,\ldots,m\}\) are retained alongside \(W(T), W(UT), W(KT)\), the group is **exactly free on the letters \(E_i\) for \(i\notin J\)**. This uses none of the other prefix relations in reducing the words at \(i\).

There is also a realization of the \(D\)-erasure by the opposite star sweep. Grow the numerical suffix from the fixed dummy site. When the entire right block and no left sites are included, the completed bands are exactly the noncrossing \(D_i\). Their planar band surface has boundary words killing every generator: each short band cuts off a one-letter boundary. Thus the full forward and backward star sweeps work uniformly on the same \(m!\) involutions.

## Geometric cost required from the forward sweep

The [two independent filling systems](four-independent-face-systems-on-doubled-partner-words.md) give a linear-size construction for a fixed number of individually supported systems in the specified layout. The theorem above uses a growing chain. Substituting its algebraic relators for physical disks without charging their simultaneous material realization would invalidate the count. On this factorial family the only forward events that need actual killing words are the \(m\) splits at \(r_i\). Each is immediately followed by the completion of its private \(D_i\), which merges the two boundary components back to one. A relative realization of these splits and the opposite fixed \(U\)-system in \(o(m\log m)\) tetrahedra, retaining the numbered row up to \(\exp(O(N))\) readings at size \(N\), would give the desired sphere bound. The factorial stock and the cancellation argument above are unconditional. An improved material cost for this sequence of split–merge pairs does not follow from the number of events.

The [direct check](verify_factorial_prefix_partners.py) enumerates the raw positive-word orbits, cancels inverse letters from one-ended pairs, and tests the inductive split relation for each permutation in the requested range.
