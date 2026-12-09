# The complementary matching family as subgroup conjugacy classes

The matching-only inverse in [the complementary decoder](complementary-matching-decoder.md) gives a structured family of subgroup conjugacy classes, not merely labelled permutation tables. This does not yet give sphere triangulations. It retains the group-theoretic input while simplifying what a prospective sphere carrier has to preserve.

Let B=2^h, h≥3, and use complementary choices at spatial siblings. There are exactly (h!)^(B/4) matching programs on the ordered tree and ordered slot banks. They have Bh slot stations. The final station matching and the spatial tree recover the program without retaining the old caps or query history.

## A cubic graph on exactly Bh+2B vertices

Keep the B−1 internal vertices of the rooted complete binary tree. Replace each leaf by a cycle with its h station vertices and one extra socket vertex; its former parent edge ends at the socket. Add the prescribed matching edge at each station. Finally join the root to a new cap vertex with one loop at that vertex. The root had degree two, and the cap's loop contributes two to its degree. Every vertex of the resulting connected multigraph has degree three. Its vertex count is

    v = (B−1) + B(h+1) + 1 = Bh+2B.

There are 3v/2 edges. A fixed finite palette of edge and vertex roles records the tree, bank cycles, station matching, sockets, root and cap. The graph with those roles recovers the original tree and cyclic banks. Reading child orders and bank origins and directions has multiplicity at most

    2^(B−1) (2h)^B.

The extra socket actually specifies a bank origin, but the larger bound is sufficient. Erasing the finite palette loses at most K^v graph types for an absolute K: on any uncoloured graph there are only a fixed number of choices per vertex and edge for that palette. The construction therefore gives at least

    (h!)^(B/4) / [2^(B−1) (2h)^B K^v]

uncoloured cubic graph types. Their logarithmic count is

    (B/4) log(h!) − O(Bh) = (1/4 + o(1)) Bh log h.

Loops and multiple edges are allowed here, as in the dart description below. No conversion to a simple graph is needed for the group statement.

## Fixed generators and conjugacy

Choose a cyclic order of the three darts at every graph vertex. On its d=3v darts let a reverse an edge and b turn once around a vertex. Thus a is a fixed-point-free involution, b is a product of 3-cycles, and connectedness makes the action of

    G = <a,b | a^2=b^3=1> = C2 * C3

transitive. Each such unbased transitive G-set is a subgroup conjugacy class of index

    d = 3Bh+6B.

An isomorphism of these G-sets commutes with the two specified generators and induces an isomorphism of the underlying cubic graphs. Choosing one rotation system for each graph preserves the preceding lower count. No division by d! is needed: dart labels are discarded through G-set isomorphism, and distinct graph types cannot become isomorphic in that passage.

The stabilizer H is torsion-free. Every nontrivial finite-order element of C2*C3 is conjugate into a factor, whereas the two factor actions have no fixed darts. The quotient of the Bass–Serre tree is therefore a finite graph with d/2 vertices of the first type, d/3 of the second type, and d edges. Consequently

    rank(H) = d − d/2 − d/3 + 1 = d/6 + 1.

All these subgroups are abstractly free of that same rank. Their distinctness is their placement in the fixed group, equivalently their unbased generator-labelled Schreier actions. Along this sequence of indices, their number is exp(Ω(d log log d)). The matching inverse distinguishes them; the abstract free-group isomorphism type does not.

## Remaining geometric target

Suppose a fixed positive fraction of this counted family has S³ triangulation carriers of at most C Bh f(h) tetrahedra, with at most exp(O(N)) possible decoded graphs from a carrier of N tetrahedra. Then f(h)=o(log h) suffices for a superexponential sphere lower bound. A finite palette on a specified subcomplex has only exp(O(N)) possible readings, since an N-tetrahedron triangulation has O(N) faces of every dimension. Selecting an exact output size loses only the logarithm of the size budget.

The cyclic registration and relative pool moves do not yet establish this carrier hypothesis. Constructing the free subgroup or realizing its graph as an abstract spine does not supply the complementary ball or the tetrahedron cost of filling it in S³.
