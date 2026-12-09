# Removing unmarked bulk from a join of two index cycles

For a t-by-g incidence matrix with m ones and t,g≥3, there is a generalized triangulation of S³ with two indexed core cycles and an actual marked cross edge for every one. It has size

    O((m+g+t) log(2+gt/(m+g+t))).

All constants are absolute. This improves the [rectangular collar bound](sparse-bipartite-receipts-in-a-heegaard-torus-collar.md) for very sparse matrices. In the balanced k-ones-per-column regime its logarithmic cost per marked incidence still matches the scale of the input entropy; the bound is not superexponential.

## Material row deletion

Start from the circle join C_g*C_t. Write r for a row vertex, u_i for a column vertex, and I_i for the original oriented column edge u_i u_(i+1), with indices cyclic. Set S_i to contain every row marked at either end of I_i, and three fixed distinct sentinel rows. Keep all g rows at one sentinel column edge I_0. Hence sum_i |S_i| ≤ 2m+3t+g. The full row cycle remains visible at I_0 and the whole column cycle at each sentinel row. Protect a rooted oriented copy of each and the required cross edges with finite roles.

Maintain a cyclic list L_i of active rows on every I_i. For each successive pair a,b in that list there is one current working cell ab*I_i. Initially every L_i is the full row cycle. Process the g row names once each, in a common priority order. At the turn of r, it is still present on *every* I_i. Remove it precisely on edges where r∉S_i. Group consecutive such edges having the same current predecessor a and successor b of r. A maximal group J is a proper interval, because I_0 never participates. On it replace

    [a,r,b]*J    by    [a,b]*J  ∪  (triangle a r b)*∂J.

Both sides are parameter balls with identical boundary. They are complementary balls in ∂((triangle a r b)*J). The two cap tetrahedra on the right meet on their common triangle a r b, even when the removed interval has large column width. The active cell count falls from 2|J| to |J| and two cap cells are added. Keep those cap cells outside every later working support. Triangular facets incident to another spatial copy of an arc with equal true endpoints are not interchanged by this replacement.

The physical gluing invariant is as follows. If oriented arc a→b is currently consecutive in the lists on BOTH sides of a column station u_i, the two corresponding working cells meet along their actual abu_i facet. This holds in the initial join. An inherited common arc outside a deletion keeps its facet. For a newly created common arc the deleted row r was still in both lists before this stage, between the same a,b. The two new occurrences must therefore be created simultaneously from the same neighbouring pair and in the same maximal deletion interval. Their internal gluing is the required one in the new parameter fan. An arc cannot become common by deleting r on only one side: before its common turn r had not yet been removed anywhere. Within one column edge consecutive working cells likewise meet on the intended two-column-vertex facet. Old working boundary pairings are copied by a replacement. These facts verify the next support even where a different cap meets the outside boundary. The three sentinel rows ensure a,b,r are distinct. No deletion need process an entire column circle or identify its interval ends.

At completion exactly Σ_i |S_i| working tetrahedra remain. The other cells are the two caps for every maximal deleted interval. All originally marked M_r u_i edges were protected in their incident working intervals. The mark distinguishes them from any other surviving incidence. In particular one need not infer an original zero merely from the absence of a physical edge. The rooted core cycles give the row and column names; finite simplex/occurrence roles suffice.

## Expected number of cap endpoints

Choose the common priority order uniformly at random. At a column station let S,S' be the permanent sets of its two adjacent column edges, T=S∪S' and Δ=S△S'. If r is kept on only one side it contributes one cap endpoint here. If r is removed on both sides it contributes none when its current ordered neighbouring pair agrees, and two otherwise. A difference of predecessors has a unique nearest live predecessor of r in the union. That vertex d must belong to Δ: every unprocessed row is present on both sides, and a processed row outside Δ cannot belong to just one of them. All permanently retained union rows are live. Therefore d is the nearest *static* vertex of T to the left of r; r is in its following union gap. All rows strictly between d,r were processed before r, as was d, which was retained on only one side. For the fixed cyclic interval [d,r], if its distance is h, this forces r to have last priority among h+1 distinct rows. Its probability is at most 1/(h+1). The same calculation holds to the right for a difference of successors. Counting both mismatches can only overestimate the two actual ends.

Consequently expected ends are bounded by |Δ| plus twice the sum, over each d∈Δ and its two incident T-gaps of lengths b, of Σ_(h=1)^b 1/(h+1). Each union gap is counted at most twice. Concavity gives O(|T| log(2+g/|T|)) at this column station. Apply concavity a second time over the t stations, using Σ|T|≤2Σ|S_i|. This proves the displayed all-size bound for at least one priority order. No independence across different column stations or gaps is assumed.

## What the cap bound does and does not measure

Each maximal deleted interval contributes a pair of physical cap tetrahedra of the form u_left a r b and u_right a r b with a joined base face. The two ends may be far apart on the column core. At a mismatching predecessor d, the side retaining d can have a run of such triangles with common d and successive row-record endpoints. The other side need not have that same apex. In particular a cheap retriangulation of an isolated link disk at u_left cannot delete exposed base faces while leaving their remote mates untouched. The expected number of ends is a raw count, not a bound on compatible fan rows or physical interface degree. A further shortening argument would need that separate material analysis.

The [native verifier](verify_sparse_join_pruning.py) checks every common boundary facet, every two-column sector pair, both index names, the exact equality of cap count and interface mismatches at every step, and the sphere output. Its two fixed data sets give 221→166 and 319→252 tetrahedra. The random-priority estimate above does not follow from these examples.

## Independent review

Root independently reviewed the relative replacement and the common-arc
induction. The shared global deletion order is essential: at the turn
of r it occurs in every active list, so an a--b arc cannot already
exist across r on just one side before that deletion. The sentinel
column edge makes each support a proper interval, and the three
sentinel rows keep all transverse corners distinct. A protected cross
edge remains on the boundary of any replacement involving its row as
an endpoint, so those incidences and the indexed cycles survive.

Root also checked the probability bound. A predecessor mismatch for
a row removed on both sides forces the nearest permanent union marker
d to have been processed already and all intermediate rows to precede
r. Thus the last-priority event on [d,r] has probability 1/(h+1);
the argument uses no independence between different mismatches. The
two applications of concavity give the stated bound with absolute
constants, including the dense regime where the added 2 in the
logarithm matters. Root read and independently ran the native verifier
to the two reported final sizes, including its actual shared-facet and
cap-cause assertions. No compatible logarithmic shortening of the
surviving paired caps has been established here.
