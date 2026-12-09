# Cubic graphs whose short cycles span their cycle space

**Current bounds.** Codimension at most \(r\) of the span of cycles of length at most six gives \(C^n(r+1)^r\), uniformly over coefficient fields. At cutoff five the sharper deficit dependence is \(C^n(r+1)^{(r-4)_+}\). For full span at cutoffs seven and eight, the cuff-occurrence refinement gives \(C^n n^{(3/16-5/(16\sqrt7))n}\) and \(C^n n^{(1/4-1/(4\sqrt6))n}\), respectively. These simple-graph bounds also apply to the cubic multigraphs here: delete loops and all but one edge of each parallel class to project short-cycle span onto that of a connected simple subcubic graph. The bounded-degree loop and multiplicity decorations cost exponentially. The representative-edge estimates below give the general fixed-cutoff theorem. [Six-cycle proof](six-cycle-basis-count.md) · [Cutoff-five deficit](five-edge-cut-short-cycle-count.md#a-uniform-count-with-missing-short-cycle-dimensions) · [Cutoffs seven and eight](singular-cuff-graph-count.md#full-span-on-the-three-edge-connected-pieces)

Fix a field \(\mathbb F\). Let \(A_L(n)\) count unlabelled connected cubic graphs on \(n\) vertices whose cycles of length at most \(L\) span \(H_1(G;\mathbb F)\). A loop is a cycle of length one and two parallel edges form a cycle of length two. Degrees count loops twice.

**Theorem 1.** Let \(f:[1,\infty)\to(0,1]\) be the piecewise linear function with \(f(j)=1/j\) at the integers. For every fixed integer \(L\ge3\), put \(\beta_L=(1-f(L/3))/2\). Then
\[
 A_L(n)\le C_L^n n^{\beta_L n}
 \le C_L^n n^{(1/2-3/(2L))n}.
\]
The first exponent is strictly smaller when \(3\nmid L\). For example \(\beta_5=1/6\). Both estimates include loops and multiple edges. The constant can be chosen independently of the field.

**Theorem 2.** If triangles and quadrilaterals span the cycle space of a connected simple graph of maximum degree three over any field, some spanning tree generates it by adding edges across paths of length two or three. In particular \(A_4(n)\le C^n\), also for multigraphs. Among connected simple cubic graphs, only \(K_4\) has cycle space spanned by triangles alone.

Adiprasito, Lackenby, Souto and Yashfe compare the graph count to homology-manifold counts for sufficiently large fixed \(L\). For \(L\ge5\), Theorem 1 leaves a positive factorial exponent, and Theorem 2 uses the specific lengths three and four. [ALSY, Problem 3 and Theorem 4](https://arxiv.org/pdf/2509.06275#page=2)

## Choosing representative edges outside a spanning tree

Write \(k=|E|-|V|+1\) and let \(h\) be the rank spanned by the short cycles. Suppose a distribution on spanning trees includes every edge with probability at least \(c<1\). For simple graphs the starting excess defined in [the short-path encoding](short-cycle-encoding.md) satisfies
\[
 r_L(G)\le k-\left\lceil\frac{h}{(1-c)L}\right\rceil .
\]
For \(h>0\), choose independent short cycles \(C_1,\ldots,C_h\). For any tree \(T\), restriction to the cotree edges is injective on the cycle space because a tree supports no nonzero circulation. Match each cycle to a different edge \(e_i\in C_i\setminus T\) using a nonzero term of a full-rank minor of the restricted edge-coordinate matrix. Put the tree edges first in an order, then uniformly permute the cotree edges. Conditional on \(T\), the expected number of matched edges which are last on their cycles is \(\sum_i1/|C_i\setminus T|\). Convexity gives
\[
 \mathbb E\sum_i\frac1{|C_i\setminus T|}
 \ge\frac{h^2}{\mathbb E\sum_i|C_i\setminus T|}
 \ge\frac{h}{(1-c)L}.
\]
Delete all successful representatives. The tree remains, and increasing order reinserts the deleted edges along the paths \(C_i-e_i\).

On a 3-edge-connected cubic graph of order \(a\), take \(c=2(a-1)/(3a)\). The constant vector with this entry has total weight \(a-1\). Every nonempty proper set \(U\) has at least three outgoing edges, so \(2|E(U)|\le3(|U|-1)\) and \(c|E(U)|\le |U|-1\). The spanning tree polytope theorem gives a convex combination of trees with these marginals. [Edmonds's theorem in Vondrák's notes](https://theory.stanford.edu/~jvondrak/MATH233B-2017/lec9.pdf#page=5)

With full span \(h=k=(a+2)/2\), the saving is at least \(\lceil3a/(2L)\rceil\). For the sharper estimate, every cotree intersection size \(t_i=|C_i\setminus T|\) is a positive integer, so \(1/t_i=f(t_i)\). Convexity and monotonic decrease of \(f\) give expected saving at least \(h f((1-c)L)\). On \([1,\infty)\) its slopes have absolute value at most \(1/2\). Since \((1-c)L=L/3+2L/(3a)\), the retained excess for every order \(a\) is at most
\[
 h\bigl(1-f(L/3)\bigr)+\frac{hL}{3a}
 \ \le\ \beta_L a+1+L/3 ,
\]
where \(a\ge2\) gives \(h/a\le1\). The short-path code bounds the number of simple atoms by \(C_L^a a^{\beta_L a+1+L/3}\). A cubic 3-edge-connected multigraph with parallel edges and more than two vertices has a cut of size at most two around their endpoints. A loop forces a bridge. The sole additional atom is the two-vertex graph with three parallel edges.

## Series classes in a bridgeless cubic graph

Two edges of a bridgeless graph are in the same *series class* if every simple cycle contains either both or neither. Two distinct edges have this property exactly when they form a two-edge cut. Indeed, after deleting the first, the second then lies on no cycle, and conversely a cycle meets a two-edge cut in either zero or two edges. The standard algorithmic counterpart of the following decomposition is the cactus representation with auxiliary 3-edge-connected components. [Tsin, auxiliary 3-edge-connected subgraphs](https://arxiv.org/abs/2309.13827)

Choose a maximal series class \(S\) of size \(s\ge2\). Contract the components left after removing \(S\). The quotient is bridgeless. Any of its simple cycles lifts to a cycle of the parent by joining entering and exiting ports inside each visited component. Thus every such cycle contains all of \(S\), so the quotient is a single polygon, allowing a pair of parallel edges. Close each of its \(s\) components by a virtual edge between the two ports. The ports are distinct vertices, since otherwise the third half-edge at their common vertex would be a bridge of the parent. The closed components are cubic and bridgeless.

A parent cycle projects within each component to an internal cycle, an internal path closed by the virtual edge, or zero. This extends linearly to circulations: keep all internal coefficients and put the coefficient at one fixed exiting port, with appropriate sign, on the virtual edge. Every component cycle expands to a parent cycle by using an exterior path around the polygon if necessary. The projection is therefore onto, and projected short cycles have at most their original length. Full short span passes to every child.

An internal edge paired with the new virtual edge would, by projecting parent cycles, belong to precisely the cycles using \(S\), contrary to maximality. For two internal edges, cycle projection and expansion show they are series-equivalent in the child exactly when they were equivalent in the parent. Thus no later split cuts a virtual edge. Each step decreases the component orders, ending with 3-edge-connected cubic atoms on disjoint vertex sets.

Record a tree with nodes for final atoms and splitting polygons. Splitting one node replaces it by a star centered at the polygon, reattaching previous incident polygons to the children containing their respective ports. Every polygon incidence ends at a distinct virtual edge in an atom. To reconstruct, open those marked edges and connect the half-edges around the polygons in cyclic order, with one reversal bit per incidence.

The atom sizes \(a_i\) sum to the order \(a\). There are at most \(a\) atoms and fewer polygon nodes than atoms. The rooted plane tree, its node types and the composition of \(a\) into atom sizes cost \(\exp(O(a))\). Take one canonically numbered representative of each unlabelled atom. Mark the port subset and distinguish the parent port when present, costing at most \(2^{3a_i/2}(1+3a_i/2)\) per atom. Root at an atom. The other ports in each atom order its children by edge number. In a polygon read its children around the cycle starting just after its parent. This supplies a plane tree code for every assembly. The reversal bits cost \(\exp(O(a))\), and
\[
 \prod_i C_L^{a_i}a_i^{\beta_L a_i+1+L/3}\le {C'_L}^{a}a^{\beta_L a},
\]
as \(\beta_L\ge0\) and \(\prod_i a_i\le \exp(a)\). This absorbs the same additive excess bound for every atom, including those of order smaller than \(L\). Convexity of \(1/x\) gives \(f(x)\ge1/x\), with strict inequality away from integer \(x\), yielding the simpler exponent of Theorem 1.

## Bridges

Delete all bridges. The incidence graph of the resulting components is a tree. Every surviving edge lies on a cycle, so the remaining vertex degrees are zero, two or three. The components are isolated vertices, pure cycles, or bridgeless blocks with some degree-three vertices. In each block of the last type suppress the paths with degree-two interior to obtain a bridgeless cubic core. Every cycle lies in one bridge component and every core cycle expands to a block cycle. Shortcutting the suppressed paths surjects on cycle space and preserves the upper bound on length.

To recover such a block from a canonically numbered core, distribute its \(p\) suppressed vertices along the \(3a/2\) ordered, oriented core edges. The number of weak compositions is at most \(2^{p+3a/2}\). Each inserted vertex is one bridge port. All vertices of a pure cycle are bridge ports, and an isolated vertex carries three bridge incidences. Encode the bridge tree as a rooted plane tree, assigning component sizes and types. In each nonsingleton block mark the parent port when present. Order its children by the numbering of the remaining ports. An isolated vertex needs no port numbering. All these choices together cost \(\exp(O(n))\). The cubic cores have at most \(n\) vertices in total. Applying the bridgeless estimate and multiplying proves Theorem 1.

## Triangles and quadrilaterals

There is a prior classification for bridgeless simple cubic graphs implying the exponential counting conclusion. Each edge lies on some cycle, so a full short-cycle span forces that edge onto a triangle or a quadrilateral, by inspecting its edge coordinate. Cushing, Kangaslampi, Lipiäinen, Liu and Stagg identified this edge condition with nonnegative zero-idleness Ollivier curvature and classified the connected simple cubic graphs satisfying it as the prisms \(Y_m\) and Möbius ladders \(M_m\). The \(m\)-rung prisms for \(m\ge5\) and Möbius ladders for \(m\ge4\) have just the \(m\) strip quadrilaterals and no triangles, while their cycle rank is \(m+1\). Indeed any short cycle with two rungs is one of the strip quadrilaterals, and a cycle using at most one rung that winds around the strip has length at least \(m\) in a prism and \(m+1\) in a Möbius ladder. The only full-span bridgeless simple cubic graphs are \(K_4,K_{3,3},Y_3\) and the cube. Triangles generate in \(K_4\), the face cycles generate in both prisms, and in \(K_{3,3}\) four quadrilaterals through a fixed edge form a basis. Together with the preceding decompositions this classification already gives the exponential count for cubic graphs. The following direct argument supplies the spanning-tree growth order for all simple subcubic graphs. [Cushing et al., Lemma 5.1 and Corollary 5.4](https://arxiv.org/pdf/1712.03033#page=14)

In a simple subcubic graph attach a polygon along every triangle and quadrilateral. If two distinct such cycles use the same wedge \(u,v,w\), there are two possibilities.

* Two quadrilaterals give \(u,w\) three common neighbours, namely \(v\) and the two distinct opposite vertices. They are nonadjacent with identical neighbourhoods.
* A triangle and a quadrilateral give adjacent \(u,w\) with two common neighbours. Their closed neighbourhoods coincide.

Delete \(w\) and fold it onto \(u\). This defines a graph retraction, contracting the edge \(uw\) when present. Each short cycle maps to a closed walk of no greater length and hence to a sum of short cycles. The remaining graph stays connected and retains full short span. If its spanning tree generates it, start in the larger graph with that tree and a single leaf edge to \(w\). For adjacent twins use \(wu\) and append every other incident edge along a path of length two through \(u\). For nonadjacent twins join \(w\) to a shared neighbour \(z\) and append each edge \(wy\), \(y\ne z\), along \(w,z,u,y\). Induction reduces the claim to graphs with no repeated short-cycle wedge.

In such a graph, every vertex link of the polygonal complex is a simple graph on at most three directions. After omitting isolated directions, any nonempty link is an interval or a triangle. The union of polygons is therefore a vertex-disjoint union of compact surfaces, allowing boundary. Unused edges supply the rest of the graph. The full complex has zero first homology over the chosen field by hypothesis. Each surface with boundary reduces to a graph by deleting faces with a free edge. Root a spanning tree of its face-adjacency graph at an exterior vertex joined to the boundary faces. Delete faces in parent-first order, using the edge toward the parent each time. These elementary collapses preserve homology and connectivity. If all surfaces have boundary, the remaining connected graph has zero first homology and hence is a tree.

A closed surface component uses three directions at every vertex, hence uses its entire star and must be the whole complex. With \(a\) vertices it has \(3a/2\) edges and at least \(3a/4\) faces, so \(\chi\ge a/4>0\). A closed connected surface with positive Euler characteristic is a sphere or a projective plane. The latter requires \(a\le4\), forcing the simple cubic graph \(K_4\), which has repeated wedges. In the sphere case omit one face, leaving a disk with the same 1-skeleton, and use the boundary collapse. Reversing the removals grows the graph from its tree along paths of length at most three.

For a cubic multigraph, remove loops and keep one edge of each parallel class. This surjects onto the cycle space of the underlying simple subcubic graph and projects each short cycle to a sum of short cycles. Loop counts and bounded multiplicities require only \(C^n\) choices on the canonically numbered simple graph. The short-path code now gives \(A_4(n)\le C^n\).

Finally the components of the union of triangle edges of a simple cubic graph, including uncovered vertices, are singletons, triangles, diamonds \(K_4-e\), or a whole \(K_4\). Meeting triangles share an edge by the degree bound. A third triangle in a diamond must close its missing edge since the common-edge vertices are saturated and each other vertex has only one free half-edge. Contract these components. Every cycle of the connected quotient lifts to an original cycle, while each triangle projects to zero. Full triangle span forces the quotient to be a tree. Except for a whole \(K_4\), every contracted component has at least two remaining half-edges, ruling out a tree. This proves Theorem 2.
