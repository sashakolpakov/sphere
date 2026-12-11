# The old red archives in the rightmost-first rectangle

Consider the [factorial rectangular donor chart](two-common-hub-stars-for-factorial-donors.md). Number leaves by red time, so that the red slots on the common cuff read \(r_1,\ldots,r_n\). Write \(p_i\) for the green rank at \(r_i\). The other interval reads \(g_{p^{-1}(1)},\ldots,g_{p^{-1}(n)}\), where \(g_i\) denotes the slot of leaf \(i\). Run the exchanges in order \(n,n-1,\ldots,1\). Use the [supported ladder](net-tetrahedron-cost-of-sparse-fan-towers.md) and its [four-cell archive](archiving-the-middle-of-an-old-meridian-seam.md) where their physical star hypotheses hold. This count is for the resulting row occurrences. Realizing all those hypotheses and preserving the marked tangle through terminal folds are further geometric requirements.

At exchange \(i\), distinguish the released pole edge on the sector containing the unprocessed red slots from the edge on the other sector. If there are no unprocessed slots, continue the first choice through the initial end of the red bank. The two edges can have the same true endpoints. Count every row on the second sector, even if its pole edge happens to agree with the first.

The spoke rows on the second sector are as follows.

| Material edge in the tetrahedron | Occurrences |
| --- | ---: |
| Archived old red spoke of a different leaf | 0 |
| Old red spoke of leaf \(i\) at its own release | 1 |
| New green spoke of leaf \(i\) at its own release | 1 |
| Green spoke of an already exchanged leaf \(j>i\) | \(2[p_j<p_i]\) |

Indeed the current red excursion for \(i\) is cut at its new leaf slot. Its two old banks are on opposite sides. Its two new banks arrive from the slit, one on each side. At every other leaf the entire excursion lies on the side of its current bank slot. All as yet unexchanged \(r_j\) lie before \(r_i\) and hence on the chosen first sector. The remaining green slots on the second sector are precisely those of already exchanged leaves with \(p_j<p_i\).

An old archive assembled later cannot change this inventory. At the removal of \(R_j\), the [short-middle pillow](archiving-the-middle-of-an-old-meridian-seam.md) puts the previously released rows on the archive copy of \(R_j\). Both of its banks had occupied the first sector at *each* of those earlier releases. The old private chains strictly above the current released edge disappear in the ladder. At the current release the two final steps to the old deep pole can occur at opposite ends of the intervening archive middle. This accounts for the one own-release red occurrence on the second sector. The fresh pivot and other pillow cells cost a bounded number per exchange. The same accounting puts each new green spoke on both banks of each later release, on the sector of its green slot. Thus a terminal operation that removes every tetrahedron on the chosen first pole edges leaves at most \(n\) old red archive rows. The remaining spoke count on the second sector is \(n+2\operatorname{inv}(p)\) green occurrences, all on the final green tree. Cuff material rows also remain. The [row checker](verify_terminal_spoke_rows.py) follows both physical banks of the slit contour for 5,928 orders, including every permutation through seven leaves.

## Placing the private cap operation before the spoke forest

In a cap-first construction the [disjoint pierced disks](terminal-material-edge-and-pierced-cuff-refunds.md) crush all tower rows over private cuff sides. A green-spoke tetrahedron with only its private endpoint on such a disk carries a single normal triangle, so its full tetrahedron can survive with that endpoint now the crushed vertex. Two marked transverse stubs are also incident there. Contracting the spoke subsequently puts these stubs at the bank. A laterally separated strand would have to retain their original pairing in the resulting mesh.

There is a native measurement of this issue on the unswitched star, where the one original spoke plays the role of a terminal green spoke. In the full true vertex link after private cap crushing, find the two marked stub directions and the actual spoke direction. Compute the graph distance between the stub directions with the spoke direction allowed and then deleted. For the three private leaves and tower heights \(1,2,5,12,25\), allowing that direction gives distances between 5 and 6 throughout. The three distances after its deletion are respectively

| Height | Distances avoiding the spoke direction |
| ---: | --- |
| 1 | 7, 7, 9 |
| 2 | 8, 8, 10 |
| 5 | 11, 13, 13 |
| 12 | 20, 19, 19 |
| 25 | 32, 32, 32 |

The [native checker](verify_terminal_star_cuff_refunds.py) computes the distances in the crushed sphere containing the marked arcs. Thus existence of a short link path that uses the spoke direction does not by itself give a bounded lateral witness avoiding the material forest. This test is local and has no prior exchanges or pole contractions. A construction with a different collar, or a joint modification of the bank and the private link, can have different distances.
