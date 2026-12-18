# Four independent first-return families through a single pair of stars

Let \(T\) advance the numerical visits and let \(\pi\) register the packed visits to the pivots. In the [two-phase sextuple action](a-pair-of-stars-for-shifted-cross-visit-schreier-returns.md), one pair of stars can impose **two different cross-visit shifts and two singleton relations per owner at the same time**. The operation adds \(36k\) darts and one generator \(Z\) for every registration on \(k\) owners. All original returns survive. The construction uses the same three-involution mother \(\langle e,t,rt\rangle\).

Use the original packet letters \(A_i,B_i,C_i\) after its short returns. There are four paths per owner with the following signed words. The shift-zero registration at the stars gives the indicated permutation on owner indices.

| Path | Word | Permutation |
|---|---|---|
| \(Q\) | \(C_i^{-1}B_i^{-1}A_i\) | \(\pi\) |
| \(P\) | \(B_i\) | \(T\pi\) |
| \(N\) | \(C_i^{-1}A_i^{-1}B_i C_i\) | identity |
| \(S\) | \((C_i^{-1}A_i^{-1})^2\) | identity |

For each cycle of each listed permutation, read its listed path word followed by \(Z\) at every index in order. These are exactly the additional returning words up to cyclic shift, inversion and repetition. Choosing a numerical shift \(s\) left-multiplies all four listed permutations by \(T^s\). Distinguishing original darts recovers the old table at exponential marking cost.

## Paths and angular orders

For owner \(i\) let \(j=\pi(i)\). Denote an oriented edge of the graph of \(re\)-orbits by (role, colour, sign). Subscript \(D\) and its bar refer to pivot \(i\); \(B,C\) and their bars refer to packed visit \(j\). All four starts lie in the pivot visit at the exterior hub. Both \(P,Q\) end at the packed visit of the long-face hub. Both \(N,S\) end at its pivot visit.

| Path | Oriented edges in traversal order |
|---|---|
| \(Q\) | \((R_{\bar C},0,-), (e_{\bar D},2,-), (M_C,2,-), (e_B,2,-)\) |
| \(P\) | \((e_{\bar D},1,+), (M_{\bar C},2,+)\) |
| \(N\) | \((R_{\bar C},0,-), (M_C,0,+), (e_{\bar D},0,+), (R_{\bar C},1,+)\) |
| \(S\) | \((R_{\bar C},0,-), (M_C,0,+), (R_{\bar C},2,-), (L_{\bar D},2,-)\) |

