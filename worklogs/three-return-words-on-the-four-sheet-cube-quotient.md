# The four-sheet quotient of the two fixed cube charts

Every corner-cube encoding projects to the same transitive four-sheet action. It gives a smaller algebraic search with three permutations \(r,p,q\), comprising one fixed-point-free order-three permutation and two perfect matchings. On a transitive action of these permutations, the test is normal generation in the sheet stabilizer in \(C_3*C_2*C_2\) by the first returns of
\[
                          pr,\qquad qr,\qquad p r^{-1} q .
\]
The product convention is right to left. Every passing input gives an unmarked sphere with a linear number of tetrahedra. All sphere triangulations admit the encoding with linear overhead. A useful feature for constructions is that the remaining nonabelian presentation can be read directly from the components of two planar cubic maps.

## Induction in coordinates

Use the [cube coordinates](one-return-over-two-fixed-klein-and-tetrahedral-charts.md) \(\Gamma=\langle u,v,x\rangle=V_4*_{C_2} A_4\). In a corner cube at the old corner \(i\), the flag specifies a square with one original-corner bit fixed to \(h\) and an edge with one further bit fixed to \(b\). The two endpoint moves \(a,b_0\) on these bits send \((h,b)\) to \((h,h+b)\) and \((h,1+h+b)\) modulo two. Changing cube at the square preserves both bits, even on an outside face with arbitrary gluing. Changing square at the edge exchanges the two bits. Thus on black flags the bit projections of \(u,v,x\), in order \(00,01,10,11\), are
\[
                 (0\,1)(2\,3),\qquad(2\,3),\qquad(1\,3\,2).
\]
The quotient graph of groups for the stabilizer at 0 has one tetrahedral vertex with group \(C_3\), two Klein vertices each with group \(C_2\), and two trivial edge groups joining the central vertex to the other two. Hence its group is \(C_3*C_2*C_2\).

Choose representatives \(1,u,uxu,xu\) for the four fibres. The three generators inside the fibre of 0 are \(r=x,\ p=v,\ q=(xu)^{-1}uv(xu)\). Using the representatives to write the internal arrows of the full induced action gives the following table. The target bits are the displayed four-sheet permutations.

| Generator | source 0 | source 1 | source 2 | source 3 |
|---|---|---|---|---|
| \(u\) | 1 | 1 | 1 | 1 |
| \(v\) | \(p\) | \(p\) | \(q\) | \(q\) |
| \(x\) | \(r\) | 1 | \(r^{-1}\) | \(r\) |

For example \((uxu)^{-1}x(xu)=x\) by the local tetrahedral relations. The word \(vx\) fixes 0 and 3 and interchanges 1 and 2. Reading one turn from 0 or 3 and two from 1 gives the three claimed words. A return on a sheet in the induced action traverses an integral number of these block turns, so their lifted first returns are exactly the original normal relators. Conversely any transitive \(r,p,q\) with the specified cycle lengths induces the regular local actions required by the cube theorem: the only possible vertex stabilizers in the block action have orders three and two, and they act freely in the fibre. This proves the sphere test in both directions. A lift with \(d\) fibre sheets has \(4d\) black sheets and \(8d\) tetrahedra. Forgetting a projection to the named four-sheet table costs at most four choices by transitivity. Forgetting colours and shore costs at most 48. In the original corner-cube inputs \(qr\) has uniform triangles and \(p r^{-1}q\) uniform transpositions, corresponding to the two fixed cubical edge valences three and four. This recovers the ordinary tetrahedral flag specialization. [Related two-word surface-group test](two-peripheral-words-in-the-2223-surface-group.md)

## Exact presentation on triangle vertices

View the \(r\)-triples as trivalent vertices. The matchings \(p,q\) give a red and a blue cubic ribbon map using the same rotation \(r\). Both must be planar on their respective components for a sphere: the link on \((v,x)\) restricted to block 0 displays \((p,r)\), and the link on \((uv,ux)\) restricted to block 3 displays \((q,r)\). On these two marginals the indicated block is fixed by both generators. An orientable ribbon map with edge pairing \(p\) and vertex rotation \(r\) has its face circuits given by \(pr\).

Assume these planarity conditions. Form a bipartite graph \(I\) with red and blue components as vertices and one edge per \(r\)-triple between its two owners, directed from red to blue. Write \(z_{[i]}\) for the edge containing sheet \(i\), setting the edges of any spanning tree equal to one. The filled group has generators the other edges and one row per cycle \(O\) of \(p r^{-1}q\):
\[
                      \prod_{i\in O}^{\text{cycle order}}
                                  z_{[i]}z_{[qi]}^{-1}=1.
\]
Indeed the \(C_3\) and two \(C_2\) factors give the graph with triangle vertices and red and blue matching edges, by the free action on their local orbits. After imposing \(pr,qr\) each single-colour component filled with its faces has trivial fundamental group. Splitting each common triangle vertex into two endpoints connected by a short interval makes the components disjoint before contraction, leaving precisely \(I\) for the fundamental group calculation. The \(q\)-move at \(i\) then travels from red to blue through \([i]\), and back to red through \([qi]\). The \(r^{-1}\)-step stays at the triangle and the \(p\)-move remains within its red component. This gives the actual cyclic words, with basing handled by the spanning tree.

The [checker](verify_four_sheet_cube_quotient.py) reconstructs every induced permutation arrow from the fibre coordinates on a sphere, a lens space, \(S^1\times S^2\) and the Poincaré sphere. It independently compares the component presentation with the original cube return on every planar pair of matchings on six sheets with the prescribed rotation and transitivity (144 inputs).
