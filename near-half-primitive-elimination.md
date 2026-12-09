# A bounded-depth sequence of nearly half the destabilizations

Let a connected orientable closed mod-two homology 3-sphere have a triangulation with \(N\) tetrahedra. Fix a dual spanning tree, put \(r=N+1\), and assume each nontree triangular face has three distinct primal side edges. For every \(\varepsilon>0\) a deterministic polynomial-time choice of a triangular subsystem of actual edge meridians has size at least \((1/2-\varepsilon)r\) and directed dependency depth bounded solely in terms of \(\varepsilon\). Its geometric destabilizations leave a diagram of linear total intersection size. The raw presentation with the neutral-pair convention has at most \(C_\varepsilon^r\) inverse images. One may choose a prefix of the elimination order for a first round of one third and use the rest for a second round, up to integer rounding. Here the two rounds are chosen jointly from the original triangular data. [Geometric substitution and inverse decoder](bounded-primitive-elimination.md)

## Sweeping the triangular rows

Choose a nonsingular binary minor of order \(r\). Its nonzero entries are exactly the raw incidences restricted to this minor, by the distinct-side assumption. Split the associated row–column incidence graph into connected components. Each is square and nonsingular because the minor has a perfect matching and the blocks have full rank. Write \(s\) for the number of columns of a component.

Fix an integer \(L\ge 2\). In a component with \(s\le L\), keep its full singleton certificate of at least \(s/2\) columns from the [binary half-rank lemma](anchored-half-rank.md). Its dependency height is at most \(L\). In a larger component use the following simpler sweep. Begin with any row. At each step mark all its previously unprocessed columns, retain one such column, and record this row as its pivot. Thereafter choose a row meeting both the processed and unprocessed columns. Such a row exists until completion by incidence connectivity. A row used earlier cannot serve again, as every column on it is then processed. No subsequently retained column meets an earlier pivot row. The first step processes at most three new columns and each later step at most two. Write \(n_j\) for the number of steps processing \(j\) new columns, so
\[
                 s=n_1+2n_2+3n_3, \qquad n_3\le1.
\]
Make a directed graph on these steps, drawing an arc to any earlier step whose retained column meets the current pivot row. Arcs decrease chronological order. A type-3 step has no outgoing arc, a type-2 step has at most one, and a type-1 step at most two. Paths measure exactly the possible nested substitutions, regardless of unselected original relators.

## Shortening the dependencies

From each type-1 node follow each of its at most two outgoing arcs through subsequent type-2 nodes, until it stops or reaches the first further type-1 node. Record an arc in the latter case. Type-3 nodes stop all paths. The resulting directed multigraph on type-1 nodes has outdegree at most two, including multiplicity, and every arc still decreases chronological order. Process its nodes from earliest to latest and give each one a colour from two colours so that at most one outgoing arc ends in its own colour. Such a choice exists since there are at most two arcs. Retain the larger colour class; together with all type-2 and type-3 nodes this retains at least
\[
                  n_2+n_1/2+n_3=(s-n_3)/2
\]
nodes.

The restricted multigraph on retained type-1 nodes has outdegree at most one and is acyclic. So is the induced subgraph on the type-2 nodes alone. In each, assign each vertex its directed distance to a sink and delete a least-populated distance residue class modulo \(L\). This costs at most a \(1/L\) fraction in each graph. Every surviving path has fewer than \(L\) consecutive type-2 nodes. Its successive type-1 nodes follow a path in the restricted multigraph, so it has fewer than \(L\) type-1 nodes in total. A type-3 node can occur only at its end. Its total number of nodes is at most \((L+1)^2\). Deleting nodes cannot introduce additional dependencies.

The number of large components is at most \(r/(L+1)\). Adding all components, the retained size is at least
\[
     (1-1/L)\left(r/2-r/(2(L+1))\right)
          = (1/2-1/(L+1))r .
\]
Take \(L\ge6\) with \(1/(L+1)\le\varepsilon\), and trim to exactly \(\lceil(1/2-1/(L+1))r\rceil\) nodes. This number lies between \(\lceil r/3\rceil\) and \(\lceil r/2\rceil\). Trimming or splitting the certificate in its elimination order preserves the bound on depth.

## Encoding the two rounds

Let \(H=(L+1)^2\). Eliminate retained meridians in the recorded order, with components in any order. The pivot of a step has no raw occurrence in any later retained column. The pivot occurs in exactly three positions in the original family, one in its defining word. Each original surviving occurrence therefore gives at most \(2^H\) output copies by the bounded-depth substitution argument. The resulting geometric diagram has at most \(3\cdot2^H\) intersections on each surviving dual disk.

For the fully invertible unreduced encoding, assign distinct surviving generators to the retained definitions with originally empty tails and use their cancelling two-letter words as replacements. If an odd input would have one more eliminated than surviving generator, a survivor may instead be used twice. The corresponding multiplicity bound is at most \(7\cdot2^H\). Recording the ordered substitution forests and the signs costs \(C_\varepsilon^r\). Calls to the same defining word are identified by a pointer to a call containing the same first surviving letter in forward orientation. The number of candidates for that pointer is at most \(H\cdot7\cdot2^H\). This gives the claimed inverse bound. The two rounds can be recovered by marking their membership among the same bounded-depth forest nodes; the presentation between rounds need not be independently processed for new pivots. [Details of the decoder and arbitrary-vertex reconstruction](bounded-primitive-elimination.md)

The first barycentric subdivision has three distinct barycentric vertex ranks on every flag triangle, and thus has distinct side edges even for generalized input. It multiplies the tetrahedron number by 24 and preserves the manifold. Recover the dimension ranks by propagating from one flag tetrahedron; there are at most 24 initial choices. Flags of the same original tetrahedron or face then follow from their adjacencies. Consequently the result applies after a linearly sized, bounded-inverse recoding to every sphere triangulation. A coefficient normalized by tetrahedron number in this assertion uses the subdivided triangulation. The argument supplies no further recurrence past the half threshold.
