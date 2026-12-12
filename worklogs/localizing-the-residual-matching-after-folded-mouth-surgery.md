# Which deleted mouths can still be matched after handle removal?

The same-size folded-mouth operation converts a connected rank-\(r\) source table with \(N\) tetrahedra to a sphere. Its general inverse needs one permutation on \(r\) deleted mouths. The permutation splits across the two-connected blocks of the incidence graph. If no vertex belongs to more than a fixed number of blocks, this gives

\[
  \log H\ \le\ \log S_N +\sup_{G}\sum_B\log(r_B!) +O(N) ,           \tag{1}
\]

where \(H\) counts the unlabelled source tables under consideration, \(G\) is their chosen folded-mouth incidence presentation, and \(r_B\) is the cycle rank of block \(B\). The supremum is over the chosen presentations of this family. Individual degrees inside a block may be arbitrarily large. A second bound uses the depth of an incidence search tree. Both bounds apply to the original number of tetrahedra. [Same-size sphere surgery and blind inverse](sphere-permutations-of-folded-mouths-and-the-price-of-partial-names.md)

## Recovering the separate permutations

Choose a spanning tree \(T\) of \(G\). Leave the edges of \(T\) in their cycle orders at the right vertices and make each of the \(r\) deleted mouths a singleton cycle. In the resulting sphere mark its seams and their incoming and outgoing sides, and mark the new singletons. Cutting the seams gives the original pieces with their mouths and the new cycles. Erasing just the new right leaves from the incidence graph recovers \(T\). For each retained mouth record the length of the old deleted run following it. These lengths sum to \(r\); the weak compositions among at most \(2N\) retained mouths cost \(O(N)\) bits. There are \(r\) named source tokens, one per deleted mouth at its piece, and \(r\) target tokens, one per individual run position at the corresponding right vertex of \(T\). A flag on the sphere fixes a traversal for all finite descriptions. These marks, lengths, corner maps on changed faces, and traversal cost \(O(N)\) bits in total. A single assignment of source tokens to target tokens now restores the entire old table.

Use the ordinary vertex blocks of the incidence multigraph, including a bridge as a block of one edge and two parallel edges as a cycle. Distinct blocks meet in at most one vertex, and the block-cut incidence graph of each connected graph is a tree. Equivalently, the components outside a block can attach to it at only one vertex each: a path outside joining two different vertices of the block would enlarge the block by that path. Thus the unique simple path in \(T\) between any two vertices in the same block lies entirely in that block. In particular \(T\cap B\) is a spanning tree of \(B\) and consists of at least one edge, even for a bridge or a parallel-edge cycle.

Write \(k_v\) for the number of blocks incident to \(v\). Give them temporary names from 1 to \(k_v\) **separately at each vertex**. Put the local name on each incident tree edge end, and on every source or target token there. For a token its block is the one containing its old non-tree edge. Joining tree edges whose ends at a shared vertex have the same local name recovers precisely the connected edge sets \(T\cap B\). Every token can therefore identify its global block without any global block names. Both sides have exactly \(r_B\) tokens in that block. The remaining bijection is one permutation per block, proving the product in (1).

For unbounded articulation degrees, a more precise log overhead beyond \(\sum_B\log(r_B!)\) is

\[
       O(N)+\sum_v\big(\deg_T(v)+m_v\big)\log k_v,                   \tag{2}
\]

where \(m_v\) is the number of tokens at \(v\). One may send \(k_v\) in unary because \(k_v\le\deg_T(v)\) and \(T\) has \(O(N)\) edges. Rounding local name lengths to whole bits costs \(O(N)\) because \(\sum m_v=2r\). In particular, a high-valence vertex lying in one block has zero local name cost. This accounting matters for a high-valence articulation at which many unrelated blocks meet in intermixed orders. The receiver needs no admissibility test for incorrect reconstructions. From each fixed sphere representative the number of possible descriptions already bounds the number of unmarked source tables.

## A depth bound inside a single block

