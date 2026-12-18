# The two cycle systems in a return tree and a four-sheet free factor

Take the free stabilizer of the one-tetrahedron action of the flag mother
group. Write its two return permutations as \(A,W\) and put
\(D=T^{-1}AT\), \(P=AD\), \(W=TP\) and
\(E=W^{-1}AW=P^{-1}DP\). Products of permutations apply the right
factor first. Assume that the bipartite graph of the cycles of \(A,W\),
with one sheet edge per incidence, is a tree. The following statements
concern arbitrary extensions \(T\) of this one rooted return action.
[Mother and overlap convention](the-overlap-presentation-for-the-one-tetrahedron-return-pair.md)

## A two-terminal description from the given return action

Let \(K\) be the bipartite incidence graph of the cycles of \(A,E\).
It is a subgraph of a two-terminal series-parallel multigraph. If \(A\)
has no fixed point, the graph itself is connected and two-terminal
series-parallel. In particular the sheets then form one
\(\langle A,E\rangle\)-orbit. This holds before imposing any condition
on the filled point stabilizer.

To prove it, make two vertices \(b_L,b_R\) for each \(A\)-cycle \(b\).
The right copy represents the \(E\)-cycle \(W^{-1}b\). A sheet \(i\)
connects the left node of its own \(A\)-cycle to the right node of the
\(A\)-cycle of \(Wi\). Thus a white node of the return tree, with
neighbour list \(b,b_1,\ldots,b_j\) in its \(W\)-order, supplies
\[
 b_Lb_{1,R},\ b_{1,L}b_{2,R},\ldots,\ b_{j,L}b_R.
\]
For \(j=0\) it supplies the edge \(b_Lb_R\). Root the return tree at
any black node. The child branches of a black node join in parallel
between its two copies. The contribution of a white child consists of
the displayed individual edges in series with the networks from
\(b_{i,R}\) to \(b_{i,L}\) at its black children. An empty black
subtree can be treated as a temporary terminal edge and that edge
deleted at the end. When every black valence is at least two there
are no empty black subtrees. Every descendant network then connects
its terminals, proving the connected assertion.

## A map of the two Schreier incidence graphs

Let \(M\) be the bipartite graph of the cycles of \(A,D\). For every
sheet \(i\) direct its edge from its \(A\)-cycle to its \(D\)-cycle.
Identify the white vertices of \(K\) with those of \(M\) by \(P\), and
the black vertices by the identity. Define a graph map \(f:K\to M\) on
each edge by the path
\[
                       i,\ (Di)^{-1},\ ADi .
\]
The first two edges meet at their common white node. The last two meet
at their common black node. The terminal vertex is the white node
corresponding to the \(E\)-cycle of \(i\). Each edge of \(M\) occurs
precisely three times in these paths, once in each position. The paths
are reduced when \(A\) has no fixed points because \(D\) is its
conjugate. In that case the resulting map of subdivided graphs is an
immersion. Its initial and terminal germs are bijections at the
original vertices on each shore.

When \(K\) is connected, the overlap group is exactly
\[
                   \pi_1(M)/\langle\!\langle f_*\pi_1(K)
                                    \rangle\!\rangle_{\pi_1(M)}.
\]
For a direct presentation, choose one root and a spanning tree in
\(K\). In any based representation of the quotient, transport the
vertex coordinates along the images of the tree paths. The resulting
edge labels give product one on every \(f\)-path because the
remaining edges of \(K\) close up to killed loops. This choice of
coordinates is unique with the root coordinate fixed: the vertex
map is a bijection. Conversely any edge labelling with identity on
every such path gives a based quotient representation. The relators
on these labels are exactly
\(x_i x_{Di}^{-1}x_{ADi}=1\), giving the stated identification.
In the common return tree the overlap theorem identifies this with
the filled point stabilizer itself.

## Explicit overgroups of index at most four

Suppose \(A\) has no fixed points. The subgroup \(f_*\pi_1(K)\) is a
free factor in a subgroup of \(\pi_1(M)\) of index at most four.
Root all graphs over a specified sheet vertex. At each vertex \(v\) of
\(M\), its cyclic order is that of its permutation cycle. The interior
turns of the three-step paths are the successive pairs in this
cyclic order. In valence two the two turns are distinct occurrences.
Assign each turn a colour from \(1,2,3\), so consecutive turns have
different colours, independently at all vertices. Assign colour zero
to the original \(K\)-vertex lying over \(v\).

