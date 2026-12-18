# Adjacent transpositions in both cubic prefixes

Use the [order-three reduction of the flag mother](triples-in-the-opposite-conjugation-equation.md). Permutations act on the right, \(T=Q^{-1}P\) is the numerical long cycle, \(P^3=Q^3=1\), and \(H=Q^{-1}K^{-1}Q\). A transposition is called adjacent if its two sites are successive in the circle of \(T\).

**Theorem.** If every nontrivial cycle of each of \(K,H\) is an adjacent transposition, the entire passing inventory on \(k\) named sites is at most \(C^k\), for an absolute constant \(C\). The bound already follows by requiring the ordinary, unpunctured return matrix to have nullity one over \(\mathbb F_2\).

The hypothesis allows arbitrarily many transpositions and arbitrary assignments between the two lists of transpositions. For a lower construction, there are two ways outside this theorem. Corresponding chords can span other sites in at least one prefix, or a prefix can have cycles of length at least three. In particular a family of non-adjacent transpositions or triples of **variable assignment** can avoid the commuting squares used below. It must also satisfy the [unknown-arrow rank test](anchoring-cubic-return-components-from-known-arrows.md). One concrete algebraic candidate uses the three classes \(A_i,B_i,C_i\) of a clock with \(T^3=L\) on each class. Let \(Q\) advance through the classes with transports \(s,t,(st)^{-1}\). Then \(P=QT\) has order dividing three if and only if \(s t^{-1}s^{-1}t=L^{-1}\). Choosing between the local transpositions \((A_i,B_i)\) and \((B_i,C_i)\) lets the corresponding \(H\)-chords register different pairs of transports. A superexponential set passing the second clock and the return test has yet to be constructed this way.

## Why each transposition yields an oriented square

Write the full ordinary rows as
\[
          z_{iP}z_{iP^2}=z_{jQ}z_{jQ^2},\qquad j=iK^{-1}.
\]
Their abelian coefficient vectors sum to zero. The all-ones site assignment solves them. Passing the punctured test implies nullity at most one after restoring every ordinary row, since adding the pin then gives the trivial group. Thus the nullity is exactly one. For \(k>1\) no ordinary row can be identically zero even over \(\mathbb F_2\): the other \(k-1\) row vectors would still sum to zero. We may treat bounded \(k\) separately throughout.

Write an adjacent transposition as \((i,j)\) with \(j=iT\). If \(iQ=jQT=jP\), the row at \(j\) is tautological, since also \(jP^2=iQ^2\). Thus its image must have the forward orientation \(jQ=iQT=iP\). Put
\[
           a=iQ^2,\quad b=aP=j,\quad c=aQ=i,\quad d=bQ=cP .
\]
Use the bipartite incidence graph \(G\) whose vertices are the cycles of \(P,Q\) and whose edges are the sites. It is connected since \(T\) is full. Vertices have degree one or three. When the four displayed sites are distinct they are the edges of a simple four-cycle. Indeed \(c\) cannot lie in the \(P\)-orbit of \(a\): the only further possibility would be \(c=aP^2\) and hence \(d=a\). The same argument at \(Q\) separates its two vertices. The marked pair consists of the opposite edges \(b,c\).

On a given simple four-cycle the directed square, if it exists, is unique. In a triple there is exactly one direction in which one of its two prescribed sites immediately follows the other. At the two \(P\)-vertices and the two \(Q\)-vertices these directions must consistently orient the two pairs of parallel sides in the displayed square. This uniquely specifies the starting corner \(a\).

There are few collisions to consider. Always \(b\ne c\). If \(a=d\) with \(a,b,c\) distinct, \(P,Q\) preserve their three-element set, so \(k=3\). If \(a=b\), then \(P\) fixes \(a\) and \(c=d\). These are two leaves on the same \(Q\)-triple. If \(a=c\) the two leaves are on a \(P\)-triple instead. An equality \(d=c\) implies \(a=b\) by injectivity of \(Q\), and \(d=b\) similarly implies \(a=c\).