Alternatively use an undirected depth-first spanning tree rooted at any chosen vertex. Every non-tree edge joins an ancestor to a descendant. During the exploration of a vertex all of its as-yet unvisited neighbours are visited before it finishes. An edge joining two different finished branches would have discovered the later endpoint in the earlier branch. This also permits a non-tree edge parallel to a tree edge. Mark on the two sets of tokens which endpoint of each old edge was deeper, at a cost at most \(2r\) bits. For each deeper token in traversal order choose its ancestor vertex on the path to the root. At a fixed ancestor \(v\), biject the arrivals to the remaining tokens there in at most \(a_v!\) ways, where \(a_v\) counts those remaining tokens. The two shores of the bipartite graph specify whether a given token is a source or target all along.

At tree height at most \(h\), measured in edges, this gives a residual logarithmic cost at most

\[
             r\log(\max(1,h))+\sum_v\log(a_v!)+O(N).                \tag{3}
\]

In particular if \(G\) has maximum degree \(\Delta\), each token has at most \(h\Delta\) opposing candidate positions after specifying its deeper endpoint, so the log cost is at most \(r\log(\max(1,h)\Delta)+O(N)\). The factor for destinations at the same ancestor is necessary when one cycle has many vacancies. An ancestor need only be counted in the first term when it has an opposing token. Long subdivisions of bridge paths need not increase the number of candidates.

## Cutting the sphere's dual graph gives a blind inverse

Choose \(k\) edges of \(T\) ending at distinct right vertices, each of tree degree at least two. Removing them partitions \(T\) into sectors. Let \(r_i\) count the old non-tree edges with both endpoints in sector \(i\), and let \(r_0\) count all old non-tree edges between sectors. The edges chosen for the cut need only be bridges of the **tree**. On the same-size sphere the resulting blind log inverse is at most

\[
  \log(r_0!)+\sum_i\log(r_i!)+O\left(r\log(1+N/r)+k\log(1+N/k)\right),       \tag{4}
\]

with zero costs at zero arguments. At \(k,r=o(N)\) the overhead outside the factorials is \(o(N)\), including for unbounded degrees and without any prior marking of the pieces.

For each chosen mouth \(h\), the cycle of the sphere permutation through \(h\) still has at least two members. Mark its two distinct physical face pairings, one into \(h\), one out of it. At each mark specify the bank on the *other* mouth. The total description is a subset of \(2k\) faces in the closed output and one side bit per face. There is no pairing of these marks in the decoder.

Temporarily erase these \(2k\) adjacencies in the tetrahedron dual graph of the sphere. Its components give exactly the sectors containing the pieces. The interior dual graph of each piece is connected. If one contracts each such graph, an intact right cycle joins its incident pieces in cyclic order. At a marked cycle, removing the two adjacencies of its one cut mouth leaves the other mouths connected along a path, including the one-vertex path at original tree degree two. The original piece of the cut mouth has lost its connection to that rotor. This is precisely connectivity in the incidence tree with the chosen edges removed. A new singleton from the handle operation adds no connection between pieces. The distinct-right-vertices condition ensures one cut mouth at most in any such cycle. This dual argument uses ordinary facet occurrences even if both banks of a mouth are in one tetrahedron.

Now use the original blind inverse's two subsets of changed face pairings and its run lengths. Every deleted singleton has its two banks in its owner sector. Every target position after a retained anchor belongs to the sector of that anchor's right vertex. For an unmarked anchor face either bank is in this sector. For a cut anchor face use its designated bank on the other mouth, which is still incident to the right vertex in its sector. Thus every source and target token knows its sector using only the closed table and the selected faces. Flag the crossing tokens on both sides in at most \(4^r\) ways. Bijections within each remaining sector now cost at most \(r_i!\); pool the crossing tokens in at most \(r_0!\) ways. Some pooled assignments may happen to stay in one sector; counting them only enlarges the bound. The old choices of changed faces, bank directions, lengths and maps cost \(O(r\log(1+N/r))\) beyond the permutation, and the extra cuts cost \(O(k\log(1+N/k))\). This proves (4) on arbitrary fixed representatives of unmarked spheres.

## A sparse-rank source where half the blind factorial disappears

