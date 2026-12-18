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
