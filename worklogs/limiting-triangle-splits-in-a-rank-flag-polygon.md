# A vertex budget for simultaneous triangle splits of rank flags

Start with the pure [three-layer rank flags](pure-triple-origamis-encode-sphere-triangulations.md) of a closed connected orientable triangulation with \(N\) tetrahedra and \(V\) vertices. Use \(L\) for its three individual flag-transition layers and \(M\) for the rotation of each three-sheet column. For an \(L\)-triangle \((a,b,c)\) choose a consecutive pair \(a,b=La\). Add a site \(z\), replace the triangle by the transpositions \((a,b),(z,c)\), and insert \(z\) immediately before \(b\) in its \(M\)-cycle. This operation preserves the original product circuits by subdividing a single arrow of \(LM\). It replaces the old three-legged exceptional block by ordinary edges linking the owner of \(a\) to the owner of \(b\) and the owner of \(b\) to the owner of \(c\).

Choose any \(s\) **distinct original triangles**, with arbitrary choices of consecutive pairs, and perform the splits. If the new action has finite filled abelianization, then
\[
 s\le 2(V-1).
\]
The number of ordinary components \(u\) in the [component counting theorem](counting-the-components-left-by-exceptional-polygon-cycles.md) therefore satisfies
\[
                  u\ge N+V-2s\ge N-3V+4.
\]
In particular no nonempty batch works on one-vertex input flags. Subdividing individual tetrahedra by the \(1\to4\) move before flagging does not change \(N-3V\). These estimates concern this specified split operation on rank flags.

## Counting components in the two conjugate diagrams

Write \(x=c(L)\), \(y=c(M)\), \(a_0=o(L,MLM^{-1})\), \(b_0=o(M,LML^{-1})\). Finiteness of the filled abelianization forces the two conjugate-cycle rotations to be planar on all their orbits. Their face counts agree, since the two commutators are inverse up to conjugation. Their Euler identities thus give \(b_0=y-x+a_0\), in particular \(y-x+a_0\ge1\). [Conjugate-cycle planarity](reading-conjugate-cycle-matchings-in-the-pure-mother.md)

There are initially \(x=16N\) and \(y=12N\) cycles. The chosen triple belongs to the rank-1 layer. In the incidence graph of \(L\)- and \(MLM^{-1}\)-cycles, suppress ordinary vertices of degree two. The three original grades have the following pieces.

* Pairing the rank-1 layer with the rank-3 layer gives one theta graph per physical face. Its two trivalent vertices correspond to the two facet occurrences, and the three edges to the three sides of the facet.
* Pairing the rank-1 and rank-2 layers gives one tetrahedral graph on four vertices per parameter tetrahedron. Its vertices are the four facets and its edges their six incidences along tetrahedral edges.
* The other pairing consists of one alternating circuit per physical edge, hence \(E=N+V\) circuits by Euler's formula. The same circuits are the ordinary components before splitting.

Indeed the rank-1 rotation runs around the three edges of a fixed ordered facet side. Changing rank 3 crosses the gluing, matching its two copies at their corresponding edges. Changing rank 2 exchanges the two facets meeting at the chosen tetrahedral edge. Rank 2 and rank 3 act alternately around the original edge. This argument uses parameter facets throughout and permits identifications in the original triangulation.

To see the local change, view each original site \(i\) as an incidence edge from the red occurrence \(i\) to the blue occurrence at \(M^{-1}i\). At the red triple, inputs \(a,b\) are paired in one new vertex. The new incidence edge at \(z\) takes the old blue neighbour of \(b\), and the edge at \(b\) now goes to the new blue port of the residual pair \((z,c)\). Thus after suppressing the new degree-two vertices, the old blue neighbour at \(a\) connects through the red pair, the edge at \(b\), and the residual blue pair to the old red neighbour at \(Mc\). The old blue neighbours at \(b,c\) are paired at the residual red vertex; the old red neighbours at \(Ma,Mb\) are paired at the other new blue vertex. Equivalently, each chosen incidence opens its vertex in the face theta and its vertex in the tetrahedral graph: two ports are joined locally and the third becomes an external end. One seam joins the external ends. Which two ports pair in either piece is immaterial for the estimate. Different original splits occur at disjoint rank-1 sites and their blue translates are originally in a different grade, so the same description applies simultaneously. The \(E\) edge circuits stay untouched.

