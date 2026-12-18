# Recoverable linear-size retriangulation with edge degrees at most nine

Every connected closed oriented generalized triangulation with $N$ tetrahedra has a simplicial retriangulation of the same manifold with at most $4608N$ tetrahedra and maximum edge degree nine. Forgetting the recovery marks introduces at most $\exp(O(N))$ ambiguity. Bounded vertex stars are not needed for this assertion or its Coxeter-group consequence.

The dual-cell and coning method, including the bound nine, is classical: Frick's Theorem 3.36 uses the polygon construction of Lemma 3.26 and cones the dual-ball boundaries. His polygons include interior vertices. Here zigzag triangulations give a direct size bound, and two subsets of output simplices give a decoder. Huszár–Maria use different polygon triangulations to control treewidth too. No priority claim is made for bounded edge valence. [Frick, Section 3.7, PDF page 64](https://api-depositonce.tu-berlin.de/server/api/core/bitstreams/90961972-2e0b-4b4e-bc23-17bd46322906/content#page=64) · [Huszár–Maria, Section 4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol367-socg2026/html/LIPIcs.SoCG.2026.58/LIPIcs.SoCG.2026.58.html#S4)

## Construction

Take two barycentric subdivisions, obtaining an honest simplicial triangulation $P$ with $M=24^2N$ tetrahedra. In its dual cell decomposition, the polygon for an edge $e$ has $k_e$ distinct boundary vertices. Distinct polygons meet in at most one dual edge or one vertex: their intersection is the dual block of the union of their primal edges, when that union is a simplex.

Triangulate each polygon without new vertices by a zigzag, removing ears alternately from the two ends of an interval of remaining vertices. Each vertex acquires at most two diagonals and meets at most three polygon triangles. These polygon triangulations give simplicial boundary spheres for the dual 3-balls. Cone each to its own interior vertex. The polygon intersection property and the distinct cone vertices prevent duplicate simplices. Relative ball replacements preserve the oriented PL manifold.

Each polygon contributes $k_e-2$ triangles to each of its two incident balls. The output size is exactly
\[
  2\sum_e(k_e-2)=12M-4E(P)=8M-4V(P)\le4608N,
\]
using $\sum_e k_e=6M$ and $E(P)=M+V(P)$ for a closed 3-manifold.

## Edge degrees

There are three edge types. A polygon diagonal has two triangles in each of two balls, hence degree four. An old dual edge lies on three polygons, with a tetrahedron on either side of each, hence degree six. A cone edge has degree equal to that of its endpoint in the ball boundary. Three polygons meet there, so its three old edges and at most two diagonals from each polygon give degree at most $3+3\cdot2=9$. Thus all degrees lie between three and nine.

## Recovery

Mark the triangles of the dual 2-skeleton and the edges of the old dual graph. Joining marked triangles across edges outside the marked graph recovers the polygons. Joining tetrahedra across unmarked triangles recovers the balls. Their incidences recover the dual cell decomposition and the face poset of $P$. There are only $\exp(O(N))$ choices of these two subsets.

For each barycentric inverse, choose the four dimension colours on one flag tetrahedron and propagate them across faces. The missing colour is forced at each crossing; colours and flag adjacency recover the previous face-pairing table. There are at most $24^2$ choices through both inverses. Therefore each unmarked output has at most exponentially many compatible original triangulations. [Dimension-colouring audit](audit-links.md)

If $s(N)$ counts oriented sphere triangulations and $s_9(m)$ counts those with edge degrees at most nine, this proves
\[
 s_9(N)\le s(N)\le\exp(O(N))\sum_{m\le4608N}s_9(m).
\]
Every integer from three through nine divides $2520$. Consequently the exponential sphere bound is also equivalent to an exponential bound for triangulations whose edge degrees divide $2520$, or for the corresponding torsion-generated subgroups of $[3,3,2520]^+$. That upper estimate remains open. [Exact subgroup criterion](sphere-coxeter-quotient.md)

## A smaller fixed quotient and preservation of a knot

A slightly larger polygon construction restricts the possible degrees to $\{4,5,6,9\}$. Inside a dual $k$-gon with cyclic vertices $a_i$, insert a $k$-gon with vertices $b_i$. Triangulate the intervening annulus by
\[
 (a_i,a_{i+1},b_i),\qquad (a_i,b_i,b_{i-1})
\]
with indices modulo $k$. Triangulate the inner polygon by the same zigzag. Each old boundary vertex has exactly two inward neighbours. Each new polygon vertex has degree four, five or six: two outward neighbours and two to four neighbours in the inner polygon triangulation.

After coning the dual balls, the radial edges to old dual vertices have degree exactly nine. Radial edges to polygon-interior vertices have degrees four, five or six. The old dual edges have degree six, and all other edges in polygons have degree four. There are $3k_e-2$ triangles per polygon, so the number of tetrahedra is
\[
 2\sum_e(3k_e-2)=36M-4E(P)=32M-4V(P)\le18432N.
\]
In this four-degree construction the degree-nine edge graph already recovers the vertex–tetrahedron incidence of the twice-subdivided input. Its tetrahedron nodes have degree four and its vertex nodes have degree at least eight. The four-element neighbourhoods reconstruct the simplicial input to the dual construction. The two barycentric inverses therefore cost at most 24² readings without marks. For one-vertex inputs with at least two tetrahedra the ranks are intrinsic at both stages. [Unmarked inverse, fixed profile and multiplicity](worklogs/one-prescribed-schreier-pair-for-each-sphere-size.md#unmarked-inverse)

Thus the fixed quotient can be taken to be $[3,3,180]^+$, since $\operatorname{lcm}(4,5,6,9)=180$.

This construction also preserves any embedded edge knot up to ambient isotopy, routing it through edges of degree exactly nine. In the last barycentric subdivision each tetrahedron contains at most one edge of the subdivided knot: a flag can have at most its rank-zero and rank-one vertices in that subcomplex. For each knot edge $e=vw$, choose an incident tetrahedron $\tau_e$. These tetrahedra are automatically distinct for different knot edges. Let $t_e$ be the corresponding dual vertex. Cone the dual balls at their original primal vertices and replace $vw$ by the path $v,t_e,w$. Each replacement is isotopic across the triangle inside $\tau_e$ with vertices $v,w,t_e$. Those triangles have disjoint interiors and meet only at common knot endpoints. The boundary parametrizations and radial coning can retain their indicated segments. Every new knot edge is radial to an old dual vertex, so has degree nine. This permits meridian order two in the order-180 quotient because $180/9$ is even. [Application to torsion generators](coxeter-torsion-generators.md)
