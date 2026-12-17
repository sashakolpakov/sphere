# Paired full cusps with positive modular genus

Use the [square-root mother group](modular-cusp-square-roots-and-two-signed-return-tests.md) with permutations composed rightmost first. Take two modular components with the same number \(d=12g-6\) of darts, each with one full cusp \(h(i)=i+1\) on \(\mathbb Z/d\). The two edge involutions \(s_0,s_1\) are fixed-point-free and the two triangle permutations \(t_j=s_jh\) consist entirely of triples. The square root \(p\) carries \((0,i)\) to \((1,i)\) and \((1,i)\) to \((0,i+1)\). Set \(r(i)=k-1-i\). The reflection \(x\) acts as \(hr\) and \(r\) on the respective components. The other reflection \(y=xp\) exchanges them by \(r\) in both directions.

Each component is a genus-\(g\) modular map as its Euler characteristic after filling the cusp is \(d/2+d/3+1-d=2-2g\). After all returns of \(s,t,x,y\) the stabilizer quotient is the free product of the two closed surface groups. In the graph of the lifted amalgam the one dihedral vertex lies between the two modular vertices with one joining edge on each side. The filled dihedral action is a path, so both cusp loops vanish.

## Independent necessary rank and planarity conditions

Record an edge letter for traversing \(i\longrightarrow s_j i\), reading its inverse in the other direction. All \(h\)-steps and dihedral arrows can be read as identity. The triangle at a cycle of \(t_j=s_jh\) reads one edge letter per \(h i\). For \(v=x,y\) the remaining return permutation is
\[
 C_v=s v s h v .
\]
Each step from \(i\) reads the edge at \(h v i\), then the edge at \(v s h v i\). This gives a presentation directly in the edge letters of the two modular maps.

On the doubled dart circle ordered \(A_i,B_i,A_{h i}\), the bands match \(A_i\leftrightarrow B_{s_j i}\). The other pairing matches \(A_i\) to \(A_{hvi}\) and \(B_i\) to \(B_{vi}\). An alternating circuit reads one of the return relators, up to orientation. In an individual component the \(x\) pairing is a reflection of the doubled circle. Its nonfixed pairs can be connected inside the circle by disjoint arcs. Together with the bands they give disjoint simple closed curves and one interval between the two fixed tips. The interval's return goes out and back. The span of the closed curves in first homology has dimension at most \(g\).

For \(y\), remove the two doubled-circle disks and glue their circles by this reversing pairing. The result has genus \(2g\), and pinching the separating seam gives the original free product. This pinch is an isomorphism on first homology. The \(y\) circuits are now one disjoint collection of curves, so their span has dimension at most \(2g\). The first homology before the remaining fills has dimension \(4g\). A finite residual thus requires both internal spans to have dimension exactly \(g\), and every complementary region of the \(y\) curves to have genus zero. Indeed the dimension for any disjoint multicurve in a closed genus-\(G\) surface is \(G\) minus the sum of the genera after cutting. This follows from Euler characteristic and the cycle rank of the dual graph. The rank is the same over the rationals and over \(\mathbb F_2\): boundary circles generate a primitive lattice, as can also be seen from the integral incidence matrix of the dual graph.

Both mixed planarity tests are explicit. Write \(u=r s_1r\). Their ribbon graphs on \(d\) darts have rotations
\[
 (u,h^{-1}s_0),\qquad (s_0,u h^{-1}).
\]
In fact each disk cut out by the bands beside the original cusp is a digon indexed by an \(s_j\) cycle or a triangle indexed by a cycle of \(h^{-1}s_j\). The reversed seam glues the digon intervals of one side to the triangle intervals of the other by \(r\), and conversely. This gives the two displayed incidence graphs. Reversing all rotations in a chart leaves its genus unchanged. In both charts the total boundary count is \(c(s_0 u h^{-1})\), where \(c\) counts cycles. The number of components used in either Euler calculation must be computed for that chart separately.

## A diagonal parameterization from plane maps

When \(s_0=s_1=s\), put \(b=r s r,\ a=h^{-1}s,\ f=ba\). The first mixed chart is \((b,a)\). The second is its mirror up to relabelling by \(r\). Conversely start with any trivalent ribbon map \((b,a)\), allowing disconnected maps, with \(b\) an edge involution and \(a\) a product of triples. Choose an involution \(r\) satisfying \(r f r=f^{-1}\) and set
\[
 q=a r b=b f r b,\qquad s=r b r,\qquad H=q r,\qquad h=H^{-1}.
\]
The two expressions for \(q\) agree. Since \(f r\) is an involution, so is \(q\). Direct multiplication gives \(s h=a^{-1}\), \(r h r=h^{-1}\) and \(h^{-1}s=a\). These formulas invert the forward construction since \(a r b=h^{-1}r\). The full-cusp condition says precisely that \(q r\) is a single cycle. At the even degrees here, this means that the two matchings \(q,r\) give one alternating path. Indeed an alternating polygon of even length produces two orbits of their product, while a path produces one. There are two fixed ends in total. As \(q\) is conjugate to \(fr\), this forces exactly one face cycle of \(f\) to be reflected individually, necessarily an even cycle. Its two end contributions are the fixed sites of \(r\) and \(fr\). All other face cycles must be paired with distinct cycles of the same length.

Conjugating the component coordinates by \(r\) replaces \(s,h\) by \(b,H\). The two internal reflections become \(r\) and \(q\). Their return permutations become respectively
\[
 b r b H r=b f^{-1} b,\qquad
 b q b H q=f H^{-2}.
\]
Thus all face pairings retain the cycle profile of the first internal test. The second depends on the long contour and can reduce the number of eligible registrations. The rank and planarity conditions do not suffice to certify the final group.

