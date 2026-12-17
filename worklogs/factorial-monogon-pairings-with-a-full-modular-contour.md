# Factorial monogon pairings with a full modular contour

For \(t\geq 1\) there are at least \((3t)!\exp(-O(t))\) inequivalent diagonal [two-cusp parameters](two-full-cusps-with-complementary-modular-maps.md) in degree proportional to \(t\) that have a single cusp in each half, two planar mixed charts and full rank in one internal system. These are conditions on the actual Schreier action. The count is before the final stabilizer test. It includes arbitrary, recoverable choices of vertex partners.

## Keeping a single contour while matching sockets

Work on a single cycle traced through \(2m\) sites, with two ports \(I_i,J_i\) at site \(i\). Initially, the sites have the individual connections \(I_i J_i\). To match \(i,j\), replace their two connections by \(I_i I_j\) and \(J_i J_j\). In either orientation of the current cycle, record which of the two ports is met first at each unpaired site. Suppose two consecutive sites have the same direction. For \(m\geq 2\), at least \((m-2)!\) complete matchings yield a single final cycle.

Reserve the two consecutive sites. Pairing two other sites with the same direction leaves one cycle. Indeed cutting their connections leaves two paths, and the new pairs of like ports join the paths into a single circuit. The reserved sites stay consecutive and either both reverse direction or neither does. With \(2s>4\) unused sites there is a direction class containing at least \(s-1\) unreserved sites. Choose one site in a largest class by a fixed rule and vary its mate within that class, giving at least \(s-2\) branches. Use deterministic starts, orientations and tie-breaking throughout. The final matching recovers the branch at each step. With four sites left, some matching preserves a single contour whenever the four directions do not alternate. To check this last assertion, if two adjacent sites and their complement pair both have equal directions, join those pairs. If exactly three of the four have the same direction, use the matching of cyclically opposite sites. The all-equal case is included in the adjacent-pair rule. Two of each direction in nonalternating order have equal adjacent pairs. Multiplying the branch counts proves the bound.

Two sites on distinct circuits can always be matched to merge the circuits, by the same cut into two paths. Both operations concern the actual circuit, including its possible reversals at earlier steps.

## An explicit stock at all sizes

Fix the six-vertex plane trivalent tree with a loop at each of its four leaves. More precisely its non-loop edges form a tree with two trivalent internal vertices and four leaves; adding the four loops makes the leaves trivalent. Its rotation \(a\) is the product of consecutive triples on darts \(0,\ldots,17\). Use the edge involution
\[
 b=(0\ 6)(1\ 9)(2\ 3)(4\ 12)(5\ 15)(7\ 8)(10\ 11)(13\ 14)(16\ 17).
\]
The face permutation \(f=ba\) has monogons at \(7,10,13,16\), in that naming order, and the outer face
\[
  (0,9,11,1,3,12,14,4,15,17,5,2,6,8).
\]
Use one root copy and \(t\) pairs of copies. In the root copy reflect the 14-face by \(k\mapsto 2-k\) on its cyclic indices. Between the members of each pair of copies exchange their 14-faces by the same formula. These assignments fix \(r\) away from the monogon darts. A matching of monogons specifies the rest of the involution \(r\) that reverses \(f\).

Put \(q=a r b\), as in the two-cusp inversion. At each unassigned monogon \(i\), an unknown \(r\)-edge has a port at \(i\) and an unknown \(q=b f r b\)-edge has a port at \(bi\). Call these \(I_i,J_i\). A monogon match \(i,j\) inserts precisely the two like-port connections above. Before these choices the root contains two fixed tips, the paired copies contain none. Connect the tips by a temporary edge. With all sockets connected individually, tracing the prescribed permutations gives one circuit in the root and one in every pair of copies. Up to choice of cyclic start and direction the sequences of crossings on those circuits are
\[
 (1_I,0_I,2_J,3_J),\qquad
 (5_I,4_I,0_J,1_J,7_I,6_I,2_J,3_J).
\]
Here the subscripts record a direction consistently, and the two copies in a pair use consecutive local socket numbers zero through seven. Join socket 3 of the root to socket 0 of the first pair of copies; then join socket 7 of each pair to socket 0 of the next. These \(t\) matches merge the \(t+1\) circuits. The two reserved root sockets 1 and 0 still occur consecutively with the same direction. There remain \(6t+4=2m\) sockets, so the lemma supplies \((3t)!\) completions. Removing the temporary edge gives one alternating path and hence a full cycle of \(q r\).

Each half now has \(d=18(2t+1)\) darts and genus \(g=(d+6)/12=3t+2\). The two mixed charts are the original plane chart \((b,a)\) and its mirror. Cutting along the internal reflection \(r\) gives that same plane chart thickened into its components, with disk regions capped. Thus this internal system has rank \(g\). Equivalently, in a full cusp labelled \(h(i)=i+1\) with \(r(i)=k-1-i\), it is the phase \(k-1\) system. One way to see the cut identity is to use the doubled cusp disk: the chords of its reflection divide it into disks, each joining one original digon interval to a reflected triangle interval. Their incidence graph has rotations \(b,a\). The one returning interval with fixed endpoints adds a disk neighbourhood. The rank of the closed cut curves equals \(g\) minus the total genus of these complementary regions. The other phase \(k\) is a separate requirement.

For recovery, mark the \(t\) prescribed monogon matches in the construction. This costs at most an exponential factor in the degree. The singly reflected 14-face identifies the root, and the paired 14-faces identify the remaining pairs of copies. The marked matches order them in a rooted path. Each 18-dart copy then has only constantly many possible namings. The normalized two-cusp action determines the chart and its involution: choose the parity block, one modular half and a first dart on its cusp, and apply the inverse formulas in the linked two-cusp construction. These root choices cost at most polynomially in the degree. The resulting combined loss is \(\exp(O(t))\), giving the stated bound. Unbounded logarithmic rate here applies to these partially tested actions.

## The remaining test at the first tile

At \(t=1\), of all 945 completions of the fixed chain, 272 give full contours. Each has rank five at phase \(k-1\). Their other internal ranks are 2, 3, 4 and 5 with multiplicities 30, 118, 82 and 42 respectively. Among the 42 with both ranks five, the abelianizations computed from the original six words are \(\mathbb Z\oplus C_4\) in 32 cases, \(\mathbb Z\oplus C_{10}\) in eight, and \(C_4\oplus C_8\) in two. Thus this tile has no sphere among the tested completions. The all-size counting lemma isolates the partner choices that the remaining nonabelian condition must preserve. The [verifier](verify_modular_socket_chain.py) exhausts this tile and directly checks greedy completions through genus 38.