Give each vertex of \(M\) four sheets named \(0,1,2,3\). The three
occurrences of an \(M\)-edge prescribe three lifts, with three
different names at each endpoint. Indeed at each end one name is zero
and the other two are the colours of the two incident turns. There is
a unique way to match the remaining sheet pair. This constructs a
four-sheet covering graph in which the three-step map lifts. The lift
uses each of its traversed edges only once. Its image is the original
subdivided \(K\) modulo identifications of vertices. Such a quotient
contains \(\pi_1(K)\) as a free factor: first join each pair to be
identified by an extra edge, then contract a forest of those added
edges. A connected subgraph in its ambient covering graph likewise
gives a free factor. Taking the rooted component proves the assertion.

If \(A\) has a cycle of odd length, these covers are connected. Every
one of the four sheets occurs in the lifted image at that cycle
vertex, and \(K\) is connected. In this case the number of distinct
rooted covers produced by these choices is exactly
\[
                   \prod_{v\in V(M)}
              \frac{2^{\deg(v)}+2(-1)^{\deg(v)}}{6}.
\]
The numerator counts proper three-colourings of a cycle, including
six colourings for the two distinct turns in valence two. It follows
by tracing powers of the three-by-three matrix with zero diagonal
and ones elsewhere, with eigenvalues \(2,-1,-1\). A rooted cover
isomorphism must take the lift of the specified \(f\)-map to the
other lift by path uniqueness. Consequently it fixes zero at every
vertex and carries each turn's colour to its corresponding colour.
Conversely independently renaming the three other sheets gives
exactly these isomorphisms. At least two turn colours occur everywhere,
so these renamings act freely at every vertex.

If all the cycle lengths are even, alternately use only colours
one and two at each vertex. The three used sheets give a connected
three-sheet cover by the same argument. All choices of the two
alternations are equivalent over the root. This is a statement about
the two incidence graphs and their local subgroup.

In a successful extension every connected four-sheet cover constructed
here has primitive monodromy, hence image \(A_4\) or \(S_4\).
Indeed \(f_*\pi_1(K)\) lies in a point stabilizer and must normally
generate the image. In an imprimitive action its point stabilizer
preserves its two-point block and maps trivially to the transitive
two-block quotient. In the three-sheet construction the same argument
excludes the regular cyclic action, leaving \(S_3\). These finite
tests alone do not count the extensions \(D\) of the specified
series-parallel graph.

## All the presentations above one tree have one Whitehead graph

Keep the cyclic relators \(x_i x_{Di}^{-1}x_{ADi}\) as written. The
Whitehead graph of this one-vertex triangular presentation is
independent of the extension, after naming the negative germs
separately from the positive germs. In fact its treewidth is at most
four, even if \(A\) has fixed points. The pairing of a positive germ
with the negative germ of the same generator still depends on the
extension.

A corner from one letter to the next joins the inverse germ of the
first to the germ of the second. The three corners therefore give
the \(D\)-cycles on negative germs, the \(A\)-cycles on positive
germs, and the matching from \(+i\) to \(-Pi\). Renumber negative
germs by \(P^{-1}\). The matching is now the identity and their
cycles follow \(E\). Finally rename those right-side indices by
\(W\). There are two ports \(L_i,R_i\) per edge \(i\) of the
original return tree. Its black nodes contribute the two copies of
each actual \(A\)-cycle on their incident ports. A white node
contributes the matching edges \(L_iR_{Wi}\).

For a tree decomposition temporarily add all edges \(L_iR_i\).
Each black-node piece is then a circular ladder, with corresponding
ports occurring in the same order on both sides. Each white-node
piece is an even cycle, with the same conclusion for the underlying
simple graph at valence one or two. Each circular ladder has a path
decomposition of width at most four. After reserving column zero,
form an ordinary open ladder on the other columns. For each
consecutive pair of columns \(j,j+1\) use the bags
\(\{L_j,R_j,L_{j+1}\}\) and
\(\{R_j,L_{j+1},R_{j+1}\}\) in sequence. Include both vertices
of column zero throughout, so the wraparound edges are covered.
The ladders on fewer than three columns admit a single bag of size
at most four. The white even cycles have width at most two. Across
each returning tree edge the two pieces share the clique
\(\{L_i,R_i\}\). Join their decompositions at bags containing that
pair. The tree of pieces ensures the resulting decomposition is a
tree and occurrences of each vertex remain connected. Deleting the
temporarily added edges proves the width bound for the indicated
Whitehead graph. This decomposition records the cyclic relators
before cyclic free reductions at repeated letters.
