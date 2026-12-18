# Three paired return maps for the five-generator mother chart

In the [coherent two-stem chart](two-coherent-native-stems-with-prefix-conjugated-increments.md), let \(X,Y\) be copies of the sheet set, let \(h,j\) act on \(X,Y\) respectively and take four bijections \(g_i:X\to Y\) for \(0\le i\le3\). Using \(g_0\) to name \(Y\) sets \(g_0=1\). With rightmost-first permutations, the eight classes are
\[
 h,\quad j,\quad h g_{i-1}^{-1}g_i,\quad jg_i g_{i-1}^{-1}
 \qquad (1\le i\le3).
\]

The following gives one exact way to construct successful actions by choosing just the middle two matchings. The underlying combinatorial datum is a connected orientable four-valent rotation map, with two edge colours alternating at every vertex. The opposite pairs of darts partition its edges into monochromatic circuits. Fill its facial words and all of these monochromatic circuits. **Every such map with trivial resulting group yields a successful five-generator action** at degree equal to its number of vertices if its vertex graph is bipartite, and at most four times that number in general. The input map is recoverable up to exponential multiplicity in its number of vertices. Consequently a stock of these maps with unbounded log count per vertex would suffice for the unmarked sphere bound.

## The paired first returns

After contracting the filled \(h\)- and \(j\)-orbits, matching \(g_i\) gives a graph \(G_i\). Its left vertices are \(h\)-cycles, its right vertices are \(j\)-cycles, and edge \(x\) joins the cycles of \(x\) and \(g_i x\). All four graphs have the same vertex set and distinguish their edges. One obtains this model by expanding the identity matching into a tree edge between two base vertices before taking the action. Each lifted \(h\)- or \(j\)-cycle and its first-return disk form a contractible subcomplex. Contracting these disjoint subcomplexes retains the based group of the whole test.

For \(u=g_{i-1},v=g_i\), put a rotation on \(G_{i-1}\cup G_i\) by adopting these successors of incident darts, with \(x\) the left slot and \(y\) the right slot.
\[
\begin{array}{ll}
 X:\ (u,x)\mapsto(v,hx), &(v,x)\mapsto(u,x),\\
 Y:\ (v,y)\mapsto(u,y), &(u,y)\mapsto(v,j^{-1}y).
\end{array}
\]
In a face walk one first crosses the current edge, then takes its successor. Starting along \(v\) from the left gives two-step successor \(hu^{-1}v\). Starting along \(v\) from the right gives two-step successor \(j^{-1}uv^{-1}\). Its inverse is cyclically conjugate to \(jvu^{-1}\) with the reverse path. Each lifting of an adjacent-pair peripheral word therefore fills exactly one of these faces. This works without any assumptions on orbit lengths. The full presentation is the union of three closed rotation maps \(M_{01},M_{12},M_{23}\), glued in that order along the actual graphs \(G_1,G_2\). In particular the relative position of each named common edge is part of the presentation.

## Fixed-point-free involutions and canonical outer rows

Suppose \(h,j\) are fixed-point-free involutions. Each \(G_i\) is now 2-regular. The middle graph is four-valent with alternating colours; its monochromatic circuits are the individual \(G_1\)- and \(G_2\)-components. Set
\[
 g_0=g_1h,\qquad g_3=g_2h .
\]
For \(M_{01}\), the first peripheral permutation is the identity. On a \(G_1\)-component with \(n\) edges, the second peripheral permutation \(jg_1 h g_1^{-1}\) advances by two steps around an alternating circle on the \(n\) right slots, hence has two orbits. This includes \(n=2\), when both are singletons. The component has \(n\) vertices, \(2n\) edges and \(n+2\) faces, so is a sphere. Every edge of \(G_0\) stays inside the same component, which is already connected by \(G_1\). The calculation on \(M_{23}\) uses \(jg_2 h g_2^{-1}\) and again gives one sphere per interface circle. Van Kampen, attaching one connected component along its single connected interface at a time, now gives exactly
\[
 \pi_1(M_{12})\big/\!\big\langle\!\big\langle
      \text{every monochromatic circuit}
 \big\rangle\!\big\rangle .
\]
The spanning paths for the displayed normal closure can be chosen arbitrarily.

