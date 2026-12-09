# Torus decompositions bound the entropy of linking parity graphs

For an \(m\)-component link \(L\subset S^3\), let \(\Lambda(L)\) be the
unlabelled simple graph whose vertices are its components, with adjacency
given by linking number modulo two. Orientations do not affect this graph.

There is a leaf tree for \(\Lambda(L)\) in which every edge cut has
\(\mathbb F_2\)-rank at most one. All its internal vertices have degree
three except for vertices arising from hyperbolic pieces of the link
exterior. An effective degree \(d_H\) is the number of branches at such a
vertex which still contain link components after empty branches have been
pruned; vertices of degree at most two can be suppressed.

Consequently:

1. If the link exterior has no hyperbolic JSJ pieces, then
   \(\operatorname{rw}(\Lambda(L))\le1\). There are only
   \(\exp(O(m))\) possible unlabelled parity graphs in this sector.
2. Among links whose parity graph is a permutation graph, the number of
   graph types admitting such a tree with
   \[
                  \sum_H d_H\log(d_H+1)\le S
   \]
   is at most \(\exp(O(m+S))\).
3. The same estimate holds when the parity graph is any circle graph.
   Thus it also applies to the matching graphs obtained by the branched
   double-cover construction.

These count **parity graphs**, not link isotopy types or sphere
triangulations. In particular, no bound on the complexity of a hyperbolic
piece is assumed or deduced from its effective degree.

## A torus gives a rank-one cut

An embedded torus \(T\subset S^3\) separates it into compact connected
pieces \(X,Y\). With coefficients in \(\mathbb F_2\), Mayer--Vietoris gives
\[
                 H_1(T)\cong H_1(X)\oplus H_1(Y).
\]
Alexander duality gives \(b_1(X)=b_1(Y)\), so both groups have dimension
one. Linking of disjoint cycles in the two interiors factors through
\[
                    H_1(X)\times H_1(Y)\longrightarrow\mathbb F_2.
\]
Indeed, changing a cycle by a boundary in its own side cannot change its
linking with a cycle in the other side. Thus the matrix of linking
parities across \(T\) has rank at most one. No incompressibility or
unknottedness assumption on \(T\) is needed.

A splitting sphere gives rank zero. These assertions also permit empty
sets of link components on one side.

## Refining the Seifert pieces

First split \(L\) into its nonsplit sublinks. Apply the construction to
each in its own capped ambient three-sphere, and join their leaf trees
by a binary tree of rank-zero cuts. This avoids any need to put JSJ
structures on pieces with spherical boundary.

