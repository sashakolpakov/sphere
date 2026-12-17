# Simultaneous raw equalities between the two private height lists

The following finite instances insert a new square for each selected index \(i\) and impose the actual based equation
\[
                         h_{Q_i}=h_{R_{\sigma(i)}}.
\]
They use the height-only rows of the [private table](the-height-ribbon-and-private-three-cycle-returns.md). The equations therefore hold before attaching the private product or singleton caps. The two heights use their numbered raw \(Q,R\) addresses. Reading the sign of a height only after those caps would also admit two copies of the same address and would give a different test.

Start with the completed rotation \(c\), its exceptional cycle \(E\), and the two map edge reversals \(d\mapsto d\mathbin{\mathrm{xor}}1\) and \(d\mapsto d\mathbin{\mathrm{xor}}3\). For each new square insert its four darts in slot order \(0,1,2,3\) after \(a,y,b,z\), respectively. Both \(a,b\) lie on \(E\). The old darts \(y,z\) are height-only aliases of \(h_{Q_i}^{e},h_{R_{\sigma(i)}}^{-e}\), respectively, with \(e=1\) or \(-1\). The height-only alias types are 0, 4, 10, 11 and 13. Their literal \(A,K,D\) phase shifts are applied before reading the block, and type 11 takes the negative sign. The new exceptional darts have value one in the ordinary presentation. The new cyclic word thus imposes the displayed equality, including for the negative choice of \(e\).

For either map, each new edge joins two old sectors in a face. Its pair of endpoints in the first map is \((a,y)\) or \((b,z)\); in the second it is \((a,z)\) or \((b,y)\). At a sector after dart \(d\) in \(c\), the corresponding position on the old face walk \(c(\,\cdot\,\mathbin{\mathrm{xor}}t)\) is its visit to \(d\mathbin{\mathrm{xor}}t\). Both endpoints must belong to the same old face, and all chords on each face must be noninterlacing. These conditions are sufficient, by drawing the disjoint chords in the original face disks, and necessary because the old graph is connected and its rotation is retained. Insertions reusing an old sector must use the same local ordering in both maps. The witnesses below have disjoint old dart sets across different heights.

For \(k=2p+1\), the tested permutation fixes every even index. It pairs the odd indices according to the consecutive pairs of the list \(0,\ldots,p-1\) shuffled with Python seed 42, sending \(2i+1\) to its mate \(2j+1\). The rooted port completion uses seed 0 as in the checker. All three of these matchings happen to be noncrossing in numerical order.

| \(k\) | Indices with an individual mixed insertion | Simultaneously inserted | Moving odd indices included |
|---:|---|---:|---:|
| 5 | All except 2 | 4 | 2 of 2 |
| 9 | All except 3 | 8 | 3 of 4 |
| 17 | All except 5 and 10 | 15 | 7 of 8 |

These simultaneous sizes are maximal for this specified completion and alias inventory, since every individually feasible index is included. The [finite verifier](verify_simultaneous_mixed_height_squares.py) exhausts the two exceptional sectors and the two raw height aliases for each index, selects compatible representatives, and installs the enlarged permutations. It verifies both completed maps are connected and have Euler characteristic two. After cutting the enlarged exceptional cycle, it independently checks the planar fragments, the common exposed face of each fragment and the joint first-return map. On deleting the new exceptional ports from each return, the original permutation of all old ports is recovered exactly. Indeed each new ordinary dart is paired to a new exceptional leaf in each cut map, inserting a two-dart detour in an old face walk. Marking the squares also recovers the original completed rotation, since removing them from all affected cycles simply reverses the insertions.

There is an obstruction even when the completion is deferred. At \(k=9\) take the odd transpositions \(1\leftrightarrow5,\ 3\leftrightarrow7\). For index \(i\) use \(y\) at square type 3, slot 1, address \(9i+2\) and \(z\) at square type 3, slot 3, address \(9i+5\). Keep both new exceptional darts as exposed ports. The verifier checks that this choice passes for each of \(i=1,3\) separately. With both insertions the individual cut fragments still pass, but the joint first-return Euler equation fails. No exceptional rotation can complete that pair in both maps. These finite calculations do not supply an asymptotic stock of input permutations.