Conversely start with any connected bipartite orientable four-valent rotation map of the indicated kind. At each left vertex, use a slot for every old dart, and give a new dart the slot of its successor old dart. Exchanging the two slots is \(h\). At each right vertex, use a slot for every old dart and give each new dart the slot of its successor old dart, with exchange \(j\). The cyclic orders then match the displayed rotations on both sides: at a four-valent vertex each new dart is followed by the old dart with its own slot. The two edge-colour bijections are \(g_1,g_2\). There are as many left as right vertices, since both vertex parts are four-valent. Thus the number of slots on each side equals the total number of vertices. Using the two canonical outer rows and renaming the right slots by \(g_0^{-1}\) produces the promised degree. The middle map is recovered directly from the resulting permutation action.

## Removing the vertex bipartition assumption

Replace each monochromatic circuit by two parallel oriented copies in its oriented ribbon map. At each old alternating vertex replace its intersection by the four vertices of a \(2\times2\) crossing, then join like copies along each old edge without twists. All facial complementary pieces remain disks: inside an old edge rectangle the two strands split it into strips; inside each old vertex disk the four crossings add one central square, with the remaining strips continuing into old edge rectangles. Globally the faces consist of the old faces with adjusted boundary, one rectangular strip per old edge, and one new square per old vertex. Equivalently there are \(F+E+V\) faces on the same oriented surface. The two copies of a circuit are freely homotopic to the original, so their normal closure is the old normal closure. Each original monochromatic circuit has at least one crossing in a connected nonempty four-valent map.

To see the vertex bipartition, orient each original circuit arbitrarily. At its crossing \(v\), let \(s(v)\) record the sign of the ordered colour-1 and colour-2 tangents. Index the two copies of each oriented circuit by its left and its right side. The bit at new crossing \((v,a,b)\) is \(s(v)+a+b\pmod2\). Inside a block every edge reverses it. Following an oriented colour-1 copy through a crossing block visits the colour-2 copies in the order determined by \(s(v)\). Its first and last bits are consequently independent of \(v\) and opposite. This also holds on each colour-2 copy by using the reversed tangent order. Every edge joining consecutive blocks reverses the bit too.

To invert the operation, mark one output circuit from each original parallel pair, keep the marked circuits and suppress the crossings with a deleted circuit by continuing the surviving curve straight through that site. This recovers the original rotation and edge colours, including its faces. Each output circuit has at least one edge, so the binary markings cost \(\exp(O(V))\) possibilities at input size \(V\). The finite forgetting bound for the 24-sheet mother construction applies after the degree-\(d\) action is built.

## All sphere inputs in one regular six-site packet stock