Choose an even positive integer \(j\), take a full binary tree with \(L=2^j\) leaves, and set \(t=L\). Colour the tree bipartitely so its leaves are right vertices. To each leaf join by one bridge an independent connected bipartite block with \(t\) left and \(t\) right vertices. In the block start with an alternating simple Hamiltonian cycle, give it a root and orientation, and add any one perfect matching between the shores. Parallel edges are allowed. The directed cycle gives both shore orders, so marking its occurrences and its root recovers the chosen permutation on \(t\) elements. The Hamiltonian cycle ensures the block is two-connected. It has \(3t\) edges and rank \(t+1\). Attach the bridge at the first left vertex of the cycle. The binary scaffold and all attachments are bridges. All graph degrees are at most four. The two ordered branches at each internal tree vertex use a finite mark. These choices distinguish all \((t!)^L\) input tuples as finitely marked graph records.

Realize each left vertex of degree \(d\) by a fixed \(d\)-punctured sphere with folded two-triangle mouths. Only \(d\le4\) occurs. Such pieces are obtained by interior connected sums of fixed folded balls. Give each right vertex a cyclic order of its incident mouths by any rule, use one orientable affine pairing per ordered neighbouring mouth pair, and mark the seams, sides, and the graph roles just specified. These data can be recovered from the closed table by cutting marked face pairings. In particular, a matching edge parallel to a Hamiltonian edge is a separate incidence occurrence. A single finite palette suffices for all the roles and the ordered binary branches. The root and orientation in every block are locally designated. Before padding, the common size is \(N_0=\Theta(Lt)\) and the rank is \(r=L(t+1)\), independent of the input.

To obtain sparse rank, pad one fixed scaffold piece in its interior by repeated stellar subdivision of a parameter tetrahedron. A fixed preliminary interior mesh supplies an embedded tetrahedron if necessary. Each subsequent move adds three tetrahedra and preserves the folded boundary and its roles. Choose the common size \(N\) up to an additive constant so that \(N\sim r\log r/\log^* r\). Then \(r\sim N\log^*N/\log N\); here \(\log^*N=\log^*r+O(1)\). Forgetting all finite roles on the resulting source tables costs \(O(N)\) nats. The actual unmarked source stock consequently satisfies

\[
    \log H\ \ge\ L\log(t!)-O(N)
             = (\tfrac12+o(1))r\log r.
\]

For this entire stock, cut the \(L\) attachment bridges ending at distinct right leaves of the scaffold. Each such rotor has degree two in the full tree, one edge to its parent and one to its block. All non-tree edges are internal to their blocks, so \(r_0=0\). Equation (4) bounds the blind log inverse on the same-size sphere by \(L\log((t+1)!)+o(N)=(\tfrac12+o(1))r\log r\). The original blind inverse would charge \((1+o(1))r\log r\). The reduction in log ambiguity is of order \(N\log^*N\) on an actual family, compared with a change of only \(O(N)\) obtainable by fixed finite tags. The two half-coefficients agree: the demonstrated source stock alone supplies no positive superexponential surplus. An enrichment of the pieces or of their incidence records must beat the **sum of the block factorials**, which is a weaker requirement than beating the global factorial in this regime.

If the sparse rank is allowed to vary, the improvement factor in the log inverse can itself diverge while the raw source count retains the iterated logarithm. Use the same construction with \(t=\lceil\exp(\sqrt{\log L})\rceil\), \(r=L(t+1)\), and \(N\sim r\log t/\log^*r\). Now \(r=o(N)\) and \(L=o(N)\). Both the log inventory lower bound and the block-permutation charge have leading term \(r\log t\sim N\log^*N\). The old log inverse \(r\log r\) exceeds this by a factor asymptotic to \(\sqrt{\log L}\). Thus the cost reduction is uniform along a sparse sequence with genuinely superexponentially many source tables, even though this particular stock's information is concentrated in the very block permutations still to be recorded.

The [finite verifier](verify_local_folded_mouth_permutations.py) checks all 5,444 connected positive-rank incidence permutations across the integer mouth profiles through six mouths. It generates simple cycles independently to obtain the vertex blocks, reconstructs them from local tree-edge partitions, counts all residual assignments, and checks the depth estimate. Across 21,542 choices of up to two admissible sector cuts it compares connectivity in the cut incidence tree and the contracted sphere dual graph and checks the designated bank for every deleted run position.
