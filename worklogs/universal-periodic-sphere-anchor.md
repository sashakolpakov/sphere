# One periodic planar anchor encodes every sphere at each input size

Let \(S_n\) count uncoloured isomorphism classes of \(n\)-tetrahedron face tables of \(S^3\). Fix \(n,b\ge1\) and put \(t=24n\). There is an explicit connected, bipartite, three-coloured planar graph \(A_{t,b}\) with \(18bt+6\) vertices of each sign. It depends on \(n,b\) alone. Let \(M(A)\) count bijections between the signs whose fourth-colour gluing on the cone over the anchor's two-sphere gives \(S^3\). Then
\[
                       M(A_{t,b})\ \ge\ b^t S_n .
\]
A further connected planar anchor and one partial fourth matching at an exact \(N_{n,b}=O(bn)\) give at least
\[
    b^{24n} S_n
       \quad\text{conjugacy classes of index-}N_{n,b}
          \text{ sphere stabilizers in }C_2*C_2*C_2*C_2 ,
    \qquad
    b^{24n} S_n
       \quad\text{uncoloured sphere triangulations}.
\]
All these tetrahedron duals contain the same expanding subgraph, with an absolute expansion constant. Choosing \(b=2\) gives independent binary choices at every chamber of the subdivided input.

## The common boundary sphere

Start with an ordered triangle with three corner positions. At a step of type \(r\in\{1,2,3\}\), attach a tetrahedron to the current triangle, keep the two corners in positions different from \(r\), and replace the corner in position \(r\) by the tetrahedron's new vertex. The resulting triangle is the exit. Give each new vertex a fresh name. A word of length \(L\) gives a stacked ball with two exterior cap triangles and \(2L\) side triangles, two per step. For \(A_{t,b}\) use the word \((123)^{bt}\), divided into \(t\) blocks of \(b\) periods each. Its boundary is a simplicial two-sphere. Subdivide the boundary barycentrically and take its dual graph, labelling the three crossings by missing rank. Each of the \(6bt+2\) raw triangles contributes six flags, three of either sign. The partial tetrahedral space associated to the three fixed crossings is the cone on this flag sphere.

The labelled boundary alone has just two automorphisms. Number the raw vertices from 0 to \(L+2\), where \(L=3bt\), in order of introduction. The tetrahedra are the consecutive quadruples. Every edge survives on the boundary of this stacked ball, so its one-skeleton joins precisely the pairs at distance at most three in the path order. Only the two endpoints have degree three. Fixing endpoint 0 distinguishes its first three neighbours by their degrees four, five and six. Each following vertex is the unique new neighbour of an already fixed vertex. Reversal is an automorphism. A rank-preserving automorphism of the flag sphere acts faithfully on the raw boundary since each flag is determined by its incident cells. Thus even before expansion one loses at most a factor two for unbased labelled actions and a further factor 24 for uncoloured outputs.

## Folding away a step

Write \(A,B\) for the persistent corners of one step and \(C_0,C_2\) for the two occupants of the changing position. The side triangles are \(AC_0C_2\) and \(BC_0C_2\). On each side pair the six flag triangles into three pairs using the reflection that exchanges \(C_0,C_2\). This orientation-reversing pairing preserves ranks and has no fixed flag triangle.

Take the midpoint \(C_1\) of \(C_0C_2\). The plane \(ABC_1\) cuts the tetrahedron into \(ABC_0 C_1\) and \(ABC_1 C_2\). The barycentric subdivision respects this cut because its chambers order the barycentric coordinates, including those of \(C_0,C_2\). The two halves meet across \(ABC_1\). After the reflected pairings they also meet across their corresponding \(AC_i C_1\) and \(BC_i C_1\) faces. These three facets in each half form a disk. Their union after gluing is a three-ball with boundary consisting of the entry and exit triangles identified along their perimeters by the correspondence of positions. This is the triangular pillow. Inserting it between two paired triangles with embedded closed image preserves the PL space: in a product neighbourhood of the triangle stretch the normal interval over the interior, tapering the extra width to zero at the perimeter.