The exterior of a nonsplit link is irreducible. Its boundary is
incompressible except in the one-component unknot case, which is a solid
torus and can be handled directly. The JSJ decomposition, with the
geometric decomposition of the atoroidal pieces, has Seifert and
finite-volume hyperbolic pieces. This is the standard torus-boundary
form of geometrization; see, for example,
[Lackenby, §4, opening description of JSJ pieces](https://people.maths.ox.ac.uk/lackenby/charslope300617.pdf#page=7).

Every Seifert piece embedded in \(S^3\) has an orientable genus-zero base.
Here is the elementary reason needed for this construction.

* A nonorientable base has an embedded orientation-reversing loop avoiding
  its exceptional points. Its preimage is an embedded Klein bottle.
  There is no closed nonorientable surface embedded in \(S^3\).
* An orientable positive-genus base has a nonseparating simple closed
  curve avoiding its exceptional points. Its inverse image is a
  nonseparating torus in the piece: cutting the base along that curve
  leaves it connected. The resulting path between the two sides would
  also make the torus nonseparating in \(S^3\), which is impossible.

Remove small solid-torus neighbourhoods of the exceptional fibres.
The remaining base is planar with boundary. Cut it into pairs of pants
by disjoint curves and lift those curves to vertical tori. Each pants
piece has three boundary tori. A disk or annulus base gives a piece of
degree at most two. The removed exceptional-fibre tubes are solid-torus
leaves containing no component of the original link.

Add one marked leaf for each original link component, across the
boundary of its tubular neighbourhood. All the cutting tori separate
the ambient sphere, so the dual graph is a tree. The extra vertical
tori are genuine embedded tori; they need not be JSJ tori or
incompressible for the rank-one argument.

Prune all branches with no marked leaves and suppress vertices of
degree two. A resulting edge represents the same partition of marked
leaves as an edge along its old path, so its cut still has rank at most
one. The remaining non-hyperbolic internal vertices have degree three.
The only higher-degree vertices are retained hyperbolic pieces, with
degrees \(d_H\) as defined above. A hyperbolic piece adjacent to no
surviving marked branch contributes nothing. Deal separately with
\(m=0,1,2\), for which there are only finitely many graphs.

If no hyperbolic piece remains, this is directly a rank decomposition
of width at most one. The exponential count below does not require the
classification of rank-width-one graphs.

## Exact graph labels at the tree vertices

The following argument is purely combinatorial. Let \(G\) be any graph
and \(T\) a tree with leaf set \(V(G)\), all of whose edge cuts have
rank at most one over \(\mathbb F_2\).

At an internal node \(x\), the incident branches partition \(V(G)\)
into nonempty packets \(V_1,\ldots,V_d\). For a packet \(V_i\), call a
vertex active if its neighbourhood outside \(V_i\) is nonempty.
Rank at most one over \(\mathbb F_2\) means all nonzero external rows
are identical. If \(V_i\) has active vertices, choose one, \(a_i\);
otherwise choose any vertex in that packet.

For distinct packets \(V_i,V_j\), their cross adjacency is either
empty or is the complete bipartite graph between their active sets.
To verify this, start with one cross edge. Equality of nonzero
external rows at the first packet gives all its active endpoints;
the same statement at the second packet gives all active endpoints
there. Thus the graph
\[
                         Q_x=G[\{a_1,\ldots,a_d\}]
\]
on the \(d\) incident ports is independent of the choices of active
representatives. An inactive packet gives an isolated port.
Crucially, \(Q_x\) is an **induced subgraph** of \(G\), not an arbitrary
quotient which might leave the permutation-graph class.

The labels \(Q_x\) recover all of \(G\). Two leaves \(u,v\) are adjacent
exactly when, at every internal node on their tree path, the two path
ports are adjacent in \(Q_x\).

For completeness, if \(uv\) is an edge then both endpoints are active
at every separating packet, so each local adjacency is one. Conversely,
start at \(u\). The first local adjacency gives a neighbour of \(u\)
in the next branch, making \(u\) active for the cut at the next node.
Its external row therefore agrees with the active representative
used there. The next local adjacency extends this assertion toward
\(v\). Induction along the path gives \(uv\in E(G)\).
Zero-rank cuts cause isolated ports, so they are handled by the same
rule. For a tree consisting only of two leaves, retain its one
adjacency bit.

This is the accessibility decoder for a graph-labelled split tree,
but no canonical split-decomposition theorem is needed here.
For the general framework see
[Gioan--Paul, graph-labelled trees](https://arxiv.org/abs/0810.1823).
There are no separately recorded subsets of active leaves: their
propagation is already determined by these local labels.

## Counting the labelled trees without labelling the original vertices

After the pruning and suppression, the tree has \(m\) leaves, at most
\(m-2\) internal vertices and \(O(m)\) total ports. Choose an arbitrary
root and plane ordering and encode the resulting plane tree. This
costs \(\exp(O(m))\) possibilities. Its port names and leaf traversal
order are now fixed; there is no extra permutation of the original
graph vertices.

At a degree-three node there are at most eight simple graph labels.
This proves the exponential count when all internal degrees are at
most three, for arbitrary parity graphs.

If \(G\) is a permutation graph, each \(Q_x\) is one too. A graph on
\(d\) named ports can be specified by two linear orders of those
ports, with adjacency given by their opposite orderings. There are
at most \((d!)^2\) such records. Hence the high-degree labels cost
\[
 \prod_H(d_H!)^2
        \le \exp\!\left(O\!\left(\sum_Hd_H\log(d_H+1)\right)\right).
\]
Combining with the plane-tree and degree-three labels proves the
stated \(\exp(O(m+S))\) bound.

For circle graphs the same argument uses a cyclic word with each of
the \(d\) named chord labels appearing twice. There are at most
\((2d)!\) records, with the same logarithmic estimate. Circle graphs
are closed under induced subgraphs by deleting chords.

Since \(\sum_Hd_H=O(m)\) in the pruned tree, a uniform bound \(d_H\le D\)
gives \(\exp(O(m\log(D+1)))\) possible permutation or circle graphs.
In particular a fixed bound on these degrees permits only exponential
graph entropy. A factorial source therefore requires increasingly
large effective hyperbolic junctions, or equivalently a large total
\(\sum_Hd_H\log(d_H+1)\). The theorem supplies no additional
tetrahedral cost for those junctions.

## Independent audit

Words independently checked the graph decoder, including zero-profile
packets: choosing active representatives is legitimate by the two
rank-one cut factorizations, and recomposition along a tree edge
recovers the accessibility product. The topological argument above
uses actual separating tori and independently supplies the required
cut tree.