## Which square boundaries can be dependent?

For now discard the two-leaf configurations by the substitution below. Consider any nonempty collection of the remaining selected squares whose binary edge vectors sum to zero. Each of its \(s\) marked pairs is disjoint from every other marked pair. Its \(2s\) distinct marked edges each have to occur an odd number of times among the \(2s\) further corners \(a,d\). Hence each occurs there once and there are no other edges. Every edge of the union belongs to exactly two of these squares.

At any vertex of the union, let its incident edges be the vertices of a small graph and put one link edge for each square corner there. This link graph is loopless and two-regular on at most three vertices. It is connected and every two distinct incident edges occur together at a square corner. In particular the union has no parallel edges: such a corner would repeat their common opposite vertex in a simple square.

Work in one connected component of the union and denote its square count again by \(s\). Squares in it are connected by crossings of shared edges, by the preceding link observation. In the binary square-to-edge incidence map, a kernel vector has equal coefficients on the two squares using each edge. Its kernel therefore has dimension one. There are \(2s\) edges. With \(n\) vertices, connectedness gives edge-to-vertex incidence rank \(n-1\). Since square boundaries belong to its kernel,
\[
        1\le \chi=n-s\le 2 .
\]
The upper bound follows from \(s-1\le 2s-(n-1)\). The lower bound follows from \(3n\ge4s\) and \(s>0\). In particular \(s\le6\).

If \(\chi=1\) then \(s\le3\), and a simple bipartite graph on \(s+1\) vertices has fewer than \(2s\) edges in each of these cases. Thus \(\chi=2\) and the number of degree-two vertices in the union is \(6-s\). The possibilities are as follows.

* One face has too few vertices to support a four-cycle. Two require the same simple four-cycle twice, contrary to uniqueness of its directed square.
* For three faces the graph on five vertices with six edges is \(K_{2,3}\) or its transpose.
* For four faces it is \(K_{3,3}\) minus one edge. Index its three rows and columns, taking the missing position at the incomplete row and incomplete column. The two squares through the incomplete row must both be used, as must the two through the incomplete column. These are the four selected squares. Comparing the two complete columns on the three rows forces the same cyclic order on all rows, after formally completing the incomplete row. Analogously all columns have the same cyclic order. Choose coordinates to make the two forward moves unit increments modulo three. The two marked corners of every selected square then lie on the same diagonal of constant row-plus-column modulo three. Deleting one position from the grid leaves two diagonals of odd size three, so the four disjoint pairs cannot cover its eight positions.
* Five faces would give exactly one degree-two vertex. The sums of degrees on the two sides of this bipartite graph would differ modulo three.
* With six faces the vertices already have degree three within the component. Connectedness makes it the entire graph, of bounded size.

## Exact reductions of the two removable configurations

For two \(P\)-fixed leaves use the notation \(Q=(a\ c\ y)\) and \(K(a)=c\). The two ordinary rows give \(z_a=z_y=z_c\) by cancellation. In every other ordinary row the pair product for the \(Q\)-corner at \(y\) becomes \(z_y^2\). Remove the two leaves and make \(y\) a \(Q\)-fixed point. This is an invertible elimination in the full ordinary presentation. In the clock, the consecutive sites \(y,c,a\) collapse to \(y\).

In a three-face \(K_{2,3}\) with the two degree-three vertices on the \(P\) side, the two \(P\)-rotations have the same cyclic order: each of the three pairs of their columns lies in one of the directed squares. The directions of the \(Q\)-steps between these rows agree in all columns, again because every pair of columns occurs. Choose indices modulo three so the local data read
\[
          P=(a_0\ a_1\ a_2)(c_0\ c_1\ c_2),\qquad
          Q=(a_i\ c_i\ e_i)\ \ (0\le i<3).
\]
Every \(e_i\) is the third edge at a degree-three \(Q\)-vertex. The switches are \((c_i,a_{i+1})\). Their images are \((e_i,c_{i+1})\). The row at \(a_{i+1}\) gives \(z_{a_{i+2}}=z_{e_i}\) by cancelling the common last letter. The row at \(c_i\) gives \(z_{c_{i+2}}=z_{e_{i+1}}\) by cancelling the common first letter. Hence the product at the \(Q\)-corner of \(e_i\) becomes
\[
                 z_{a_i}z_{c_i}=z_{e_{i+1}}z_{e_{i-1}}.
\]
Delete the six private sites and install the single \(Q\)-triple \((e_0\ e_1\ e_2)\). This is again an exact elimination. In the numerical clock the three consecutive sites \(e_i,c_{i+1},a_{i+2}\) collapse to \(e_i\).

