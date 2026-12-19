# The three-matching mother on the crossed edges

Use the [cubic Schreier model and its straight-component quotient](four-copies-per-edge-of-an-arbitrary-cubic-schreier-graph.md). On each connected projected graph with $m$ crossed edges, its filled group is exactly the filled point stabilizer for the [three-matching mother](three-perfect-matchings-over-the-three-point-flag-action.md) on $2m$ letters. This holds before any abelianization. Conversely every transitive matching triple arises, including triples with nontrivial filled group. Choices of positive directions for the face orders give the only local ambiguity.

The inverse has a small cubic realization. In particular every oriented sphere input with $N$ tetrahedra, $V$ vertices and $e_1$ degree-one edges gives a recoverable decorated cubic graph with exactly
$$
                         v=6N-2V+2e_1\le 8N
$$
vertices. Its full cubic return group is trivial. Forgetting decorations costs at most exponentially many readings in $N$.

## Reading the directed returns

Colour the two shores black and white, with vertex bits zero and one. Give each active face a direction. Its cyclic order on crossed-edge incidences gives the successor permutation $a$ at black vertices or $b$ at white vertices, on the $m$ edge names. At an incidence the two sides point along the positive and negative directions of that face. These two sides remain distinct even if there is just one incidence. Arrival on side $s\in\{+1,-1\}$ leads to the end at the successor to the power $s$, departing on side $-s$.

Read the unique directed circuits with departure slot parity equal to the vertex bit. There is a sign $\epsilon_e$ for each crossed edge $e$. Crossing from black to white multiplies the side by $\epsilon_e$, and from white to black multiplies it by $-\epsilon_e$. Indeed write a slot as $2h+p$ with $h,p$ bits. The parameter $2k$ takes it to side $k+h+p\bmod 2$ without changing $p$. The positive-side conventions at the two ends contribute the same sign in both directions, whereas the two departure parities differ.

The letters are $(e,s)$, the two possible black departures at a crossed edge. Take permutations acting by left composition and put
$$
 \begin{aligned}
 C(e,s)&=(e,-s),\\
 U(e,s)&=(a^s e,-s),\\
 T(e,s)&=(f,-\epsilon_f\epsilon_e s),\qquad f=b^{\epsilon_e s}e.
 \end{aligned}
$$
All are fixed-point-free involutions, also at degree one. Traversing $e$ to white, turning there, and returning across $f$ gives black arrival on side $\epsilon_f\epsilon_e s$ at $f$. The next black departure is exactly $UCT(e,s)$. The projected word for this step in the graph, orienting the edges from black to white, reads $ef^{-1}$. Thus the directed circuits of $UCT$ read precisely the projected words. Every crossed-edge circuit occurs, with multiplicity.

## The point stabilizer and the ordinary coset count

Start from the three-coloured matching graph for $C,T,U$. This is the Schreier graph for three free involutions with the backtracks deleted from words. Its based loop group is the point stabilizer. The subgraphs in colours $C,U$ and $C,T$ are alternating polygons, allowing two parallel edges of different colours. Each polygon is filled by its first returns since $CU$ or $CT$ traverses its full boundary in the two directions. The overlap of these subgraphs is the disjoint union of the single $C$-edges. Replacing each filled polygon by a vertex and each overlap by a connection between its two polygons gives exactly the graph with edge names $e$ and vertex rotations $a,b$. This preserves the based loop group. Paths between two incidences in a filled polygon agree, and the intervals of overlap have trivial loop groups. Equivalently, map a site to the midpoint of its $C$-edge, collapse a $C$-step, and route $T$- and $U$-steps through the corresponding white and black vertices. Under this identification the remaining native $UCT$ first returns give the based normal closure of the projected circuit words.

Conversely, the $C$-edges of any transitive matching triple give the edge names. In each alternating $C,U$ polygon choose one of its two orientations and use it to distinguish the positive signs of its edge names. Do the same in the $C,T$ polygons. Comparing the two choices at each edge gives $\epsilon_e$. The displayed formulas then return the original three matchings. Changing an orientation reverses that vertex rotation and negates its incident edge signs. Modulo these changes and renaming, the correspondence with simultaneous conjugacy of triples is bijective with the shores specified. If the face directions are retained there are at most $2^{c(a)+c(b)}$ readings per triple.