The paired copies of an edge are ordered oppositely at its two corners. At the positive end of \((R_{\bar C},0)\) order the three copies \(S,N,Q\). At the positive end of \((M_C,0)\) order the two copies \(N,S\). All other edges have only one copy. At each private vertex connect consecutive path edges in their indicated lanes. The turns are nonalternating. Here is a reproducible finite check of this local assertion. For a left corner \((a,c,+)\) use the even position of \(a\) on the cycle of \(f_c^{-1}f_{c+1}\), with \((f_0,f_1,f_2)=(1,p,x)\). Insert the intervening physical right corner at \(f_{c+1}(a)\) in the next odd position. At equal corners break ties by the two orders just specified, reversed at a negative end. The [checker](verify_two_cross_visit_channels.py) applies this formula, pairs incoming to outgoing slots, and checks every pair of turns. Private incidences are the same in every owner after relabelling its pivot and packed visits, by the [packet incidence computation](ports-in-the-colour-kernel-of-a-phased-sextuple.md#saturating-j-gives-exactly-c₃-for-every-permutation).

Along the exterior hub in its own order the four starts at a pivot are \(Q,N,S,P\); the visits themselves run in decreasing numerical order. At the long-face hub the numerical index increases. At position \(j\) the pivot ends come first, in order \(S,N\) from owner \(j\), followed by the packed ends \(Q,P\) from owner \(\pi^{-1}(j)\). These local orders also follow from the preceding corner formula: the packed ends are the left corner at \(e_B\) followed by the right corner at that physical site, and the pivot ends lie immediately before them in the corresponding pivot visit. The [original cyclic orders](bounded-schreier-words-for-every-capped-sextuple-matching.md#simultaneously-identifying-all-the-inter-packet-paths) give the stated numerical directions.

Insert one dart per used corner and connect the successive private turns by \(e\). Join the starts to one new cyclic \(r\)-orbit and the ends to another, reversing the host's cyclic order at each star. This gives \(28k\) old-corner slots and \(8k\) central darts. These are noncrossing subdivisions of the old \(re\)-orbits; with the connected original anchor this preserves its Euler equality. The star-to-star involution must reverse their rotations. To see its allowed shift directly, list the source slots in reverse host order. They now occur in increasing blocks \([P_j,S_j,N_j,Q_j]\). In target host order the blocks are \([S_j,N_j,Q_{\pi^{-1}j},P_{\pi^{-1}j}]\). Pair the first target slot to the source \(S_j\), the next to \(N_j\), the next to \(Q_j\), and the last to \(P_{Tj}\). The map is a cyclic shift between those two lists. It preserves each path name and gives precisely the four claimed transitions. Reading \(te\) from an inserted starting slot therefore reads the path word and \(Z\) before the next starting slot. The opposite slots trace the inverse readings. This accounts for all new darts.

The short old rows used in the table are local for *every* registration. The only nonlocal steps in the left \(te\)-walks traverse a native \(x\)-edge backwards and land on the exterior \(e_D\) or \(e_B\) at colour 2. Cut the one-packet permutations at those two arrivals. The cycles avoiding them persist separately in each owner by the [exceptional-edge calculation](ports-in-the-colour-kernel-of-a-phased-sextuple.md#same-visit-comparisons-leave-a-chord-obstruction-for-every-phase). In the single packet the [verifier](verify_two_cross_visit_channels.py) deletes one- and two-letter defining rows from precisely these untouched cycles. They leave three free letters and no remaining relation. In particular \(e_{\bar D},R_{\bar C},M_C,M_{\bar C},e_B,L_{\bar D}\) read \(B,C,A^{-1},1,1,A\), respectively. Substitution gives all four words in the table. The original tour through the two cuts still supplies its original relation.

## What the two singleton returns eliminate

At shift zero put \(D_i=B_iC_i\). Setting the two singleton words times \(Z\) to one first gives
\[
              C_i^{-1}A_i^{-1}B_iC_i=(C_i^{-1}A_i^{-1})^2 .
\]
Cancel the common left factor. This gives \(C_i^{-1}A_i^{-1}=D_i\), whence \(C_i=B_i^{-1}D_i\), \(D_i^2=Z^{-1}\), and \(A_i=D_i^{-2}B_i=ZB_i\). These are reversible Tietze substitutions. Write \(X_i=B_i Z\). The two cross-visit words, with \(Z\) already appended, become
\[
              Q_iZ=D_i^{-3}X_i,\qquad P_iZ=X_i .
\]
Thus the two positive families on the numerical indices are the \(\pi\)-cycles on \(D_i^{-3}X_i\) and the \(T\pi\)-cycles on \(X_i\). There is one common square \(D_i^2=Z^{-1}\), along with the original tour word after substitution. Every remaining variable and relation has come from the actual mother action.

One can eliminate more variables without deciding any word problem. Make a bipartite graph whose vertices are the cycles of \(\pi\) and \(T\pi\), and whose edge \(i\) joins its two containing cycles. The graph is connected since these permutations generate a group containing the full cycle \(T\). For any spanning tree, strip its leaves after keeping all nontree edge letters as parameters. A leaf equation contains its single remaining parent-tree letter \(X_i\) exactly once and therefore eliminates it, regardless of the factors \(D_i^{-3}\). Substituting into the parent preserves the single occurrence of its own parent edge: none of the descendant equations used that edge. The number of \(X\)'s left is exactly
\[
                   k+1-c(\pi)-c(T\pi).
\]
In particular every noncrossing \(\pi\) in reverse numerical order permits elimination of **all** the \(X_i\)'s. There remain the common-square equations, the last vertex equation of the tree and the old tour equation. Killing the remaining square roots on a sufficiently large recoverable inventory still requires further returns.