## The local inventories and the global bound

In a theta diagram opening \(j\) of its trivalent vertices leaves at most \(1+\lfloor j/2\rfloor\) connected pieces, before attaching any external ends. Opening just one leaves the two paired parallel edges as a loop at the other vertex and the third edge as an arm. When both open there is one through path and at most one closed circle.

The same estimate holds in a tetrahedral graph for \(0\le j\le4\). At \(j=1\) the three other vertices still form a connected triangle. At \(j=2\) the two unopened vertices are adjacent, so at most one additional path remains between the two external ends; a closed circle using only two opened vertices is impossible in this simple graph. At \(j=3\) the component at the unopened vertex has an odd number of external ends, hence one or three. If it has one, the other two ends form a path; if it has three there is no additional open path. A closed circle disjoint from the unopened vertex must use the triangle on the other three, in which case the three remaining arms all meet the unopened vertex. At \(j=4\) there are two open paths and at most one closed circle, since a tetrahedral graph has no two edge-disjoint simple cycles. All bounds count isolated circular pieces as components.

Summing the estimates over the \(2N\) theta graphs and \(N\) tetrahedral graphs gives at most \(3N+s\) pieces. Each selected flag opens one vertex of each type, and each side contributes at most \(s/2\) extra pieces. Now attach the seams. Choose one selected incidence for each distinct selected physical face. The chosen edges form a forest: on the face side their endpoints belong to distinct old physical faces, regardless of how those faces split into pieces. Their number is at least \(s/2\), because a physical face has only two occurrences. Thus
\[
       a'_0\le E+3N+s-s/2 .
\]
There are now \(x'=16N+s\), \(y'=12N\). Applying the planarity budget gives \(1\le y'-x'+a'_0\le V-s/2\). Each split can reduce the ordinary component count by at most two, and no permanent \(L\)-fixed point is introduced, proving the bound on \(u\).

The [checker](verify_rank_flag_triangle_split_budget.py) traces the literal permutations and compares their component counts with the local piece bound, including individual face sides and simultaneous batches.

## Dual incidences and two-tetrahedron vertex padding

Let \(f_1,f_2\) count the physical faces selected on one side and on both sides, respectively. Let \(j_t\) count the selected facets of parameter tetrahedron \(t\), and define \(D\) to be the subgraph of the dual multigraph with one edge per doubly selected face. There is a sharper necessary inequality:
\[
 b'_0\le V-s/2-f_1-\operatorname{rank}(D)
                -\tfrac12\#\{t:j_t\text{ odd}\}.
\]
For on the face side at most \(f_2\) pieces are added, and on the tetrahedron side the bound is \(\sum_t\lfloor j_t/2\rfloor\). The seam graph has rank at least that of the selected incidences of the original face--tetrahedron graph: projecting its pieces to the parent face or tetrahedron only identifies vertices. The latter rank is \(f_1+f_2+\operatorname{rank}(D)\), since a single incidence adds a leaf and each double incidence subdivides one edge of \(D\). Substitute these estimates and \(s=f_1+2f_2\) in the component budget.

For \(N>2\), write \(z\) for the number of faces whose two occurrences belong to the same tetrahedron. The dual graph has valence four; two distinct tetrahedra cannot share all four facets since the input is connected. Thus every connected component of \(D\) with \(w\ge2\) vertices contains at most \(3(w-1)\) nonloop edges: for \(w=2\) there are at most three and for \(w\ge3\) use \(2w\le 3(w-1)\). Consequently \(\operatorname{rank}(D)\ge(f_2-z)/3\). This gives
\[
        2s\le3(V-1)+z, \qquad u\ge N-2V+3-z .
\]
Inserting a proper three-dipole pillow at a facet adds two tetrahedra and one vertex and creates no new dual loop. Therefore it cannot reduce the latter lower bound before flagging.