In the [index-six flag induction](three-perfect-matchings-over-the-three-point-flag-action.md), the ordinary subgroup $L=C_2*C_2*C_2$ has index six in the oriented flag mother $\Gamma$. Given a passing component, induction gives a sphere on exactly $m$ tetrahedra. For fixed $\Gamma$-conjugacy class of point stabilizers, the number of contained $L$-conjugacy classes is at most six by the six left cosets of $L$. Removing the orientation costs at most a further factor two. Thus the number of inequivalent passing components with $m$ edges, modulo the local direction changes, is at most $12S_m$. No marked covering or origin is needed. For a whole passing cubic graph the [incidence tree](four-copies-per-edge-of-an-arbitrary-cubic-schreier-graph.md#a-further-reduction-at-the-cut) and its coding give, at fixed sizes $m_i$ of the crossed components, at most $K^v\prod_i S_{m_i}$ original graphs for an absolute $K$. This uses only the quotient implication for arbitrary straight components.

## A rank bound on the number of possible registrations

For one connected component put $w=c(b),\quad z=c(a),\quad f=c(UCT)$. Let $o_W$ count orbits of $(U,CT)$ and $o_Z$ those of $(UC,T)$. These permutation pairs define rotation systems on the $2m$ letters, each with one fixed-point-free edge involution. They have the same $f$ faces and $2w,2z$ vertices respectively. Denote their total genera by $g_W,g_Z$.

The binary rows of the projected words have one dependency from each orbit of either map. Indeed the row sum over a union of faces on a set $O$ is the sum of the edge incidences of $x$ and $Tx$ over $x\in O$. An orbit of the first type is stable under $CT$, which names the same edge as $T$. An orbit of the second type is stable under $T$ itself. Overlaps between the two partitions of the face set form a connected bipartite graph because their joint group contains $U,T,CT$, hence $C$, and is transitive. Its binary vertex incidence rank is $o_W+o_Z-1$. A binary pass therefore requires
$$
            m-w-z+1 \le f-o_W-o_Z+1.
$$
Averaging the two Euler equalities gives
$$
           f=m-w-z+o_W+o_Z-g_W-g_Z.
$$
Both genera vanish. In particular
$$
            k=w-o_W+1=z-o_Z+1=(m+2-f)/2.
$$
The number of passing components at these parameters is at most $K_1^m(2k-1)!!$, with value one for the double factorial when $k=0$.

To see this, keep the planar components of the map $(U,CT)$ as unlabelled rooted maps. Such a list can be encoded at exponential cost using plane trees with corner slots and noncrossing pairings for the extra edges, allowing the size composition. The involution $C$ pairs their $2w$ vertex rotations in opposite directions, always in distinct $CT$-cycles because $C,T$ are fixed-point-free. Across the connected graph on the $o_W$ map components these vertex pairs form $w$ edges. Mark the pairs of a spanning tree by their slots at each component. Root that tree and order its children by the marked slots in the local map. Its ordered shape, the local parent marks and an ordered list of the maps specify all the tree pairings at exponential cost. Pair the remaining $2k$ slots arbitrarily. Each reconstructed pair costs at most the common vertex degree in angular shifts, of product at most exponential since all degrees sum to $2m$. This reconstructs $C$, hence $T=C(CT)$ and the entire triple. In particular the projected component count is exponential when $k=O(m/\log m)$.

## Realizing an arbitrary triple on a small cubic graph

Replace a degree-$d$ polygon of either shore by a straight trivalent tree with $d$ exposed ends if $d\ge3$. It has $d-2$ vertices and its single face lists the ends in any required order by attaching the edge names in sequence. For degree one use a trivalent vertex with one exposed end and a private parameter-three loop. For degree two take a trivalent vertex with two exposed ends and terminate its third arm by the degree-one gadget. The [loop computation](four-copies-per-edge-of-an-arbitrary-cubic-schreier-graph.md#bringing-every-sphere-count-into-the-cubic-family) kills each private loop generator by an inactive return. Mark the coherent positive sides on all the exposed ends. Join corresponding ends of the opposite shores by even edges, choosing the parameter zero or two to realize the prescribed $\epsilon_e$. The colours are the shore bits. All loops in the straight pieces are now killed, so passage to projected words preserves the **entire** filled group of this realization. The number of cubic vertices is $2m-2v_{\ge3}$, where $v_{\ge3}$ counts polygons of degree at least three. Marking the crossed edges and the local parameters recovers the projected component modulo local direction changes.

A degree-two polygon can also be suppressed. Prior to its two external crossings, the four paths through it take slots from one exposed end to the other by one odd reflection. For either pair of adjacent slots on the same side, both paths follow the same half-edges and reverse the order within that pair. There is one more turn than intervening straight edges, so the parity changes. The two possibilities are $i\mapsto 1-i$ and $i\mapsto 3-i$ modulo four. Any loop on a path has its letter killed by the private inactive return. Thus the two even edge reflections with the odd reflection between them give one straight edge. This substitution suppresses a subdivision in the projected graph, preserving its based group and all the exterior paths. The vertex count uses suppression at isolated degree-two polygons with neighbours on the degree-three shore.

Apply the [recoverable $k=1$ matching table](a-fixed-nearly-involutive-product-in-the-three-matching-mother.md) to an oriented $N$-tetrahedron input. Now $m=6N$, one shore has $2N$ triangles and the other shore has $e_j$ polygons of degree $j$, with $e_j$ the original edge counts. Before suppression there are $8N-2\sum_{j\ge3}e_j$ cubic vertices. Each of the $e_2$ suppressions saves two vertices, so the exact total is $8N-2\sum_{j\ge2}e_j$. Using $\sum_j e_j=N+V$ gives the stated formula. To invert, mark the edges that replaced a degree-two polygon. Each marked edge was used once. Its orientation choices and parameters before suppression use only constantly many bits. The other gadget types, the crossed edges and the cyclic data also require only local marks. The recovered triple determines the original oriented input. In particular $S_N\le K_2^N\sum_{v\le8N}C_v$ with the graph count of the cubic construction.

[Independent check of the signed permutation formulas against cubic circuit words, including degree-one and degree-two cases and the suppression parameters](verify_signed_cubic_projection.py).
