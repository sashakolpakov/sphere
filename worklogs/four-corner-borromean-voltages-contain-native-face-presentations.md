# Four Borromean corner voltages contain native face presentations

There is an exact algebraic transfer from arbitrary orientable
four-coloured tetrahedron tables to the Borromean commutator-cover
stratum, at constant degree overhead. The subsequent [marked PL comparison](exact-pl-transfer-from-borromean-six-cusp-to-native-shadow.md) proves a meridian-preserving base identification sufficient for [sphere fillings in every degree](expanding-sphere-fillable-borromean-schreier-covers.md).

Use the literal rectangle convention of
[the opposite-corner theorem](opposite-borromean-voltages-and-planar-dessin-sphere-fillings.md).
On \(s\) sheets put
\[
              e_{00}=P,\quad e_{03}=R,\quad
              e_{30}=S,\quad e_{33}=Q,
\]
with the other twelve edge voltages identity. The exact table is
\[
\begin{array}{c|cccc}
a\backslash b&0&1&2&3\\ \hline
0&P^{-1}&1&R&R^{-1}P\\
1&1&1&1&1\\
2&S&1&Q^{-1}&QS^{-1}\\
3&S^{-1}P&1&R^{-1}Q&Q^{-1}RP^{-1}S
\end{array}.                                                     \tag{1}
\]
Here \(r_{ab}=e_{ab}^{-1}e_{a+1,b}e_{a+1,b+1}^{-1}e_{a,b+1}\).

## Exact ordinary elimination

The identity edges contain the seven-edge spanning tree
\[
                  e_{01},e_{02},e_{10},e_{11},
                  e_{13},e_{21},e_{31}.
\]
The five ordinary rectangle types
\[
                       (0,1),(1,0),(1,1),(1,2),(2,1)
\]
successively eliminate \(e_{12},e_{20},e_{22},e_{23},e_{32}\).
Each has \(s\) individual elevations. Killing them leaves the
Schreier graph of the four free generators on \(s\) vertices,
of rank \(3s+1\). Thus (1) is the exact reduced peripheral table,
not only a table of permutation values.

## Six native bicolour types

Set \(R=P\) as permutations. Each \((0,3)\) rectangle has trivial
voltage, and its \(s\) elevations give actual relations identifying
the physical \(R\)-edges with the corresponding \(P\)-edges.
After this elimination the graph has three permutation edge
families on \(s\) vertices and rank \(2s+1\). The distinct remaining
peripheral types, up to inversion, conjugacy and duplicates, are
\[
                  P,\quad Q,\quad S,\quad
                  QS^{-1},\quad S^{-1}P,\quad P^{-1}Q.             \tag{2}
\]
Select them from original rectangle families
\[
                       (0,0),(2,0),(2,2),
                       (2,3),(3,0),(3,2).                        \tag{3}
\]
The \((0,2)\) family is another pure-\(P\) family. The \((3,3)\)
word becomes \(Q^{-1}S\), conjugate to the inverse of \(QS^{-1}\).
These duplicates add no normal relations. All other types are
trivial after the eliminations.

Let \(\mathcal T(P,Q,S)\) be the bipartite four-coloured
tetrahedron table on \(2s\) chambers with row matchings \(I,P,Q,S\).
Contract its colour-zero perfect matching in the dual graph.
The resulting graph has \(s\) vertices and three permutation edge
families. Its six bicolour boundaries are exactly (2).
Consequently the Borromean covering group modulo the normal
closure of all peripheral subgroups is the group of the native
dual two-complex. For a valid closed 3-manifold table this is
\[
                              \pi_1|\mathcal T(P,Q,S)|.          \tag{4}
\]
because the remaining dual 3-cells are balls attached on spheres.
For a table with nonspherical vertex links, retain the dual
two-complex formulation instead: coning such links can kill
additional fundamental group, and is not included in (4).

Indeed the quotient of the Borromean group onto \(C_4*C_4\)
kills the third meridian. The first two lifted peripheral groups
then vanish: meridians become fourth powers, and longitudes
become trivial when the third meridian is killed. All remaining
peripheral relations are exactly the rectangle elevations (1).
Every Dehn filling therefore still surjects onto (4). If the
native table is a closed 3-manifold and a filling is \(S^3\), the
native manifold must itself be \(S^3\).

## Information and cost

Gauge normalization along the displayed identity tree is unique
up to simultaneous sheet relabelling. Thus the triples
\((P,Q,S)\), up to simultaneous conjugacy, are exactly retained
in these covers over the marked base. The degree over the fixed
Borromean parent is \(16s\). Passing from conjugacy in its
index-16 commutator subgroup to conjugacy in \(C_4*C_4\) loses
at most a factor of 16, not \(s!\).

The \(5s+s\) helper components have total literal rectangle
length \(24s\). Each selected family in (3) has total length
\(4s\); all six together cost at most another \(24s\). Fixed
local framing templates therefore give an actual \(O(s)\)
filling mesh. This does not identify the filled manifold.

## The labelled local comparison

Surgery on the \(6s\) primitive helpers leaves the ambient
\(\#^{\,2s+1}(S^2\times S^1)\). The remaining curves undergo
actual handle slides during the cancellations. In particular
the \((3,2)\) family originally uses \(R\), while \((3,0)\)
uses \(P\). Equality of reduced words does not identify their
transported embeddings.

A stronger sufficient local statement is that the six transported
families (3), with suitable fixed local framings, are the actual
dual 2-handle attaching curves of \(\mathcal T(P,Q,S)\), on the
boundary of its dual graph handlebody with product framings.
A finite relative block comparison compatible with arbitrary
sheet gluings would suffice.

The \(s=1\) test target has six cusps. Fill the first two cusp
families by meridians. Longitude-fill helper types
\[
                       01,10,11,12,21,03.
\]
Retain \(00,20,22,23,30,32\), and meridian-fill the other third
types \(02,13,31,33\). The intended target is the native
two-chamber dual-handlebody link. Its comparison must include
peripheral maps, not only presentations or homology.

## The excess 2-handles have an exact remedy

Assume that labelled local statement, and let the native table
be a closed connected 3-manifold with \(V\) vertices. It has
\(2s\) tetrahedra, \(4s\) triangles, and \(E=2s+V\) edges.
Thus the six families contain \(2s+V\) components, while the
dual graph handlebody has genus \(2s+1\). The surplus \(V-1\)
must not be ignored.

Choose a spanning tree of the **primal** one-skeleton and omit
its \(V-1\) dual 2-handles. This merges the vertex-dual
3-balls along a tree. The remaining \(2s+1\) handles attached
to the graph handlebody give
\(\mathcal T\setminus\operatorname{int}B^3\).
Taking a product with an interval identifies the corresponding
four-dimensional 0/1/2-handlebody with
\[
                  (\mathcal T\setminus\operatorname{int}B^3)
                                      \times I.
\]
Its incoming boundary is the doubled graph handlebody. When
\(\mathcal T=S^3\), the completed handlebody is
\(B^3\times I\cong B^4\), so its surgery boundary is \(S^3\).

This handles the surplus geometrically. The meridian-preserving comparison is now established without prescribing individual free generators. The [all-degree proof](expanding-sphere-fillable-borromean-schreier-covers.md) uses this freedom; the count of successful triples remains open.
