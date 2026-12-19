# Two-colour switches at fixed degree in the three-phase mother

A noncrossing transposition in the three-phase action can change the underlying four-colour Schreier table at fixed degree. The criterion below tests both the new contour and the nonabelian filled stabilizer. On an explicit family the moves can be applied in any order on independent triples of names. The resulting charts distinguish binary necklaces.

## The two changed matchings and the full-contour test

Use right path products in the [three-phase presentation](three-phases-give-a-full-contour-in-the-two-word-mother.md). Impose only the identity permutation \(UBR=1\). All its based lifts then die and we can use \(U=R^{-1}B^{-1}\) in the coarse free group. Change basis to
\[
 P=V,\qquad Q=B^{-1}V,\qquad S=B^2R,\qquad K=P^{-1}SPS^{-1}.
\]
The remaining first-return word systems are \(P,Q,S,QK\), up to conjugacy. Indeed \(UVR\) is conjugate to \(Q\), and \(VUR=P S^{-1}Q P^{-1}S\) is conjugate to \(QK\). In particular \(B=PQ^{-1}\), \(R=(PQ^{-1})^{-2}S\).

Use sites \((i,h)\), with \(i\) a name and \(h\in\mathbb Z/3\) a layer. Let \(P\) advance the layer without changing the name, and let \(S\) act separately by \(s_h\) in layer \(h\). The primary table uses \(Q=1\). Its four matchings from black names to white names are \(I,s_0,s_1,s_2\), with \(I\) the identity. A circuit of colours \(A,D\) follows the black-name permutation \(AD^{-1}\), going forward on \(A\) and backwards on \(D\). Filling the six circuit systems gives the primary filled stabilizer. Assume the table is connected, its three-colour residues are planar, and its contour \(R_0=PS\) is full.

Let \(q\) transpose distinct \(u,v\) on layer \(j\) and fix every other site. The old commutator acts there by \(s_{j-1}s_j^{-1}\). When \(u,v\) occur in one such cycle, the temporary choice \(Q=q\) splits that commutator return noncrossingly. It preserves a pass by the [nine-return decomposition](planar-interpolations-over-the-three-phase-full-contour.md). Now take its numerical contour \(R_1=(Pq^{-1})^{-2}S\) as the contour of a *new primary table*, with the same \(P\) and
\[
 S_1=P^2 R_1=(P^2qP^{-2})(PqP^{-1})S.
\]
The two conjugates transpose \(u,v\) on layers \(j+1,j-1\), respectively. Thus the new primary table **interchanges the images out of the two black names** in both \(s_{j+1}\) and \(s_{j-1}\). It leaves \(I,s_j\) alone. Re-extracting the primary table requires a separate filled-group test, provided below.

As permutations,
\[
                       R_1=q(P^{-1}qP)R_0 .
\]
Hence \(R_1\) is full **if and only if** the pair \(u,v\) in layer \(j\) and the pair \(u,v\) in layer \(j+1\) alternate around the cycle \(R_0\). Cutting by either transposition separates the old cycle into its two intervals, and the second joins them precisely in this case. This condition is separate from the noncrossing condition on \(K\).

## A direct groupoid calculation for a single switch

Say two colours have a *contact* if their common circuit through black name \(u\) also visits black name \(v\). Switching the images at \(u,v\) in colour \(C\) splits each incident circuit with contact and merges the two incident circuits without contact. In particular it toggles each of the three contacts involving \(C\). The tests require distinct **colours**. Two matchings may have coincident edges.

Suppose \(C\) has contact with \(A,B\) and no contact with the remaining colour \(D\). Switching \(C\) preserves the filled loop group and planarity of the three-colour residues. This is the direct \(\rho_2\) move. Here is a presentation proof.

In the old \(A,B,C\) residue the altered component gains two faces. After deleting two \(C\) edges it has at most two components, since each edge lies on a two-colour circuit and hence no edge was a bridge. The capped rotation system is orientable. Its Euler characteristic increases from 2 to 4 at fixed numbers of vertices and edges, forcing exactly two planar components after switching. Call them \(L,R\), containing \(u,v\) respectively. Both changed edges connected the two parts before the switch and stay within the parts afterwards. In either of the triples \(C,A,D\) and \(C,B,D\) one face splits and one merges. Its affected component stays connected. Otherwise every old circuit crossing the proposed cut on one changed edge would also need to cross on the other, contrary to the two distinct old \(C,D\) circuits. Its Euler characteristic therefore stays 2. The triple without \(C\) is unchanged.

In a planar three-colour component all facial words kill its loop group, as follows by contracting a primal spanning tree and eliminating the dual tree. Contract these \(A,B,C\) components in the full path groupoid. In the new graph remove the switched \(C\) edges from the tracing of the two old \(C,D\) circuits. The remaining paths go from the **old white head** of each removed edge back to its **old black source**. Call them \(M:R\to L\) and \(N:L\to R\), reading \(C\) positively and \(D\) negatively. The new switched \(C\) edges contract to identity paths. The merged facial word is therefore \(MN\), up to changing its basepoint. All other facial rows in the contracted graph retain their old directed edges. In particular there is a path between \(L,R\).

