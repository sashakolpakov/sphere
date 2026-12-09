# Two independently readable choices at opposite edges of each grid tetrahedron

For q≥7 take the simplicial join of q-cycles with cyclic vertices a_i and b_j. Its q² tetrahedra are T(i,j) = {a_i,a_(i+1),b_j,b_(j+1)}. Choose a set D of m cells. Stellar subdivide each at its own vertex t_ij, costing three additional tetrahedra per cell. All old edges and old triangular faces persist. At the physical row edge a_i a_(i+1), the new tip t_ij lies between b_j and b_(j+1). At the opposite column edge b_j b_(j+1), it lies between a_i and a_(i+1). The two physical edges have disjoint endpoints.

Prescribe for each occupied cell one row output b_k and one column output a_l. On each initial row circle draw chords from its token occurrences to their selected b occurrences; do likewise on each column. Suppose that within each circle the chords are noncrossing with distinct endpoints. There is no restriction between different circles.

For each row chord make the native 0→2 move between its two indicated faces. It adds t_ij b_k. The two daughters retain the complementary closed intervals. Every remaining chord on this row stays on a single daughter. No row move opens a face or creates a tetrahedron containing two B vertices, so all physical column circles remain literal, including their token pages. The symmetric argument applies to column moves. Thus the schedules can be interleaved. The resulting spheres have exactly

    N = q² + 7m tetrahedra.

## Unmarked inverse

The [physical-edge decoder](dense-catalan-rows-and-their-affine-schreier-actions.md) removes every target-separation condition in this section. It uses physical multiplicity and degree. The following simpler proof uses just the underlying simple graph for the separated sector.

In each alphabet require the selected target to be neither cell endpoint nor a cyclic neighbour of either. Each token then has six distinct neighbours, three in each alphabet. Every original site has at least q+2 distinct original neighbours. Simple degree greater than six identifies exactly the original vertices. Their induced simple graph remains the join of the original cycles. Its complement has two connected components, one per cycle, since the complement of a cycle of length q≥5 is connected. Both alphabets and cyclic orders are recovered up to independent dihedral actions and interchange.

Of the three neighbours of a token in either factor, exactly two are consecutive on the recovered cycle. They give the input coordinate; the remaining neighbour gives the output. This recovers D and all four entries (i,j,l,k) from the unmarked sphere. Each sphere represents at most 2(2q)² indexed tables. The inverse has no scheduling or token-labelling factor. For ordinary simplicial outputs one barycentric subdivision costs 24 tetrahedra per original tetrahedron. Forgetting the dimension colours costs at most an exponential factor; the four distinct true corners in every original tetrahedron give a regular simplicial cell structure.

For a concrete family take q divisible by 12 and occupy positions congruent to 0 or 1 in each block of 12 on both axes. In each row, independently let position 0 of each occupied column block choose 8 or 9 in that block and position 1 choose 5 or 6. Chords nest within a block and are disjoint across blocks. Make analogous independent choices down each column. With m=q²/36 occupied cells this gives 4^m indexed tables at one size. It demonstrates simultaneous choices; it does not make their logarithmic count superlinear in N.

## A quantitative target beyond the direct reads

For q divisible by 8, occupy the first q/4 column positions in every row. For each row independently assign those positions bijectively to b-targets in the third quarter of the circle. Fix the column outputs by taking l=i+q/2 modulo q. For q sufficiently large all targets satisfy the separation requirement. These are ((q/4)!)^q tables, of logarithmic cardinality (q²/4)log q+O(q²). The terminal-neighbour inverse above works for any implementation that preserves exactly its graph hypotheses or supplies bounded-cost marks distinguishing the roles and original incidences. Realizing this many, or a fixed positive fraction of this logarithmic count, at o(q² log q) cost would give the requested superexponential lower bound. Many rows in this factorial source have crossing chords, so the direct schedule does not establish that cost.

The [native verifier](verify_opposite_edge_cell_records.py) stellar subdivides the indicated cells, performs the genuinely interleaved native pillows, recognizes spherehood, serializes the result to an unlabelled isomorphism signature, and recovers all coordinates and targets there. The two verified sizes are 172 and 688 tetrahedra.

## A fixed group and an actual factorial subgroup count

There is an explicit subgroup source with *all* q² cells occupied. Let q be a multiple of four, q≥16. Choose each row permutation π_i by mapping each consecutive quarter of the b-cycle bijectively to the opposite quarter. These choices always separate b_(π_i(j)) from b_j and b_(j+1) as required above. (The closest such targets have circular distance at least q/4 from the endpoint pair.) Take the fixed column target l=i+q/2.

Let G = ⟨r,c,p | [r,c]=1⟩, the free product of the rank-two free abelian group with an infinite cyclic group. On Ω=(Z/q)² set

    r(i,j)=(i+1,j),    c(i,j)=(i,j+1),    p(i,j)=(i,π_i(j)).

The translations act regularly, so these are transitive degree-q² actions. The isomorphisms of two such named Schreier graphs must commute with both translations, hence are translations themselves: the image of (0,0) determines the map on all of Ω. Unbased transitive actions correspond exactly to conjugacy classes of index-q² subgroups by taking point stabilizers. Thus the displayed family gives at least

    ((q/4)!)^(4q) / q²

actual subgroup conjugacy classes of the single group G. Its logarithm is q² log q−O(q²). Different integers q need no comparison of labels. The cell decoder recovers each candidate p after an axis naming and choice of cyclic registrations, at most 8q² possibilities. The unrestricted subgroup count is therefore available before the geometric estimate. The missing estimate is the number of those actions admitting the cheap sphere realization, not a count of labelled histories. Most formal tables are not covered by the noncrossing theorem.

In fact no fully occupied quarter-opposite row has a direct noncrossing perfect matching on its original circle. Every noncrossing perfect matching of a circle has an adjacent matched pair, and the opposite-quarter requirement excludes every such pair. General dense rows do have direct sphere realizations in the full Catalan sector by the physical-edge decoder. The [crossing chart](crossing-row-singularities-and-open-book-fillings.md) calculates the exact cost in link genus outside it.

## A marked sphere realization for every action at O(q² log q) cost

In the original join, the closed star of the row edge a_i a_(i+1) is the ball obtained by joining that edge to the b-cycle. Its boundary consists of the two cone disks with apices a_i and a_(i+1). These q balls have disjoint interiors and together fill the sphere. Adjacent balls share one cone disk and all disks share the same rim.

In the i-th ball pair the boundary facet a_i b_j b_(j+1) with a_(i+1) b_(π_i(j)) b_(π_i(j)+1) for every j. Each of its 2q facets occurs once. The [relative pairing ball](euler-pattern-pruning-by-unmarked-ball-replacements.md) realizes these q prescribed pairs by disjoint dual passages in O(q log(q+1)) tetrahedra while retaining the whole boundary. Replace all row balls in this way. Their boundary identifications are unchanged, so the result is a sphere of O(q² log q) tetrahedra for each action, including actions with crossing row chords.

Mark the common rim edges, the interface triangles and the dual passages within each replacement, using a fixed number of bits per incidence. Cutting at the interface triangles recovers the individual balls and their cyclic adjacency. Choosing a start and direction for that cycle and for the rim fixes every facet index. Following the passages within each ball then recovers all π_i, with at most (2q)² choices of registration. This inverse uses neither separate names for the q rows nor labels on individual paths. Finite marking costs at most exp(O(N)) at N tetrahedra.

This realizes the entire subgroup source on the same order of cost as its logarithmic count. The open estimate is a strict saving in this cost for enough distinct actions. The earlier degree-six token inverse already dispenses with marks for rows that admit direct reads.
