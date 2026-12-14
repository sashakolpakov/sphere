# Linking of terminal ear centres

In one eight-write sphere, four terminal centre contacts supported in the target half of the numbered rim form a circuit that links a cycle of the numerical graph. The circuit uses centres of writes 2, 3, 4 and 5, numbering from zero. The same circuit therefore survives when contacts involving the exceptional first centre are discarded.

## The sphere and its two cycles

Use the width-four alternating stock with seed 13 from the [crossing-ear construction](crossing-ear-matchings-with-a-geometric-cost.md). The matched pairs of numerical *tip positions* in chronological order are

| Write | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Positions | 1,34 | 13,46 | 4,25 | 16,37 | 7,28 | 19,43 | 10,31 | 22,40 |

Each lower filling uses a single centre \(Z_i\) coned to both banks of its slit. From the second write onward the arms start at the current source guard, follow the rim to the preceding source tip, continue at its matched target tip and follow the rim to the current target guard. Unspent ears on either arm use their guard-to-guard chord. The verifier picks a closed embedded walk in the true link of \(m\) among the face flags with this word. The rear filling uses the two-edge slope through the new axis midpoint \(h_i\) and the current tip material \(P_i\). Regina verifies that the completed triangulation is a sphere and the marked rail reads the indicated pairs.

Apply the following 2–3 moves in order. Each old triangle contains \(m\) and the two indicated guard positions. The two actual opposite vertices distinguish the face when the same material triple occurs several times.

| New edge | Guard positions of the old face |
| --- | --- |
| \(Z_2Z_5\) | 42, 41 |
| \(Z_5Z_4\) | 36, 35 |
| \(Z_4Z_3\) | 29, 30 |
| \(Z_3Z_2\) | 36, 35 |

In the resulting 782-tetrahedron sphere each of the four material pairs has one true edge. Their union is the circuit \(C\). The full numerical rim \(Q\) is the opposite-edge walk in the link of the marked \(mv\) rail. For each write \(j\), let \(Q_j\) be the increasing subwalk from its first tip position to its second. Its endpoints represent the same physical vertex, so its edge chain is closed. The verifier obtains the true rim edges from the rail tetrahedra.

## The linking certificate

For each of \(Q,Q_0,\ldots,Q_7\), follow the given edge flags in the indicated tetrahedra, pushed slightly into their interiors. At each corner connect the incoming and outgoing flags through adjacent tetrahedra incident to that same true vertex. This is a walk in the dual graph of its spherical link. The crossed physical triangles, counted modulo two, give the intersection cochain of the pushed-off cycle. This local push-off can be chosen in an arbitrarily small neighbourhood of the original graph. It therefore preserves linking against every cycle disjoint from the graph.

Reduce all true triangle boundaries over \(\mathbf F_2\), attaching the nine intersection parities to each row. A vanishing boundary must give zero parity, and the verifier checks every such dependency. Reducing the edge chain of \(C\) gives zero boundary remainder and a single nonzero parity, for \(Q_3\) from position 16 to position 37. Hence no two-chain disjoint from the numerical graph bounds \(C\).

For each \(i\) there are two true \(mZ_i\) edges. Write \(\beta_i\) for their sum. The same calculation gives zero against the full rim for all eight \(\beta_i\), and

$$
\operatorname{lk}_2(\beta_i,Q_j)=[j\ge i].
$$

Consequently the eight signatures are independent. A terminal contact completed by a 2–3 move has a true \(mZ_iZ_k\) triangle disjoint from the numbered rim. It can be exchanged for its particular two pole spokes when computing linking. On a simple centre circuit, the surviving spoke pair at write \(i\) is \(\beta_i\) precisely when the circuit enters and leaves it along different true \(mZ_i\) edges. Independence makes any such switch an obstruction in this sphere. Applying that criterion elsewhere requires establishing independence for the new history and checking the physical triangles for its contacts. The example rules out filling the exhibited circuit away from the numbered graph. It leaves open terminal rebuilds whose filling meets that graph.

## Twelve-face relations through a matched tip

Before the four terminal moves, name the rear centre \(c_i\) and its two detour vertices \(d_i^a,d_i^b\). Take both triangles of each type \(mZ_i h_i\) and \(mh_i P_i\). For each \(d\) in \(\{d_i^a,d_i^b\}\), take the triangles \(h_i P_i d, c_i h_i d, c_i P_i d\). For a nonfinal write include both \(mZ_{i+1}P_i\) triangles. The physical boundaries of these twelve faces sum to \(\beta_i+\beta_{i+1}\). The final ten faces have boundary \(\beta_7\). Each row meets the numbered graph at \(P_i\).

The verifier checks each equality separately by true edge number. The union of the 94 faces is connected and has \(b_1=0\) over \(\mathbf F_2\). The numerical rail star has 144 true triangles and \(b_1=7\). Adjoining the 94 faces gives \(b_1=5\), so five classes of this particular union still require filling. These are finite checks for the displayed history.

There is a local explanation of the suffix signatures. Let \(D_i\) denote the indicated twelve- or ten-face chain. Its section in the link of \(P_i\) is a mod-two cycle since \(\partial D_i\) misses \(P_i\). At either occurrence of \(P_i\), both rim germs connect to the same true \(tP_i\) direction through the numerical \(kt\) tetrahedra, away from the section. The directions for the two occurrences are distinct. Join them in the link through the \(c_iP_i\) direction. The four tetrahedra at \(c_iP_i\) alternate the two \(tP_i\) spokes with the two rear detours. The section uses the two detours there, so the joining path crosses it once. The verifier checks the four sectors against the actual rim edges of the numbered \(mv\) rail.

Every internal visit of a chronological rim subarc to \(P_i\) stays at the same slot occurrence. Its passage therefore has even intersection with \(D_i\). Closing \(Q_i\) switches occurrences once, giving intersection one. This proves the suffix formula by adding the boundary relations from write \(i\) to the final write. The same argument applies to a longer history provided the indicated physical chains retain their boundaries, meet the numbered graph only at their respective \(P_i\), and have these rear link sectors and numerical attachments.

Run the [Regina verifier](verify_linking_of_terminal_ear_centres.py) with `python3 worklogs/verify_linking_of_terminal_ear_centres.py`.