Adjoin an arrow \(e:L\to R\) defined by \(eM=1\). Contract this tree arrow. The two objects have now been identified and the two relations give \(M=N=1\). These are precisely the two old facial rows after contracting the old \(A,B,C\) component. This proves the isomorphism by reversible changes of presentation and also proves connectedness of the new graph.

## Two tests on the four contacts

Form the binary \(2\times2\) matrix of contacts with rows the unchanged pair \(I,s_j\) and columns the changing pair \(s_{j+1},s_{j-1}\). Either of the following suffices for the new primary table to have the same filled group and planar residues.

1. The matrix has three ones. If the changing pair has contact, switch first the column with sum one. Otherwise switch first the column with sum two. Its number of contacts among the other three colours is exactly two. This first direct move toggles the contact between the changing colours, leaving the other column's contacts with the unchanged colours intact. The second switch also has exactly two contacts. The total number of bicolour circuits increases by two.
2. The matrix is a permutation matrix and at least one of the two within-pair contacts holds. If necessary switch the *unchanged* pair instead. This gives the desired table after swapping the two black names, because this relabelling switches all four matchings. We can therefore assume the pair actually switched has contact. Switch either of those colours first. It has two contacts, so this is a direct move.

For the second test it remains to justify the other switch. Comparing the initial and final states, every three-colour residue experiences, up to a black-name swap within that residue, a *single* switch with one contact and one noncontact among its two other colours. One of its two incident circuits joins and one splits. The affected component stays connected by the same crossing argument as above. Its two distinguished black names were already in one component, so even the optional black-name swap leaves its partition into components unchanged. Each affected residue stays planar, and the full graph remains connected because it is the union of connected residue components on the original vertex sets. The contact of the switched pair in the final state is still present: their relative permutation is conjugated by \((u\ v)\). Each cross contact has toggled, leaving one in each column. Starting from the final table and undoing the second switch thus gives a **direct** two-contact move back to the intermediate table. Both endpoints have the same filled group. The total circuit count stays fixed. This reversibility concerns the primary tables. At a fixed layer the original commutator contact toggles, so undoing the double switch need not itself be a forward noncrossing split.

## Independent switches in one full contour

For a single module on names \(0,1,2\) take
\[
       s_0=(1\ 2),\quad s_1=(0\ 1),\quad s_2=(0\ 1\ 2).
\]
At \(j=2\) use \((u,v)=(1,2)\). Ordering rows as \(s_2,I\) and columns as \(s_0,s_1\) gives the matrix with rows \((0,1),(1,0)\). The changed pair has contact. The required commutator contact \((s_1,s_2)\) holds. The double switch gives \(s_0=I,\ s_1=(0\ 1\ 2)\), with \(s_2\) unchanged. In both states \(s_0s_1s_2\) is full, which is equivalent to the alternation test since the starting contour is full. The seed is planar in each triple, and its six circuit families kill its stabilizer; direct Tietze elimination on its seven free generators is reproduced in the [verifier](verify_three_phase_two_colour_switches.py).

Take \(k\) copies, with \(k\ge1\), and cyclically redirect the heads of their \(s_2\) arrows out of name \(0\) to name \(1\) in the next copy. This joins \(k\) full contours to one. Any original \(s_2,D\) circuits through the cut arrows splice into one circuit through the copies in ring order. Every other circuit stays local. In particular the contact data of two names in a single copy are unchanged. Removing a single arrow from a passing planar-residue core preserves its filled group with all rows avoiding that arrow imposed: the three open face paths are equal by the other faces of their pairwise planar residues; restoring the arrow only defines it. After joining these open simply connected pieces on a ring, the extended face for any other colour kills its loop generator. The planar triple residues containing the seam have also been joined along that one edge from each cut component. Their two affected facial cycles join across all copies, giving Euler characteristic 2 for each joined residue component. This is the [open-core ring calculation](planar-interpolations-over-the-three-phase-full-contour.md).

The cuts use a colour that the switches leave alone. Consequently, for *every subset* of the modules we obtain the same graph by first switching exactly that subset locally and then closing the ring. In particular every intermediate contour is full and the allowed forward switches may be taken in any order. The orbits of \(\langle s_0,s_1\rangle\) recover exactly the modules in both local states. The \(s_2\) arrows crossing these modules specify their directed cyclic order when \(k>1\). The restriction of \(s_0\) to each module reads its bit. There are therefore at least \(2^k/k\) inequivalent ordered four-colour tables on \(3k\) names, all obtainable at one degree from one initial table. Allowing a rotation of the inner ternary grading in the outer mother costs at most a factor of three. This example supplies one independent bit per module.
