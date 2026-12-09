# A fundamental-group obstruction on the remaining Borromean page pairs

For a connected cover with underlying closed manifold \(Y\), consider the four-point splitting sphere and the large-page pairing graphs \(P_i\) in the [connector-rank construction](borromean-connector-rank-count.md). Let \(K_i\to P_i\) be the solid-side connector map. Its domain consists of paths and circles. For each circle take its actual cyclic word in \(P_i\), with its signed edge traversals and their order. Put
\[
 R_i=\pi_1(P_i)/\langle\!\langle
             \text{images of all circle components of }K_i
                          \rangle\!\rangle .
\]
Conjugating a circle word to a common basepoint does not change this quotient. With \(\beta\) the rank of the global splitting graph, \(d_Z\) the rank of the local cut graph and \(j_i\) the rank of the folded graph \(J_i\), there is an epimorphism
\[
   \pi_1(Y)\twoheadrightarrow
   F_{\beta+\sum_Z(d_Z-\sum_{i\subset Z} j_i)}
                  *\mathop{*}_i R_i .
\]
In particular, in a sphere cover the actual connector circuits normally generate the entire group of every \(P_i\). The statement keeps the order of the traversals. Its rational abelianization includes the earlier consequence that the signed connector vectors span the graph cycle space.

## Collapsing the cut and the squares

Kill the images of the fundamental groups of all splitting surfaces in \(\pi_1(Y)\). The graph-of-spaces presentation gives a free product of the global graph group and the relative groups \(\pi_1(Z^*)\), where each boundary component of \(Z\) was separately coned. Collapse each cut component of \(Z\) to a vertex and each cut-annulus collar to an edge of \(D_Z\). The resulting map is onto on fundamental groups, since every vertex and edge space is connected. On a boundary component it factors through the graph dual to its cut circles. Inessential circles there contribute hanging trees off the core dual graph \(B_\Sigma\). Killing or retaining those trees gives the same conjugacy class of image. Thus \(\pi_1(Z^*)\) maps onto the quotient of \(\pi_1(D_Z)\) by the normal closures of the images of the \(\pi_1(B_\Sigma)\).

The folded graphs \(J_i\to D_Z\) have disjoint, injective edge sets; different vertices may map to the same vertex of \(D_Z\). Form a graph from disjoint copies of all \(J_i\), all the vertices of \(D_Z\), and one new interval from each vertex of a \(J_i\) to its image in \(D_Z\). Put all unused old edges at their old vertices. The new intervals alone form a forest of stars, so contracting them recovers \(D_Z\) up to homotopy. Alternatively take each \(J_i\) as a vertex space of this graph of spaces. Its underlying graph has rank \(d_Z-\sum j_i\), and all edge groups are trivial. Each original \(B_\Sigma\) maps through a single vertex space \(J_i\). This gives the claimed free factors, initially with \(\pi_1(J_i)/\langle\!\langle\mathrm{images}\ \pi_1(B_\Sigma)\rangle\!\rangle\) in place of \(R_i\).

