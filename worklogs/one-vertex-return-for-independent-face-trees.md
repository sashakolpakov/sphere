# Returning independent face trees to one-vertex spheres

Fix any positive size \(n\). Take an arbitrary tree of \(k\) one-vertex sphere triangulations of size \(n\), with the incident tree edges using independent distinct physical faces as in the [two-pillow face construction](independent-face-ports-in-trees-of-sphere-triangulations.md). One additional tetrahedron on each of the two physical faces of a join returns the assembled sphere to the one-vertex class. A single original flag suffices to recover the tree, all flagged pieces, and \(216\) choices per joined edge involving its parent face order, rim map, and the two new tetrahedra. The final size is \(k(n+10)-10\). The input pieces may have self-glued tetrahedra, multiple edges or arbitrary old separating cuts.

## Two arches per seam

Before the one-vertex return, there are \(2k-1\) true vertices. A physical join has three distinct rim vertices, and two physical triangles with exactly these three edges. For \(k>1\) all vertices lie in these triples. Within each original piece all its ports share that piece's old vertex. The rim triangles therefore form a connected union. In each triple choose any of the three corners as centre and take the two edges leading to the other corners. Different seam triples have distinct physical edge sets, since distinct ports in each piece have distinct spokes, and joining to a new piece identifies only the fringes of the two slits in that join. The chosen edges thus number \(2(k-1)\); they span each triangle's vertices and hence all \(2k-1\) vertices. They form a tree.