For both reductions restrict \(K\) to the surviving transpositions. Compress the indicated intervals in \(T\). This gives precisely the new \(Q^{-1}P\), by the displayed local rotations. For every retained site the projection of its old \(Q\)-image is its new \(Q\)-image. In each three-site interval the first two sites were paired in \(H\) by a switch just removed. At most one site there can therefore be an image of a remaining \(K\)-endpoint. It follows that all remaining switches and their image pairs are still adjacent and coherent in their respective clock orders.

The transpose reductions follow by exchanging \(P\) and \(Q\). This reverses \(T\). The ordinary rows exchange sides under the index bijection \(i\mapsto iK\). The new image matching is \(P^{-1}KP=T^{-1}HT\); if the old ordered images were \(h,hT\), the reversed pair has new ordered images \(hT^2,hT\) in the reversed clock. Thus the same hypotheses apply. All reductions preserve ordinary nullity one, which is the only consequence of passing used here.

## Counting the remainder

Repeat either reduction as long as it applies. In an unbounded-size reduced graph there are no dependencies among its selected square vectors, by the classification above. Let \(s\) be their number. Any vector of the binary cycle space of \(G\) takes value zero at fixed-point edges and has sum zero at each genuine triple. If it has equal values on every marked pair, it solves the ordinary return rows. The constant-one solution lies outside the cycle space, since all vertex degrees are odd. Nullity one therefore gives
\[
                \dim Z_1(G;\mathbb F_2)\le s .
\]
Independent square boundaries already give \(s\) dimensions. Contract each connected component of their edge union. Cycle ranks add under these contractions, so the quotient graph is a tree.

A connected edge union of simple squares in a subcubic graph admits only exponentially many unrooted descriptions in its edge count. Start with one square. Add squares sharing vertices with the existing union, using only additions that introduce a new edge. Squares meeting at a vertex must share an edge there by the degree bound. The initial union has at most four unused degree slots, measured with respect to degree three. An addition with two new vertices attaches a three-edge path at an old edge and consumes two slots while introducing two. With one new vertex it consumes at least two slots and introduces at most one. With no new vertices it only consumes slots. Thus there are always at most four attachment slots. Each addition can be specified from a constant-size menu: name an old slot used by a new edge, then trace the four-step square, using bounded-degree choices for old edges, fresh vertices, or one of the other old slots for a new edge. Each addition increases the edge count. Once the graph is given, the selected subset of its simple four-cycles costs an additional \(O(|E|)\) bits, since bounded degree gives only \(O(|E|)\) candidates.

Root the quotient tree and order its edges locally. Its vertices either carry one of these components with at most four attachment slots or are original vertices of degree at most three. A plane tree and these decorations have an exponential code in the original size. The bipartite types, local rotations and designated opposite pairs also cost \(O(k)\) bits. Reinstating the suppressed configurations is a bounded-size vertex substitution at a degree-one or degree-three vertex. Record the substitutions by ordered trees with a bounded number of children and a bounded local choice at each node, including the correspondence of the at most three attachment ports. Their total size is \(O(k)\) since each substitution adds at least two sites. Finally choose an origin in the full clock \(T\) to recover the prescribed numerical names. This proves the asserted exponential bound.

[Free-word and clock checks of both substitutions, and the four-face obstruction](verify_adjacent_cubic_substitutions.py)