To identify that factor, take the square complex of the [rank comparison](borromean-connector-rank-count.md#an-exact-comparison-on-first-homology). Deleting each square across its private solid-side connector edge leaves the original \(B_\Sigma\)'s and the large-page edges joining them. Contract each connected \(B_\Sigma\) to a vertex. On groups this kills precisely the normal closure of its conjugated vertex group, and gives \(\pi_1(P_i)\). The deleted connector maps to the matching large-page edge, by its square. Alternatively, first collapse the connected connector components and the pairwise disjoint large-page intervals, then eliminate the bigons to obtain \(J_i\). Collapsing a connected CW subcomplex kills the normal closure of its fundamental group. Taking the two collections of normal closures in either order proves the factor is \(R_i\). This argument works with loops and repeated edge traversals, and does not require incompressible boundary or annulus inclusions.

## The group after partial pairing

Fix a tree in \(P_i\) and install its pairs, together with any other correctly specified pairs. Kill the corresponding cotree generators. The residual quotient has one generator for each not-yet-installed true pair and its relators are the closed connector words read through the remaining pairs, omitting installed edges. A word with no surviving letter imposes no relation. One may kill any further subset in the same way. Each such residual group is a quotient of \(\pi_1(Y)\).

Construct a known multigraph \(A\) on the unpaired horizontal ends. Use the partial slot matching from the [connector circuits](borromean-connector-circuits.md#the-transition-at-the-solid-side-is-intrinsic), including all already installed mate transitions. Each path with two exposed slots at unpaired ends gives one edge of \(A\) between those ends; retain multiplicities and loops. Use only nonempty paths whose two terminations are missing mate links. Paths ending at a missing solid-side turn cannot be traversed by a closed completed connector. Every corner of every nonempty residual word is one such path. Distinct corner occurrences use distinct paths: the physical slot circuits are disjoint and a circuit visits each of its paths only once.

A necessary local condition for pairing two ends is that they have the same number of double slots. More generally choose any known type of unpaired end that must agree at both ends of a true pair. Form the multigraph \(M\) from \(A\) by identifying vertices of equal type, keeping each edge separate. For **any** proposed completion in these types, every nonempty residual circuit gives a closed trail in \(M\): a known path gives its edge, and crossing an unknown pair preserves the type. The trail and the raw residual word have the same length, at least \(\operatorname{girth}(M)\), with loops and double edges assigned girths one and two and forests assigned infinite girth.

For a specified completion attach a polygon for each nonempty residual word to the bouquet of residual generators, using its raw word before cancellation. The vertices in the link of the bouquet vertex are the two end germs of each residual generator, namely exactly its two horizontal ends. Each polygon corner contributes the link edge of its known path. Consequently the vertex link is a subgraph of \(A\), including actual edge multiplicities. Unused generator germs may be isolated. The word length and link tests can be used separately: a sharper independently established lower bound on possible word lengths can replace the one from \(M\).

## A test before choosing the partners

Suppose at least one pair remains. Let \(k\ge3\) bound possible nonempty word lengths from below and let \(g\) bound the girth of \(A\) from below. If
\[
                    g(1-2/k)\ge2,
\]
the partial state has **no sphere completion**. In particular the computable pairs of lower bounds \((\operatorname{girth}(M),\operatorname{girth}(A))\ge(4,4),(3,6)\), or \((6,3)\), componentwise, suffice. If \(M\) is a forest there are no nonempty residual words and the positive-rank free group itself is a quotient.

Give every polygon its Euclidean regular metric with side length one. An interior angle is at least \(\pi(1-2/k)\), and the vertex-link graph has no locally injective circle of angular length less than \(2\pi\). Edge interiors have the standard half-plane book neighbourhood; an isolated edge is allowed. The polygonal link criterion and Cartan–Hadamard theorem give a CAT(0) universal cover. This also applies to a polygonal presentation with identified faces by subdivision. Any lifted generator edge is a local geodesic **segment** relative to its endpoints, hence minimizes distance. If its generator were trivial the two endpoints would coincide although the segment has length one. Thus each remaining generator is nontrivial. The residual group is infinite as well: a finite-order deck isometry of a complete CAT(0) space has a fixed point, whereas deck transformations act freely. The quotient above excludes simply connected \(Y\) (and, in this case, every finite fundamental group). [Bridson–Haefliger, *Metric Spaces of Non-Positive Curvature*, II.4–5 and II.2](https://link.springer.com/book/10.1007/978-3-662-12494-9)

## Two tests on abstract port diagrams

To encode cyclic words as an abstract ordered-slot diagram, give each generator two opposite ends, assign one common slot position on both ends to every occurrence of that generator and match consecutive exit and entry slots at the word corners. Every resulting closed circuit traces one of the words. The following examples concern this incidence model; their realization by actual Borromean covers is not assumed.

Take 41 generators indexed modulo 41, with the words
\[
 x_i[x_{i+1},x_{i+3}][x_{i+8},x_{i+19}],\qquad [a,b]=aba^{-1}b^{-1}.
\]
The integral exponent matrix is the identity. Each word has length nine. The edges of the vertex link from a negative to a positive germ have index differences \(1,2,-2,11,-11\). Edges between negative germs have unoriented differences \(2,11\), and between positive germs they have differences \(5,19\). The cyclic translates give distinct edges, including within each orbit since 41 is odd. Thus the link is simple and \(k=9,g\ge3\) certifies an infinite group despite its trivial integral abelianization. Each generator has nine slots.

Conversely use the cyclic words \(ab,bc,abc,ab,bc\). The first two give \(c=a=b^{-1}\), and the third gives \(a=1\); the full presented group is trivial. Repeating the two bigons brings the slot counts to \(3,5,3\). No corner joins the opposite ends of the same generator, since consecutive letters in each cyclic word use different generators. With all pairs unresolved in this one-vertex model the direct known-path queue has no true pair to add. Disjoint alphabets of such triples at the same vertex require at least one externally installed true pair per triple before that queue can recover all pairs. Their combined presented group remains trivial. Thus ordinary normal generation alone supplies no sublinear initial-pair bound for this specific decoder on abstract port diagrams. A sphere-count estimate for the still-admissible actual diagrams is open.
