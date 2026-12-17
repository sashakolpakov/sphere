# The spacer clock genus and the number of direct height comparisons

In the [opened double-switch template](planarity-and-registered-heights-for-all-paired-spacer-switches.md), close the spacer seams by **any** permutation \(K\) of the \(4h\) spacer terminals. Keep the other table permutations \(D,A_{\rm tab}\), the ordinary three-site rotations and the two switches per matched pair. The resulting 15-square table is defined for every \(K\); its old identity \(D^2=MK^{-1}F\) used the original giant successor. Use ordinary function composition in the following terminal formulas. Let \(M\) interchange the source and target terminals of each physical station, keeping its bank and numerical index. Put
\[
 k=c(K),\qquad b=\#\operatorname{Orb}(K,MKM),\qquad
 J=KMK^{-1}M,\qquad a=c(J).
\]
Here \(c\) counts permutation cycles.

**Joint genus.** Both individual cuts pass for every \(K\) and every bipartite station matching \(p\). The sum of the genera of the joint components is
\[
                 \frac{4h+2b-2k-a}{2}.
\]
In particular any proposed spacer permutation can be screened using two permutations on \(4h\) elements. For arbitrary \(p\) the bankwise map of the open template takes each terminal to its actual numerical position. It therefore also respects every new \(K\)-gluing. This gives the same based charts as the identity matching whenever the common completion exists.

To verify the formula, in the order \(s_L,s_R,t_L,t_R\) number the four terminals \(0,\ldots,3\), so \(M(j)=j\mathbin{\rm xor}2\). The six local boundary partitions in the preceding worklog have the following blocks, displayed only once per type. Include all four simultaneous translates by xor \(0,1,2,3\) in the low two bits. The abbreviations L and R for the *ends* of a strand in the previous transfer do not appear in these numbers, which refer directly to terminal indices in the verifier.

| Graph | Representatives of the terminal blocks | Interior components, total and marked |
|---|---|---:|
| \(c_1\) | \((0,4)\) | (292,292) |
| \(c_3\) | \((0),(4)\) | (304,304) |
| \(f_1\) | \((0,8),(4,12)\) | (298,292) |
| \(f_3\) | \((0,4),(8,12)\) | (326,304) |
| Joint | \((0,16),(4,10,14,20,26,30)\) | (50,22) |
| Face | \((0,16),(4,14),(8,24),(20,30)\) | (106,78) |

Join the right half of each row to the left half using the same \(K\) on the physical terminals. For the Joint row, the marked block retains the two through-permutations \(K,MKM\) on its terminal names, giving \(b\) glued components. In the Face row the straight marked through-strand gives \(k\) cycles. The other marked blocks turn at their respective ends by \(M\); their alternating walk is \(KMK^{-1}M\), giving \(a\) cycles. The two cut component counts are \(292h+k,308h\), all marked. Their total face counts are \(298h+2k,330h\), with respectively \(292h+k,308h\) marked. Since there are \(946h\) vertices and \(660h\) edges, both individual cuts are planar with one exposed face per component. For the joint map the number of components is \(22h+b\), the number of faces is \(78h+k+a\), and there are \(638h\) port edges. Euler's formula gives the stated genus.

## Signed height ends in each face

Write \(L_i\) and \(R_j\) for numerical station names, with \(L_i\) matched to \(R_{p(i)}\). Use the ordinary roles \(Q,A,R\) at phase 2 in the following lists; a subscript \(L\) or \(R\) indicates a station, not a role. To read one contracted frontier disk containing a spacer height, follow one cycle of \(J\). At each position \(u\) append the row below, followed by \(G_v^+,G_{Mv}^-\), where \(v=K^{-1}Mu\) and \(G_v\) is the actual height band for spacer \(v\).

| \(u\) | Ordered real ends |
|---|---|
| \(s_{L_i}\) | \(Q_{R_{p(i)}}^+, A_{R_{p(i)}}^-, A_{R_{p(i)}}^+, R_{R_{p(i)}}^-\) |
| \(t_{L_i}\) | \(Q_{L_i}^+, A_{L_i}^-, A_{L_i}^+, R_{L_i}^-\) |
| \(s_{R_j}\) | \(R_{R_j}^+,Q_{R_j}^-\) |
| \(t_{R_j}\) | \(R_{L_{p^{-1}(j)}}^+,Q_{L_{p^{-1}(j)}}^-\) |