This parameterization gives an exact rank identity. For the internal reflection \(r\), the genus sum of \((b,a)\) equals \(g-\operatorname{rank} R_r\), where \(R_r\) is the span of its internal curves. In the original two-component coordinates this is phase \(k-1\). To see the identity cut the modular surface along the closed internal curves and remove a regular neighborhood of the one interval with fixed tips; a regular neighborhood of this interval is a disk disjoint from the closed curves. Outside the cusp disk the sectors are the digons and triangles described above. The \(d-1\) nonfixed mirror chords slice the cusp disk into \(d\) disks. Each joins one digon interval to the reflected triangle interval, including the two sectors containing the fixed tips. The resulting surface retracts onto the incidence chart \((r s r,h^{-1}s)=(b,a)\), with its induced cyclic orders and with boundary circles left unfilled. Capping its boundaries gives the claimed genus sum. For the other phase the same argument replaces \(r\) by \(hr\), so its chart is \((h b h^{-1},a)\). In particular both internal systems have maximal rank exactly when both displayed charts are planar. This statement allows disconnected charts.

## A positive-genus census

At \(d=18\), \(g=2\), and \(k=0\), there are 105 rooted modular maps in each half. Twenty in each half pass its internal rank test. Of the 400 ordered pairs, 213 have both mixed charts planar. The native six-word presentation simplifies to zero generators on 39 of them and to one generator of finite nonzero order on another 52. Three diagonal pairs simplify to zero generators and three others to a nontrivial finite cyclic presentation. These are counts with the two components ordered, their coordinates fixed and the reflection phase fixed. No unmarked isomorphism count is claimed. A diagonal example with trivial group is
\[
 s=(0\ 3)(1\ 5)(2\ 6)(4\ 7)(8\ 17)(9\ 12)(10\ 14)(11\ 15)(13\ 16).
\]
Its planar chart has four monogons and a 14-sided face.

The [verifier](verify_paired_full_modular_cusps.py) recursively chooses a triangle \((i,j,k)\) with \(i\) the first unused site. This forces the three transpositions \(s(i+1)=j,\ s(j+1)=k,\ s(k+1)=i\), avoiding iteration over arbitrary labelled permutations. It computes both internal ranks and both mixed genera before independently constructing the original six-word Schreier presentation. The 39 cases certify trivial residual groups. A nonsimplifying presentation need not certify a nontrivial group.

## Whole-copy elimination with paired monogons

Start the diagonal inversion with a plane trivalent tree having a loop at each of its \(L=2g\) leaves. Its faces are the \(L\) monogons and one outer disk. Reflect the outer disk and pair its monogons arbitrarily by \(r\). Assume the single-path test on \(q,r\). In the conjugated coordinates the modular edge is \(b\), the cusp is \(H\) and the two triangle permutations are both \(bH\). Let \(A_j,B_j\) be the edge letters in the two copies with \(A_{bj}=A_j^{-1}\) and likewise for \(B\). A square-root step still reads the identity.

For an \(r\) return in the second component write \(j=bi\) at its start. The successive values of \(j\) go around a face by \(f^{-1}\). The two edge letters in its step are
\[
 B_{frj}^{-1} B_{f^{-1}j}.
\]
Indeed the first edge starts at \(q i=bfrj\) and the second at \(r b q i=f^{-1}j\). The mixed \(y\) step reads \(B_{frj}^{-1} A_{f^{-1}j}\) when it starts in the first component and exchanges the two alphabets when it starts in the second. In particular for any monogon pair \(j,rj\), these relations identify all four of \(A_j,A_{rj},B_j,B_{rj}\).

The incidence graph of the triangle relations has vertices the cycles of \(bH\) and edges the \(b\)-pairs. A pair from sites \(i,bi\) joins the triangles containing \(i,bi\), with opposite occurrences in their boundary words. Delete from it the \(L\) edges containing monogon darts. Suppose the remaining graph is connected. It has exactly one fewer edge than vertices and is a spanning tree. Eliminate its edges from the triangle words by processing one terminal vertex at a time. Both copies have the identical triangle words, and the monogon edge names in the two copies already coincide. This proves \(A_i=B_i\) for every dart. Conversely identifying the two copies turns every mixed return into the same \(r\) return in that one copy. Thus the native residual is exactly the group of **one** modular surface with the two internal systems \(r\) and \(q\) imposed.

There is a short presentation just for the missing \(q\) test. Label every paired pair of monogons by one generator with the displayed equal orientations. The tree elimination determines every other edge word. The final retained triangle word is freely trivial: the \(g\) internal \(r\) curves have independent classes, since the old edge and triangle equations have just been reduced to \(g\) generator pairs with the single surface relation which was already zero in homology. Disjointness therefore makes these curves a full cut system. Their quotient is free of rank \(g\): the complementary planar surface contributes trivial groups once its boundary curves are filled, and the dual graph has rank \(g\). A presentation for this free group with \(g\) generating elements has no nontrivial relation among them, by Hopficity of the finite-rank free group. Finally traverse the \(fH^{-2}\) cycles, inserting the determined words from first site \(Hq i\) and second site \(q b Hq i\). These are the only remaining relations. The spanning-tree hypothesis can be checked before choosing the monogon matching: its retained b-edges have both darts on the outer face, whose reflection is already fixed. It need not hold on every full contour.

For a disjoint union of the same plane trees with loops, require that every monogon be paired with a monogon, and choose the outer-face pairings separately. The whole-copy elimination still works if the retained triangle edges form a forest. Process each tree component independently. The remaining triangle equations or outer-face equations may impose further relations, but all edge names in the two original copies have already been identified. Thus the exact single-surface quotient holds here as well.
