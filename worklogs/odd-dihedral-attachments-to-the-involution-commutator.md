# Odd dihedral attachments to the involution commutator

Use the coordinates of the [free product decomposition of the matching returns](free-product-decomposition-of-the-matching-returns.md). The fixed permutations are $U=PhP$ and $V=P$; the labelled involution is $J$. Composition is rightmost first. Write
$$
 c=JV,\qquad Q=J(UJ)^2J(UJ)^{-2}=[JUJ,U].
$$
This $c$ is the inverse of the one in the [folded periodic quotient](folding-the-periodic-quotients-for-partial-matchings.md). We construct $c$ with $c^3=Q$ and $JcJ=c^{-1}$, setting $V=Jc$ afterwards. The attachment below supplies one $J$-invariant $Q$-cycle for every pair of exchanged $Q$-cycles of the same **odd** length in a core. It gives an exact tree test on the core sites alone.

## A pendant on exactly the boundary length

Let $\ell$ be odd, including $\ell=1$. Add sites $D_i$ indexed by $\mathbb Z/\ell$ and put
$$
                 J D_i=D_{-i},\qquad U D_i=D_{1-i}.
$$
Then $UJ$ adds one and $Q$ subtracts four. Thus $Q$ is one cycle, $J$ has one fixed site, and $U$ has $(\ell+1)/2$ cycles. The cycle-incidence graph of $U,J$ is a tree: its $\ell$ edges connect $(\ell+1)/2$ vertices of each type since $UJ$ is full. In the point stabilizer, filling the first returns of $U,J$ already kills the whole group. Indeed choose one arrow retained at each transposition to reach its other site. Its partner is the inverse after filling that cycle, and every fixed arrow is filled. The retained arrows form an ordinary tree by transitivity and their count $\ell-1$. Adding the $Q$ returns preserves triviality. In particular the pendant contributes a trivial factor in the linked free product criterion. Its only triple event joins its new component to the component of the exchanged core pair.

Choose one of the exchanged core cycles and name it $A_i$ with $Q A_i=A_{i-4}$. Name its partner by $B_i=J A_{4-i}$; then $Q B_i=B_{i-4}$ since $JQJ=Q^{-1}$. For phase zero put
$$
             cD_i=A_i,\qquad cA_i=B_i,\qquad cB_i=D_{i-4}.
$$
This is one $J$-invariant $3\ell$-cycle, $c^3=Q$ and $JcJ=c^{-1}$, as is seen on all three lists. Its $V$ edges pair $D_i$ with $B_{4-i}$ and reflect $A_i$ to $A_{4-i}$. Thus $V$ has one fixed site on this triple, the same number as $J$. Any phase $\delta$ in $cD_i=A_{i+\delta}$ is obtained by using $A_{i+\delta},B_{i-\delta}$ in place of the two core lists. Interchanging which of the two original cycles is named $A$ gives the other cyclic order of the three banks.

## The exact tree test after suppression

Make a graph with one vertex per cycle of $U$ on the core sites. A transposition of $V$ with endpoints on distinct $U$ cycles joins those vertices; keep loops and repeated edges if the indicated endpoints give them. Include all ordinary core edges outside the listed attachments. For the chosen cycle pair add the following edges, once per two-element orbit of each displayed reflection:
$$
 \begin{array}{c|c}
 \text{endpoints on the original lists}&\text{reflection on the index}\\ \hline
 A_i,\ A_{r(i)} &r(i)=4+2\delta-i\\
 J A_i,\ J A_{s(i)} &s(i)=1+2\delta-i.
 \end{array}
$$
Ignore fixed orbits. With several disjoint pendants do this independently at each pair. **The full $U,V$ cycle-incidence graph is a tree exactly when this graph on the core is a tree.** Equivalently $UV$ is full and $|U|+|V|=n-1$ exactly in this case.

To check the second row, $V$ joins $D_i$ to $J A_{i+\delta}$. A transposition of $U$ on $D_i,D_{1-i}$ therefore gives a length-two path between the vertices at $J A_{i+\delta},J A_{1-i+\delta}$, if the $V$ transpositions have been represented by edges. The unique $U$-fixed pendant site contributes one dangling edge, which can be pruned. The first row is just the direct $V$ matching on $A$. In the bipartite incidence graph, suppressing a transposition vertex on the $V$ side gives its edge; a $V$ singleton is another leaf. All pendant vertices are accounted for, so suppression and pruning preserve both connectedness and cycle rank. The new graph adds $\ell-1$ edges per pair, even when some of the endpoints already belong to the same core $U$ cycle.

Pulled onto the common index set by $J$, the two reflections differ in centre parameter by three, independently of phase. Their product is a translation by three. If $3\nmid\ell$, the alternating diagram of the two matchings on these indices is a single spanning path. If $3\mid\ell$, it consists of one path and one alternating circuit: modulo three both reflections fix the same residue class and exchange the other two, and the translation visits each entire residue class. Parallel copies of a transposition shared by both matchings count as a two-edge alternating circuit when it occurs. This description of the paired positions is separate from the graph test, which uses the actual core $U$ vertices of $A_i$ and $J A_i$.

[Direct permutation and tree-suppression verification](verify_odd_dihedral_attachments.py)
