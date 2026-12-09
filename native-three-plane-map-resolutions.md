# Three plane maps on the same native ports

Take a fully paired sphere chart with \(r\ge1\). Put \(\sigma\) for its common vertex rotation, \(\alpha\) for the edge involution of its connected plane first map \(A\), and \(\beta\) for that of its connected plane arm map \(F\). All act on the same \(4r\) physical ports. On each label \(\alpha,\beta\) are distinct perfect matchings of a four-set and commute. Put
\[
       \gamma=\alpha\beta,\qquad \phi_F=\sigma\beta,\qquad \phi_A=\sigma\alpha .
\]
For a map expressed as a rotation and an edge involution, their product in this order traces its faces. [Fully paired sphere model](native-two-polygon-sphere-actions.md#a-full-matching-with-one-crossing-per-curve-in-the-second-polygon) · [Two-map normal quotient](native-two-polygon-tree-presentations.md#counting-the-partial-endpoints-of-ordinary-stallings-folding)

## The third rotation and the full quotient

The map \(P=(\phi_F,\gamma)\) is connected and planar. Its face permutation is \(\phi_F\gamma=\phi_A\), so it has \(r+1\) vertices, \(2r\) edges and \(r+1\) faces. To check connectedness, use the local convention
\[
 \alpha=(B\,\bar B)(R\,\bar R),\qquad
 \beta=(B\,\bar R)(\bar B\,R),\qquad
 \gamma=(B\,R)(\bar B\,\bar R).
\]
The two \(F\)-arms are \(B\to\bar R,\ \bar B\to R\). Each \(\gamma\)-edge pairs one positive and one negative visit of the same label in the \(F\)-face words. Thus the sum of the \(F\)-face rows belonging to any component of \(P\) is zero. These \(r+1\) rows have rank \(r\) because they present the full sphere group on abelianization. Each component uses a nonempty disjoint set of rows, so there is exactly one component. Its Euler characteristic two proves planarity.

One may take the plane dual of \(F\), with rotation \(\phi_F\) and edges \(\beta\), as a new native first map. The complement of a rainbow spanning tree of \(F\) is a spanning tree of the dual, again containing exactly one edge of each label. Use this dual tree as red and prescribe \(\gamma\) as the switched arm pairing. The full quotient is unchanged. To verify signs, the old directed \(A\)-edges are \(B\to\bar B,\ \bar R\to R\). If \(\{\bar B,R\}\) is the new red edge, the new \(P\)-arms go \(B\to R,\ \bar R\to\bar B\). Thus their positive darts are exactly the old positive \(A\)-darts. Taking the other edge red inverts that generator throughout. As \(P\)-faces are precisely the old \(A\)-faces, the entire signed facial presentation is retained up to these generator inversions. Connected planarity of the switched map gives the required genus \(r\). Red-tree subsets and local role bits recover the old marking at exponential cost. [Existence and marked inverse of a rainbow tree](native-two-polygon-tree-presentations.md#interchanging-the-two-planar-maps-and-counting-signed-forests-on-either-side)

Equivalently, write \((\xi_0,\xi_1,\xi_2)=(\sigma,\phi_A,\phi_F)\). For different \(i,j\), the map \((\xi_i,\xi_i^{-1}\xi_j)\) has faces \(\xi_j\). All six choices are connected plane maps. The dual-\(F\) transformation cycles the ordered triple to \((\xi_2,\xi_0,\xi_1)\), while the original rainbow interchange swaps its last two entries. Their compositions therefore give native sphere charts in all six orderings. The physical ports and their three pairings persist. The exponential cost for a bounded number of changes of marking is independent of \(r\).

## The genus of a resolution is a graphic rank

At every erased star of a [marked ordinary-fold history](native-alternating-fold-map-count.md) its routing rotation takes the form \(\delta_i=\beta_i t_i\), where \(t_i\) is one of the two transpositions of \(\gamma_i\). This follows from the local convention above and still holds after interchanges, since the two inverse four-cycles squaring to \(\gamma_i\) are \(\beta_i t_i\) for the two choices. Regard the chosen transpositions as an edge set \(S\) in the plane map \(P\). Then the genus of the augmented routing map is
\[
             g(K)=r+1-c_P(S)=\operatorname{rank}_{P}(S),
\]
where \(c_P(S)\) counts all components of the spanning subgraph, including isolated face vertices. More generally, this formula holds for arbitrary choices of erased labels and one transposition per erased label, without any legality assumption on the choices.

Indeed let \(m=|S|\), and retain the original \(\beta\)-edges at unselected labels. The augmented graph has \(r+1+m\) vertices and \(2r+2m\) edges and is connected, since its \(\beta\)-smoothing gives \(F\). The boundary permutation on old ports is \(\phi_F\prod_{i\in S}t_i\), traversing either a surviving \(\beta\)-edge or the appropriate turn at a four-star. This gives exactly the boundary contours of the thickening of \(P[S]\). The latter consists of \(c_P(S)\) planar components, whose total number of boundary circles is \(2c_P(S)-(r+1)+m\). Substitution into Euler characteristic proves the formula, including when all labels are selected.

## A minimum-rank transversal without a fold history

For a full datum let \(\mu\) be the minimum graphic rank in \(P\) of a set containing exactly one of the two \(\gamma\)-edges of each label. Across all normalized sphere charts with a transversal of rank at most \(\mu\), the count is at most
\[
                           C^r\mu!.
\]
This bound uses only the actual incidence and planarity of \(P\) and the original known \(F\). It requires no order of erasures.

Encode the rooted plane \(F\) and mark one of the two darts of each of its \(2r\) edges. For the chosen transversal these are precisely the endpoints of its edges in \(P\): each selected transposition pairs one dart of each of the two \(\beta\)-edges in its label. The face rotations \(\phi_F\) on the selected and unselected darts are already known. Mark the \(2\mu'\) darts used by a spanning forest of \(P[S]\), where \(\mu'\le\mu\) is its rank, and give the matching of those darts at cost \((2\mu'-1)!!\le2^{\mu'}\mu'!\). The forest and its physical vertex rotations give the disk neighbourhood of each tree, including isolated vertices. Every remaining selected transposition has both ends in one such tree. Its unused ports occur in the known order around the boundary of the tree disk. In the complement of this disk on the sphere the remaining edges of that component form disjoint chords. Thus all remaining endpoints can be paired in at most \(4^r\) ways over all components. The resulting \(r\) pairs identify the two actual \(\beta\)-edges of every label. The other \(\gamma\)-edge of the label joins their two other darts, so \(\alpha=\beta\gamma\) is recovered. Red-tree, root and orientation marks cost \(C_0^r\). This gives an exponential count whenever \(\mu\log(\mu+1)=O(r)\). A bound on \(\mu\) of this strength would be additional information about the class.

Over \(\mathbb F_2\) this is a diagonal-rank minimization on an actual incidence matrix. Drop one vertex coordinate of \(P\), order its two edges in each label, and write their reduced incidence columns as \([U,V]\), with one \(r\)-column block for the first edges and one for the second. The sum \(U+V\) is the mod-two \(F\)-face occurrence matrix with one row dropped. It is invertible, since its \(r+1\) original rows have rank \(r\) and their unique dependence uses every row. Put \(B=(U+V)^{-1}U\). Choosing the second edge at the positions with \(s_i=1\) gives
\[
            \mu=\min_{s\in\mathbb F_2^r}\operatorname{rank}_{\mathbb F_2}
                                      (B+\operatorname{diag}(s)).
\]
For the plane dual use the same ordering of each edge pair. Its normalized blocks are \([B^*,I+B^*]\), since its reduced column sums come from the \(A\)-face rows and have the same rank property. Primal and dual incidence rows are orthogonal: a facial walk meets the edge cut at a primal vertex an even number of times. Hence \(B(B^*)^\mathsf T+(I+B)(I+B^*)^\mathsf T=0\), giving \(B^*=I+B^\mathsf T\). The minimum rank is the same on the two sides.
