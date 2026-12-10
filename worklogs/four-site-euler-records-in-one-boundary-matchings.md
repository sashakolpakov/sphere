# Four-site Euler records in one-boundary matchings

There is an injection from unlabelled generalized \(N\)-tetrahedron three-spheres into rooted, oriented cyclic matchings \(M\) with
\[
             m=4N+1\text{ chords},\qquad 2m=8N+2\text{ rim sites}.
\]
Every image has a registered matching tangle in a ball with \(O(N)\) tetrahedra. No edge labels or additional symbol colours are needed for the inverse once the rim is rooted and oriented. Doubling each site gives a fixed-point-free involution \(\pi\) on
\[
                    n=16N+4
\]
sites such that both \(\gamma\) and \(c=\gamma\pi\) are full cycles, where \(\gamma\) is the standard successor. The associated three-coloured bipartite cubic graph \(G(\gamma,c)\) is simple, has an \(O(N)\)-tetrahedron spatial sphere host, and retains the input sphere. Uniform dual expansion transfers to the rim-plus-matching graph and then to this cubic graph.

The geometric starting point and station orientation are the [Euler construction](alternating-two-full-cycle-actions-with-sparse-sphere-hosts.md#preserving-expansion-with-an-injective-euler-tour-recording). The new part is encoding each of its six facet-map symbols by the locations of the two external ends in a four-site block. This replaces three separate permutation strands at each station with one local chord.

## The initial ball, gap and parallel private chords

Choose a canonical face table and the deterministic oriented Euler traversal of its quartic dual used by the existing encoder. Split each tetrahedron dual vertex into its two trivalent visit stations, joined by a private edge. The old dual edges form the station circle on \(2N\) distinct stations. Removing its wrap edge gives a spanning path. Its closed regular neighbourhood is a ball \(D\); its complementary closure in \(S^3\) is also a ball. The private edges and the removed wrap edge give \(N+1\) proper arcs in that complementary ball.

The boundary of \(D\) has a visiting circle which reads the private apertures in station order on one longitudinal side of the path and returns on the other side. The two gap ends lie in the remaining cyclic interval, with no private aperture between them. Root this visiting circle so that those two gap ends have labels \(0,1\), followed by stations \(0,\ldots,2N-1\). They are consecutive **marked sites**; the return interval between them can have a long material chart, which is already included in the \(O(N)\) path-neighbourhood cost. It is not collapsed for free.

Keep the gap strand once. Replace each private strand by two parallel daughter strands in its actual product tube, as in the [relative chord split](euler-chord-occurrence-splitting-preserves-the-two-orders.md). At the two stations belonging to this private strand, put its daughters in increasing local order and pair first to first, second to second. If an inherited endpoint frame gives the reverse order, use the fixed two-strand swap in a private end collar. It costs a bounded number of cells and specifies the actual endpoint map. A tube is used only twice; its frontier and both end charts are charged once up to an absolute factor. There is no independent permutation of a growing number of strands.

This also covers \(N=1\). There are two distinct visit stations, one spanning-path edge, one private edge and one gap edge, even though the original dual edges were loops at its single tetrahedron. Their station expansions have distinct interior locations. The gap ends are consecutive on the empty return interval as above. No assumption that the dual graph is simple, or that the spanning path has more than one edge, is made.

## Six relative station templates

At every station introduce four ordered rim sites. Two continue the two private daughters; the other two are joined by one new local strand. There are exactly six possible two-element subsets for the external ends:
\[
 (0,1),(0,2),(0,3),(1,2),(1,3),(2,3).
\]
Use their lexicographic order to encode the lexicographically ordered permutations of three objects.

Each choice is a fixed relative half-ball template. Its two rear ports are the old daughter tubes, its front boundary has four ordered sites, and the marked arcs consist of two through-strands and the one local strand. All six prescribed matchings of these six ports can be drawn by disjoint PL arcs in a ball; there are only six templates. Fix their rear frames and choose a common bounded boundary subdivision. A constant number of crossing levels supplies each template, and triangulating this finite stock has bounded cost. Thus this argument supplies actual disjoint strands even when the local chord's ends interleave the old external ends. It does not assume that the three arcs are drawn without crossings in a disk.

The station supports are disjoint. Replacing them keeps the exterior tube attachments, the ordered rim connections and the underlying ball. There are \(2N\) local strands, \(2N\) private daughter strands, and one gap strand, for \(4N+1\) in total. All original regular-neighbourhood charts and new local refinements have \(O(N)\) aggregate incidence. A fixed derived subdivision makes the strands and rim a marked subcomplex. No bound of three on the final meridian-belt intersections is asserted or needed here.

## The exact facet-map inverse

Write \(\tau\) for the involution pairing the two visits to each tetrahedron. If its visits are \(i<j\), label its facets, equivalently their opposite vertices, by
\[
 0=\text{incoming at }i,\quad 1=\text{outgoing at }i,\quad
 2=\text{incoming at }j,\quad 3=\text{outgoing at }j.
\]
The Euler traversal uses every facet occurrence exactly once, so these four coordinates are distinct even for dual loops. At station \(i\), order the three vertices of its outgoing facet by these coordinates; do the same for the incoming facet of station \(i+1\), cyclically. Its affine face gluing is one of the six bijections between these ordered triples. That is the symbol encoded in the station's external subset.

Given the rooted matching, first check \(M(0)=1\). Its length determines \(N\). Partition the other sites into the consecutive blocks
\[
 B_i=\{2+4i,\ldots,5+4i\},\qquad 0\le i<2N.
\]
Exactly two sites in \(B_i\) have partners outside \(B_i\). The complementary two sites form the local chord. The locations of the external sites recover the six-way facet symbol. Their partners lie in one other block \(B_{\tau(i)}\), in increasing order. A private edge always joins the two distinct visit stations of its tetrahedron, so it never returns to the same block, including when the original dual has loops. This recovers the fixed-point-free involution \(\tau\), hence the tetrahedra and all four coordinates just specified.

For completeness, the outgoing facet is \(b_i=1\) or \(3\) according as \(i<\tau(i)\) or \(i>\tau(i)\). The incoming facet of the next station is \(a_{i+1}=0\) or \(2\) by the analogous comparison. Send \(b_i\) to \(a_{i+1}\), and send the other three vertices by the recovered bijection of their ordered lists. This is the full affine tetrahedron gluing. Every facet is used once in these outgoing/incoming joins. The reconstructed face table is the original one in its Euler coordinates, not merely a table with the same dual graph.

The [verifier](verify_four_site_euler_matching.py) reuses the existing canonical Euler encoder and native face-table decoder. It tests the \(1,5,20,40,60\)-tetrahedron sphere fixtures, arbitrary renaming of all rooted rim sites, all six symbols, and 600 additional arbitrary station/face records. The latter test is algebraic and makes no sphere assertion about those arbitrary records. [Saved results](four-site-euler-matching-verification.json)

## Doubling gives one boundary and a simple cubic host

Replace each site \(j\) by the consecutive pair \((j,0),(j,1)\) and put
\[
 \pi(j,b)=(Mj,b),\qquad
 \gamma(j,0)=(j,1),\quad \gamma(j,1)=(j+1,0).
\]
All indices \(j\) are cyclic. Two parallel copies of every old strand, with the actual same-order end frames, realize this new matching at the same size order. Its inverse is obtained from the even sites once the doubled rim is rooted.

Set \(c=\gamma\pi\). Directly,
\[
 c(j,0)=(Mj,1),\qquad c(j,1)=(Mj+1,0),\qquad
 c^2(j,0)=(j+1,0).
\]
Therefore \(c\) is full. The associated disk-and-band diagram has one boundary component: its boundary permutation is \(\gamma\pi\). Since \(\pi\) is fixed-point-free and both \(\gamma,c\) are full, the three neighbours \(i,\gamma i,ci\) of \(B_i\) in \(G(\gamma,c)\) are distinct. Thus this cubic bipartite graph is simple.

To obtain its spatial host, put the rim circle on the boundary of the matching ball and double the ball. Along each \(\pi\)-chord use two parallel copies. Split the vertex at site \(i\) into \(B_i,A_{\gamma i}\), joined by its U edge. Assign its incoming rim germ to \(B_i\) and its outgoing rim germ to \(A_{\gamma i}\). The two chord copies join the opposite banks so that their edges are \(B_iA_{\gamma\pi i}\). The rim edges are then \(A_iB_i\), the identity matching Z. Equivalently this is the inverse of contracting the disjoint U edges in \(G(\gamma,\gamma\pi)\), which yields the rim and doubled chord matching. Every operation is a bounded local vertex or tube chart; total cost is \(O(N)\). Colours specify the three matching roles, and the root specifies the cyclic frame.

## Expansion and forgetting the root

Suppose the original quartic dual expands uniformly. Its trivalent station expansion also expands: contracting each connected private edge returns the original vertex, with parts of size two. In the rim-plus-\(M\) graph, each four-site station block is connected by its rim path. Include the two gap sites in the last block, giving maximum part size six. Contraction retains the full station circle and the private matching (in fact twice). Hence the bounded-connected-part argument in the existing Euler note proves uniform expansion.

In \(G(\gamma,\gamma\pi)\), put the four vertices
\[
 A_{(j,0)},B_{(j,0)},A_{(j,1)},B_{(j,1)}
\]
in one part. The two identity edges and the \(\gamma\)-edge from \(B_{(j,0)}\) to \(A_{(j,1)}\) make it connected. The quotient contains the old rim through the other \(\gamma\)-edges, and the old matching through the \(c\)-edges from the zero lanes. Expansion transfers again. All degrees and part sizes are bounded independently of \(N\).

The rooted oriented matching inverse is exact. Forgetting that choice has at most twice the number of rim sites as its ambiguity. Forgetting the finite graph and cell-role marks in an \(O(N)\)-tetrahedron host costs \(\exp(O(N))\). These statements supply a universality reduction for this one-boundary involution sector. They do not produce an independent superexponential family of cheap matching hosts.