Assign the two chosen edges bijectively to the two physical seam faces. Apply [Matveev's arch](../sphere-reduction.md#the-reduction-with-size-control) on each assigned face to identify the endpoints of its assigned edge, in any order. This subdivides the associated dual edge by a tetrahedron with a self-pairing on its two remaining faces. Inserting an arch changes only its assigned face pairing. In particular the second face of the same seam and all the supporting face pairings of other seams survive. The other edges of the spanning tree merge no chosen edge's endpoints before that edge's own step. The tetrahedra remain a sphere and exactly one vertex remains. The operation added two tetrahedra per join, beyond the eight of the prepared ports. The argument for the vertex count and the geometry of the arches allows pieces of different sizes.

## Recovering both arches without marking either

A tetrahedron is *folded* here if two of its faces are paired together. The original pieces may contain folded tetrahedra. Opening an original face to install its pillow removes any self-pairing there. The two chambers in each pillow are distinct and all its new face pairings go between different tetrahedra. Every true face switch connects distinct pieces and every newly inserted arch has two exterior neighbours in the inner pillows. Thus the only folded tetrahedra after assembly are inserted arches and original tetrahedra with an unaltered self-pairing.

Set \(L=n+10\). In the final dual graph, inspect every pair of folded tetrahedra. Retain a pair exactly if deleting both dual vertices leaves two connected components and the size of each is \(-6\pmod L\). The retained pairs are precisely the pairs of arches belonging to the same seam.

Indeed, delete the true arch pair at an edge of the tree. In either half the two slit chambers remain directly joined by two other edges and the assembled half is connected. A half with \(t\) original pieces contains \(tn\) original tetrahedra, \(10(t-1)\) from its internal joins, and four from its half of the open seam. The total is \(tL-6\).

For the converse, cut the construction conceptually across any tree edge, delete its arches and restore its slit face on each separate side. The two capped halves have connected four-regular dual graphs. A folded vertex of either half, other than a removed arch, has at most two external incident edges. Removing a vertex of external degree two in a connected even-degree graph leaves the rest connected: different surviving components would each have a single edge to that vertex, giving a bridge. A folded vertex of external degree zero would be the entire component and is impossible here because the two loop-free inner-pillow chambers are present. Reopening the capped slit does not affect connectivity after removing one such vertex: its endpoints are the two loop-free inner-pillow chambers, with two direct parallel alternatives. Thus an original folded vertex in each of two different body pieces cannot form a separator, by choosing an intervening tree edge. The same argument at the seam of a single deleted new arch shows that its surviving twin joins the still-connected sides after any one additional folded vertex elsewhere is removed. This covers new arches on different joins as well as mixed pairs.

It remains to delete two old folded vertices belonging to one original piece \(P\). Root the piece tree at \(P\). Each occupied face of \(P\) has been replaced by a connected collection of tetrahedra attached to \(P\) solely by the two old banks of that face. The four local pillow chambers are joined to the child by the two arches and the child's inner pillow remains connected across the slit, so the collection stays connected after deleting any original chambers of \(P\). If the branch contains \(t\) pieces other than \(P\), this collection has exactly \(tL\) tetrahedra, counting all ten tetrahedra of the joining edge and its child pieces. These branch collections are disjoint. Every component after the deletion therefore has size congruent to the number of its remaining original tetrahedra of \(P\), between zero and \(n-2\). The residue \(L-6=n+4\) never occurs.

Undo the recovered arches. Within each arch the two exterior faces have one common edge. Its endpoints specify exactly which two corners were merged on that seam face. The original face map fixes these two edge positions and matches the two opposite corners. All supporting faces were distinct, so even the two arches at one seam may be undone independently. This recovers the complete triangulation with the embedded doubled triangles and the two chosen rim edges at each join. The [tree decoder](independent-face-ports-in-trees-of-sphere-triangulations.md#opening-and-joining-the-ports) recovers the flagged inputs and transports. Of the \(216=6\cdot6\cdot3\cdot2\) choices per edge, the first two factors are the original order at the parent slot and the rim permutation. The last two factors choose the centre and the assignment to the two seam faces. The previously recovered parent bank distinguishes those faces. There is no rooting charge per piece in the output.

## Mixing sizes in a six-integer window

One may freely mix all sizes in a window \([m,m+5]\) using the same ten tetrahedra per join and all \(216\) choices. In each current dual graph inspect pairs of folded tetrahedra whose removal has two components and has a component of size in \([m+4,m+9]\). These are exactly the arch pairs at leaf edges. A one-body shore of a true join has size \(n_i+4\). A shore with at least two bodies has size \(\sum_j(n_j+10)-6\ge2(m+10)-6>m+9\). A cut made from two old folded tetrahedra in the same body has in each component some number between zero and \(n_i-2\le m+3\) of its body's surviving chambers. Each whole attached branch contributes \(\sum_{j\text{ in branch}}(n_j+10)\ge m+10\). Neither contribution pattern can lie in the test interval. The previous exclusion of other folded pairs did not depend on equal body sizes.

Peel any detected leaf, recording its arch pair in the original dual numbering. On the retained side the two exterior neighbours of the removed arches are its inner-pillow pair. Each has exactly one neighbour outside the pair and the arches, giving the first-pillow pair. Each of these in turn has one neighbour outside the four pillow chambers, giving the two old face banks, possibly on a single original tetrahedron. Remove the two arches, the leaf component and the four parent-side pillow chambers, and directly restore the old dual edge between the banks. This reconstruction touches only the selected face, including when that face supported a self-pairing. The reduced dual graph is the archived face tree with that leaf omitted. Iterate until one body remains. If the final two bodies both qualify as leaves, either choice records the same arch pair. After gathering the pairs this way, strip them all in the original face table and use the original multi-vertex decoder. This avoids having to transport corner orders during the stripping of the dual graph.

## A class admitting arbitrary mixtures of sizes

Let \(\mathcal C\) consist of the one-vertex spheres in which deleting any two distinct folded tetrahedra leaves the original dual connected or empty. Use the body faces other than those between two *distinct* folded tetrahedra as allowable sites. All self-pairings qualify. Each folded tetrahedron has at most two nonloop face incidences, so at most \(n\) of the \(2n\) physical faces are forbidden. Every body thus has at least \(n\) allowable slots.

On this stock there is no size restriction: the arch pairs are exactly the pairs of folded tetrahedra whose deletion disconnects the output. For two old survivors in the same body, re-root the piece tree there. Their deletion leaves its remaining original chambers connected via the unaffected original edges and the connected substituted networks between their banks. Every attached branch has a surviving bank. Indeed, a face between the two deleted folded tetrahedra was forbidden. A loop at either of them could only have been used by opening its self-pairing, which would have prevented that tetrahedron from surviving as a folded candidate. In the possible empty case the whole body had just these two chambers. No attached branch could then have both an allowable site and two surviving folds, so the body is the entire output and deletion gives no two nonempty components. The other cases of false arch pairs were ruled out above without any size hypothesis. Cutting all separating pairs reconstructs every tree in this stock.

Write \(A_{\mathcal C}(z)=\sum b_nz^n\) for the fully flagged counts on this class, without requiring the flagged face to be allowable. There are 12 tetrahedron flags at each physical face counting its two bank occurrences, and a flag has trivial stabilizer. Therefore flag orbits on allowable faces account for at least half of the flag orbits of every unrooted body. Write \(F(z)\) for the series of these allowable-entry flagged bodies, so \(2F\ge A_{\mathcal C}\) coefficientwise. A root body can use its full flag without restriction and has at least \(n\) slots, each able to take any allowable-entry flagged leaf. Even one generation gives
\[
 A(z)\ \ge\ A_{\mathcal C}\bigl(z(1+216z^{10}F(z))\bigr)
\]
coefficientwise. Thus if \(R_1>0\), the radius \(R_{\mathcal C}\) of this class satisfies
\[
 R_{\mathcal C}\ \ge\ R_1(1+216R_1^{10}F(R_1))>R_1.
\]
The class is nonempty, for example it contains the one-tetrahedron sphere. Finite growth would require strictly greater exponential growth outside this class, among one-vertex spheres with separating pairs of folded chambers.

## Counting consequence at the one-vertex radius

Let \(a_n\) be the number of fully flagged one-vertex sphere triangulations at size \(n\), \(A(z)=\sum_{n\ge1}a_n z^n\), and \(R_1\) its radius. For each fixed \(n\), the planted and top tree series mapped into the flagged one-vertex class are given by
\[
 U_n=a_n z^n(1+216z^{10}U_n)^{2n-1},
 \qquad H_n=a_n z^n(1+216z^{10}U_n)^{2n}.
\]
The nonroot piece reserves one face for entry. The root flag is on an original tetrahedron and every other face choice at a piece is independent. In particular, if \(R_1>0\), writing \(d=2n-1\) gives
\[
 216 a_n R_1^{n+10}\le
 \begin{cases}
 1,&d=1,\\
 (d-1)^{d-1}/d^d,&d>1 .
 \end{cases}
\]
Indeed \(H_n(z)\le A(z)\) coefficientwise, and for \(0<z<R_1\) the equation for \(s=216z^{10}U_n(z)\) gives \(216a_n z^{n+10}=s/(1+s)^d\). Maximize over positive \(s\) and take the increasing limit. Thus finite one-vertex growth requires \(a_n R_1^n=O(1/n)\), with an explicit constant. This fixed-size estimate is compatible with a finite rate. In a fixed window \(I=[m,m+5]\), the corresponding planted series satisfies \(U=\sum_{n\in I}a_nz^n(1+216z^{10}U)^{2n-1}\). Its root version has exponent \(2n\), is bounded coefficientwise by \(A\), and in particular implies the same displayed bound with \(a_n R_1^n\) replaced by \(\sum_{n\in I}a_n R_1^n\) and \(d=2m-1\). Neither test supplies an unconditional superexponential lower bound.

The [native verifier](verify_one_vertex_face_port_return.py) tests all six rim maps, adjacent arches, path and branching assemblies and unmarked size recovery. Its stocks include a one-tetrahedron double-fold sphere and a four-tetrahedron one-vertex sphere with three old folded tetrahedra. It checks the vertex count after every arch, runs sphere recognition after the return, randomly relabels all chambers and corners, and verifies the precise precursor signature after removing the residue-detected arches.

## Where the gap between one vertex and all vertex counts can occur

Let \(G_{N,v}\) count unflagged sphere triangulations with \(N\) tetrahedra and exactly \(v\) vertices, and let \(\lambda_1=1/R_1\). The [generalized arch reduction](../sphere-reduction.md#starting-from-generalized-face-pairings) gives
\[
 G_{N,v}\le {N+v-1\choose v-1} G_{N+v-1,1}.
\]
Each source vertex beyond the first costs one arch and the set of their tetrahedra suffices to invert. Consequently for every \(0<\varepsilon\le1\) and finite \(\lambda_1\),
\[
 \limsup_{N\to\infty}\Big(\sum_{v\le\varepsilon N}G_{N,v}\Big)^{1/N}
 \le \lambda_1^{1+\varepsilon}
       \frac{(1+\varepsilon)^{1+\varepsilon}}{\varepsilon^{\varepsilon}}.
\]
This follows from the binomial estimate, \(G_{n,1}\le C_\delta(\lambda_1+\delta)^n\) and \(\delta\downarrow0\), using \(\lambda_1\ge1\). In particular, for every integer cutoff \(1\le v(N)=o(N)\) the cumulative count up to \(v(N)\) vertices has exactly the one-vertex limsup rate. Even the exact-\(v\) class has that rate for any fixed \(v\). For the lower direction, star \(v-1\) distinct source tetrahedra of a one-vertex triangulation, adding \(3(v-1)\) tetrahedra. Guessing the one old vertex in the output specifies all the new stellar centres. Their tetrahedral interiors belong to disjoint original cells, and undoing the stars at the specified centres determines the original face table. The stars and their inverses use abstract corner occurrences, allowing repeated global vertices, edges and face banks. At most \(v\) originals map to any one output. Taking limsups at this fixed shift gives the claim.

Let \(\lambda=1/R\) be the full rate. The [one-vertex input tree inequality](independent-face-ports-in-trees-of-sphere-triangulations.md#counting-with-variable-arity-and-size) gives \(\lambda_1<\lambda\) if \(\lambda<\infty\). Choose \(\varepsilon>0\) small enough that the displayed density bound is below \(\lambda\). Then the \(v>\varepsilon N\) sector attains the full limsup exponential rate, while the \(v\le\varepsilon N\) sector has strictly smaller rate. This identifies a necessary positive-density sector for any finite full rate. It gives no equality of the full and one-vertex rates that would by itself contradict finiteness.