Indeed the xor-1 forward seam arrival at \(u\) emits the displayed real ends and exits backwards at \(Mu\) on side xor 3. After crossing backwards by \(K^{-1}\), the arrival at \(v\) emits the two spacer ends and exits forwards at \(Mv\) on side xor 1. Crossing \(K\) now gives \(Ju\). The two other local seam-arrival types contain no height ends. The [finite checker](verify_arbitrary_spacer_seam_returns.py) follows the exact square and slot rotation in the 22-site template, switching poles only at \(E,3,7\). It verifies these sixteen exits, the six terminal partitions and direct gluings at five sizes.

In particular the two ends of \(G_v\) lie in the \(J\)-cycles of \(MKv\) and \(MKMv\). If \(U=KMK^{-1}\), the two fixed-point-free involutions \(U,M\) form alternating circuits. Each such circuit has two \(J=UM\) orbits, one for each parity. The two ends of \(G_v\) occur in opposite parities of the same circuit: \(Kv\) and \(KMv=U(Kv)\) are in opposite parities, and \(M\) reverses both. This includes a circuit made of two parallel edges.

## Counting simultaneous direct caps

Fix \(K\) and the number of stations. Consider one-band unit caps of a phase-2 \(Q\) or \(R\) height and two-band caps comparing that height to a single spacer. Assume the caps are simultaneous embedded normal curves on the contracted height disks. If selected caps of these types directly identify the partners of \(r\) distinct left stations, the number of possible completed input matchings is at most
\[
                         C^h (h-r)!
\]
for an absolute \(C\). The number of recoverable partial matching records themselves is at most \(C^h\).

Keep one witness per selected station; remove all other curves. Name each real end by the known numerical station \(i\) or \(j\) occurring in the **first column** of the displayed table. With those names, every disk order is fixed once \(K\) is specified, independently of \(p\). Mark the real ends and the used spacer lanes, and mark the roles and signs. The sum of the spacer multiplicities is at most \(h\); distributing the lanes among the \(4h\) named bands costs at most \(\binom{5h}{h}\) choices. Ordered lane positions at one end determine their pairing with the other end by the strip orientation. On each fixed cyclic disk encode the disjoint turns by a noncrossing matching of the marked ends. Their total cardinality, counting multiple lanes, is \(O(h)\), so the product of the Catalan costs is \(C_1^h\). For a unit curve follow its one disk arc. For a comparison follow its arc, its named spacer lane and its other arc. Each traversal joins the two independently named real ends of the same actual height. The table gives \(i,p(i)\) from these two ends in either orientation and for either physical member of the pair. This recovers the partial matching; the remaining stations admit at most \((h-r)!\) extensions. Boundaries on other disks or a triangulation of the cap disks are unnecessary in this encoding. The argument uses the direct height comparisons and leaves comparisons derived by combinations of state and height words unrestricted.

The same bound holds for a wider class of simultaneous height polygons of total length \(O(h)\). Treat the bands of \(G,A\) as known: in the lists above the two \(A\) feet of one true physical height are at the same known numerical station. Suppose that, after some matched pairs have been reconstructed, a selected boundary circle crosses bands of exactly one *unreconstructed* pair, and these crossings have nonzero total degree from the numerical left bank to the numerical right bank. The circle may also traverse known pairs any number of times. If \(r\) successive reconstructions exist by this rule, at most \(C^h(h-r)!\) completions are possible; the constant also depends on the total-length coefficient.

Cut the circle into walks between consecutive unreconstructed-band crossings. If all these known walks have their two endpoints on the same numerical bank, the crossings alternate from left to right and right to left. Their total degree would vanish. Mark a known walk whose endpoints have opposite banks. It directly connects two numerical names of the desired matched pair. Distinct elimination steps have distinct witnessing circles since a circle has no unreconstructed crossing after its last pair is read. Hence marking all the chosen walks, including which lane feet are starts, interiors and stops, costs \(O(h)\) bits on the old normal arc data. To decode, start at a marked initial foot and follow its disk arc, traversing a marked internal band only after its registry is available. A completed walk ends at its marked final foot and reads a pair. Repeat in any available order; the witnesses guarantee that the process finds all \(r\) pairs. This proof allows repeated occurrences and powers at a pivot. A rank calculation using linear combinations of several circles does not, by itself, provide these geometric witnesses.