The active mesh below is the rank-coloured barycentric subdivision of the input. Each parameter triangle has three distinct vertex ranks, three distinct edge rank pairs, and an embedded closed image. Its two copies remain embedded after a pillow insertion. This permits stacks at the same interface, insertions at the caps, and input tables with global vertex identifications.

## Encoding and reading the face maps

Barycentrically subdivide the input to \(T'\) with \(t\) tetrahedra. Its dual admits a Hamiltonian cycle. Start a Hamiltonian path by traversing a cycle edge of rank other than 3. This is possible because each chamber has a unique incident rank-3 edge. Take the face missing rank 3 in the first chamber as the incoming cap and assign its positions ranks \(0,1,2\) in order. Choose any face distinct from the incoming face as the outgoing cap at the last chamber. Retain just the path gluings, opening every other pair of triangle occurrences. Track the ordered entry triangle of each step of the resulting ball. Its exit keeps two corners, and its fourth vertex takes the position of the third corner. Carry the positions through the actual affine path gluings. This gives a turn word \(r_1,\ldots,r_t\) and the remaining face pairings on the two sides per step and the two caps. [Hamiltonian cycle and inverse barycentric reconstruction](../dual-hamiltonian-subdivision.md)

In block \(j\) of the common ball choose any of the \(b\) occurrences of turn \(r_j\) and call it active. Fold every other step by its reflected side pairings. On the active sides and exterior caps use the original face maps transported through the three corner positions. Each map pairs six flags by its action on the corners. This defines a full matching. Indeed the entry and exit of a step have opposite induced boundary orientations under the tracked correspondence, because exchanging \(C_0,C_2\) reverses the tetrahedron orientation. Thus transport preserves the through orientation across any number of folded steps, and each original orientable gluing still exchanges the two signs on the flag sphere.

To check the space, first use the actual stacked ball with its subdivided boundary. After the folds its completed quotient is obtained from the original active table by inserting triangular pillows at the corresponding interfaces, including the cap pairings. If the two caps of the active path were paired, their end stacks lie along that same face. The local argument gives \(S^3\) for every choice. Replacing the stacked ball by the cone on precisely the same boundary subdivision preserves all quotients, because the boundary identity extends to a PL homeomorphism of the balls.

On the numbered anchor the two side triangles of each raw step are known. At a folded step the fourth row pairs flags within their own raw side. At an active step all six flags go to another raw triangle occurrence. Each exposed triangle of \(T'\) has a distinct partner occurrence. The reader thus knows the chosen active step, including its repetition in each block. Its flag images specify the affine map on every paired active side or cap. Suppressing the pillows and tracking the three corner positions reconstructs the table of \(T'\). Its first chamber's incoming cap carries ranks \(0,1,2\) in the prescribed order, and its remaining vertex has rank 3. These ranks propagate through the connected table. Components for crossings of ranks \(0,1,2\) recover the flag graphs of the original tetrahedra, and the rank-3 crossings recover each original facet pairing and corner map. Thus a numbered matching recovers its original uncoloured input. Fix one allowed path presentation for each input type. Its \(b^t\) encodings are distinct and different inputs give disjoint sets of encodings.

## A sphere test inside the chamber stabilizer

On the bare anchor choose a root and let \(H_D\) be its stabilizer in \(W=*_{i=0}^3\langle s_i\mid s_i^2=1\rangle\) for fourth matching \(D\). For each alternating circuit of colours \(i,j\) and length \(2e\), choose a path word \(w\) from the root to a site on the circuit. In right-action notation let \(\mathcal R_D\) contain \(w(s_i s_j)^e w^{-1}\) for these circuits. Then
\[
 M(A_{t,b})=
 \#\{D\in\mathfrak S_{18bt+6}:
        H_D=\langle\!\langle\mathcal R_D\rangle\!\rangle_{H_D}\}.
\]