Take the canonical diagram of an arbitrary unmarked triangulated sphere of size \(N\). Its crossing rotation map has \(6N\) vertices. Its blue circuits are the three-corner boundaries associated with the physical triangular faces. Its filled graph has trivial group. The diagram recovers the original face table by its dual, allowing any orientation and name for the two banks. This uses the original canonical diagram before any curve changes. [Canonical construction and its inverse](recovering-heegaard-diagrams-from-two-vertex-spheres.md#recovering-the-diagram)

Apply the parallel expansion and take blue for \(G_2\). Every original blue circuit produces **two six-edge circuits**. Normalize the slots by \(g_0=1\). The canonical caps then have \(g_1=h,\ g_2=s,\ g_3=sh\). Write \(t=s^{-1}js\). The edges of a \(G_2\)-circle correspond to sites on which alternately applying \(h,t\) walks around that circle. Its length six means that \(h,t\) act freely and transitively there as the two reflections of \(S_3\). Thus there are exactly \(4N\) regular copies of the same six-site action. Fix these copies numerically once and for all. The only variable is \(s\), up to conjugacy by their common centralizer, isomorphic to \(S_3\wr S_{4N}\).

The group test descends literally. Start with the five-generator free group, with the two cap rows that have singleton first returns at every site. Their normal closure imposes \(hg_1=1,\ hs^{-1}g_3=1\), hence \(g_1=h^{-1},\ g_3=sh^{-1}\). The stem returns now impose \(h^2=j^2=1\). The last adjacent-pair row becomes \(jshs^{-1}=s(th)s^{-1}\), all of whose cycles have length three. Its based first returns impose \((th)^3=1\). In each case killing all based first returns is exactly dividing the point stabilizer by the ambient normal closure of the indicated relation: all conjugates representing the orbit returns are included, and the word imposed fixes every site. This removes five of the eight peripheral classes. After eliminating \(j=sts^{-1}\) the group and remaining three classes are
\[
 \Lambda=\langle h,t,s\mid h^2=t^2=(th)^3=1\rangle=S_3*\mathbb Z,
 \qquad s,\quad sth,\quad sts^{-1}h .
\]
For example the middle two classes are \(hg_1^{-1}s=s\) and \(jsg_1^{-1}=sth\), and the first adjacent-pair right row is \(jg_1=sts^{-1}h\). The stabilizer \(H\) of a connected \(d\)-site action is free of rank \(1+5d/6\): the regular restriction to the finite factor removes every nontrivial finite vertex stabilizer, and the graph after contracting its packets has \(d/6\) vertices and \(d\) directed \(s\)-edges. The remaining test is the triviality of \(H\) modulo the based first returns of these three words.

Let \(U_d\) count the passing conjugacy classes of \(s\) modulo this centralizer on \(d/6\) regular packets. The construction, marking inverse and native forgetting estimate give
\[
 S_N\le \exp(O(N))U_{24N},
 \qquad
 U_d\le 24\cdot 24(24d)S_{24d}.
\]
The second estimate uses at most 24 lifts to the fixed coherent chart and the [one-tetrahedron mother estimate](a-universal-two-word-return-test-in-the-one-tetrahedron-sphere.md#the-reduction-and-its-inverse) at \(24d\). Both the unbounded lower-rate and exponential upper-rate questions therefore reduce to the single free permutation and these rigid six-site packets. The free permutation may send sites in one packet to several packets.

[The regression](verify_two_stem_rotation_transfers.py) compares the two presentations independently over \(\mathbf F_2\): it reads the eight word lifts in the five-generator Schreier graph and separately reads the middle facial and monochromatic cycles in the rotation graph. The group identity and the arbitrary-input construction above use the integral word presentations.

## Exact recovery and two finite orbit types

For the canonical diagram above, the inverse multiplicity in the first inequality is actually one. Each original face of the rotation map is a hexagon: at a parameter-tetrahedron corner, the three incident parameter edges and three incident parameter faces alternate around its link. The six edge-face incidences give the six boundary corners of one region. This argument counts parameter incidences even if several names of corners, edges or faces agree after gluing. There are four such regions for each tetrahedron. Equivalently these are the six sectors surrounding a chosen old-vertex to tetrahedron-centre interval in the flag subdivision.

In the parallel expansion, the old faces retain their length. The other faces are squares, one per old crossing and one per old edge. At every expanded crossing the unique incident hexagon lies diagonally opposite the square inside its old crossing block. Thus the actual old crossing squares and all their internal darts are recovered without any marks. Replace each such square by one crossing, following the two parallel edge strips on each side as one old edge. This recovers the entire oriented, side-named old rotation map. Its tetrahedral dual is the input.

Moreover the faces have a checkerboard colouring with every edge strip on one side and every old face and crossing square on the other. This can be seen inside each expanded block, where the two faces adjacent to the hexagon are edge strips. It is also the colouring by the two middle first-return rows: each side of an edge has a distinct initial direction along that edge, and the two first-return families use opposite directions on every edge of each colour. The two colourings agree up to exchange by connectivity. Swapping the two parts of the vertex bipartition exchanges the row that starts along a new edge on the left with the row that starts along it on the right. We may therefore assign the part names so that \(s\) reads the edge strips. The other row reads \(sc\) with \(c=th\). These permutations advance two edges per step. Consequently \(s\) has \(12N\) transpositions, and \(sc\) has \(6N\) transpositions and \(4N\) three-cycles.

There is an exact local group description. On any orbit of \(\langle s,c\rangle\) of size \(D\), the two permutations are fixed-point-free with respective uniform cycle lengths 2 and 3. Their connected bipartite rotation map has Euler characteristic
\[
 c(sc)-D/6\ge D/6,
\]
where \(c(sc)\) in this formula counts cycles on the orbit. Indeed \(sc\) has no cycle longer than three. Euler characteristic is even and at most two. Thus \(D=6\) or \(12\). At size six there are three \(sc\)-cycles, all transpositions. At size twelve there are four \(sc\)-cycles, all of length three. The first generated permutation group is a transitive quotient of \(\langle s,c\mid s^2=c^3=(sc)^2=1\rangle=S_3\) on six sites, hence regular. The second is a transitive quotient of \(\langle s,c\mid s^2=c^3=(sc)^3=1\rangle=A_4\) on twelve sites and is also regular. The cycle counts above give exactly \(2N\) six-site components and \(N\) twelve-site components.

Let \(V_N\) count the passing conjugacy classes subject to these additional two orbit-type counts at \(d=24N\). Then
\[
                    S_N\ \le\ V_N\ \le\ U_{24N}.
\]
The first inequality now uses the mark-free decoder. In particular one may fix the whole table \((s,c)\) on these finite components in advance. The sole remaining choice is \(h\): it pairs distinct three-cycles of \(c\), with one of three order-reversing registrations per pair. Set \(t=ch\). The pairing and the reversal are precisely what makes \(h,t\) generate regular six-site components on the other side. Permutations preserving the fixed \((s,c)\) table supply the remaining finite-table relabellings.

## The one-word port graph

On the last stock, the returns of \(s\) divide out the ambient relator \(s^2\), since every \(s\)-cycle has length two. The group then splits as
\[
 (\langle s\rangle*\langle c\rangle)
 *_{\langle c\rangle}
 \langle c,h\mid c^3=h^2=1,\ hch=c^{-1}\rangle .
\]
Here \(s,c\) have orders two and three. In the action of a point stabilizer on the associated tree, the edge stabilizers and the stabilizers on the \(\langle c,h\rangle\) side are trivial. On a vertex from \(L=\langle s,c\rangle\), the stabilizer in \(L\) is normally generated by the based returns of \(sc\) there. Indeed that local action is regular of order six or twelve, and imposing \((sc)^2\) or \((sc)^3\) respectively gives the acting group itself. In each case all of its conjugate lifts are supplied at that vertex. The global peripheral family \(sc\) therefore kills exactly the normal closures of the remaining vertex groups. The quotient before the last return is the free group of the quotient graph.

In this graph each \(\langle c,h\rangle\) vertex joins its two distinct \(c\)-orbits and has degree two. Suppress it to obtain a registered edge pairing those two ports. There remain \(3N\) packet vertices and \(4N\) paired edges, hence a connected action gives free rank \(N+1\). Project the sole remaining peripheral family
\[
                     w=sc h s h.
\]
A step \(s\) or \(c\) stays at the same packet. A step \(h\) crosses its registered port edge with the specified slot transition. Each \(w\)-return gives its actual closed edge word there. These words normally generate the free group exactly for a passing registration.

One immediate simplification follows from the parity homomorphism assigning one to every crossing of an edge. All \(w\)-returns have even length. If the port graph has an odd cycle, its group after all returns still maps onto \(C_2\). Hence one can require the connected port graph to be bipartite. Use names black and white for its parts. On states in one part, two successive edge crossings for \(w\) use the local turn \(s\) at a black node and \(sc\) at a white node, cyclically permuting the word if needed. The returns based in the other part give the conjugate inverse family: \(hwh=w^{-1}\), since \(h\) and \(schs=sts\) are involutions. At each two-port node either turn is itself an involution taking the three slots to the other port. Each chain through two-port nodes can thus be recorded by one three-slot bijection between its four-port ends, with the inverse when traversed in reverse. Suppressing these nodes is a graph homotopy equivalence. Among the four-port nodes the two turns have respective orders two and three and both are prescribed by the regular \(A_4\)-table.