The Cayley tree of \(W\) modulo \(H_D\) is the chamber graph. There are no edge inversions since no \(s_i\) fixes a site. Thus its graph fundamental group is \(H_D\). Attach one dual disk along each alternating circuit. The resulting group is the indicated quotient of \(H_D\). The two-complex is a spine of the compact manifold obtained by truncating all true vertices of the tetrahedral quotient, by the dual block decomposition. Each vertex link is a connected orientable surface, since the chamber table is four-coloured and bipartite. If the quotient group is trivial then \(H_1(M;\mathbb Q)=0\). Poincaré–Lefschetz duality gives \(H_2(M,\partial M;\mathbb Q)\cong H^1(M;\mathbb Q)=0\), so exactness gives \(H_1(\partial M;\mathbb Q)=0\). Thus every boundary component is a sphere. Restoring the vertex balls gives a simply connected closed three-manifold, hence \(S^3\). Conversely, deleting open balls about the vertices of \(S^3\) preserves simple connectivity. The test takes the normal closure in the **point stabilizer**. Changing root paths or orientations merely conjugates or inverts the relators there.

Already with \(b=1\), unbounded logarithmic growth per tetrahedron of \(S_n\) is equivalent to unbounded logarithmic growth per site of this one explicitly specified sequence of normal-generation counts. One direction uses the encoding of every original sphere. The other uses the linear-size injection of every successful matching, with a common expanding subgraph and no isomorphism loss.

For a direct computation identify each shore with \([q]\), put \(q=18bt+6\), and let \(c_0,c_1,c_2\) be the three fixed black-to-white bijections. The three fixed two-colour disk families fill the anchor sphere, a simply connected subcomplex. Collapsing it leaves a generator \(x_j\) per fourth edge oriented from black to white. The three remaining disk families give the presentation
\[
 \left\langle x_1,\ldots,x_q\ \middle|\
   x_{j_1}\cdots x_{j_k}=1\quad
   (j_1\,\ldots\,j_k)\text{ a cycle of }c_i^{-1}D,\quad i=0,1,2
 \right\rangle .
\]
The presentation is trivial exactly on the counted matchings. All three cycle systems now come from the same explicit periodic boundary. [Positive presentation on a planar anchor](one-colour-sphere-switch-action.md#the-full-positive-presentation-in-the-rooted-anchor)

## Subgroup conjugacy and the lower bound

Apply the [simultaneous expansion construction and rigid anchor](simultaneous-expanding-schreier-completions.md#removing-both-isomorphism-factors) once to \(A_{t,b}\). It preserves the PL space, costs linear size and builds the same expanding graph into every tetrahedron dual. Two distinguished two-colour cycles on the fixed connected anchor specify one chamber. This makes the anchor's colour-preserving automorphism group trivial. A bounded number of additional triangular pillows per old edge makes the four true vertex colour classes have strictly decreasing sizes for every completion. Thus an uncoloured isomorphism must preserve the four generator names and carry the recovered distinguished chamber to itself. Transitive generator-labelled \(W\)-sets are classified by point-stabilizer conjugacy in \(W=*_{i=0}^3 C_2\). Distinct numbered completions give distinct subgroup conjugacy classes and distinct uncoloured face tables. A further flag subdivision gives the same number of pairwise non-isomorphic ordinary simplicial spheres at exactly 24 times the size. Its four rank classes have distinct cardinalities, so the rank inverse is unique.

The [Regina verifier](verify_universal_periodic_anchor.py) independently builds the three fixed cone rows, decodes the fourth row to its affine face pairs, and checks the PL type of the full cone quotient on 104 completions for five sources.

The construction places the original sphere count and the \(b^t\) independent choices at one predetermined support and one exact size. The bare boundary alone has \(36bt+12\) sites. The reward per site from these repetitions is therefore bounded by a constant times \(\log(b)/b\). To prove superexponential growth by this route one needs further sphere-admissible completions whose logarithmic count per site is unbounded.
