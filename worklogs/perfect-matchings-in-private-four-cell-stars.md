# Perfect matchings in private four-cell edge stars

This gives a weaker protected encoding target than a full indexed
row/column incidence matrix. No true row name is required in the
inverse. The remaining task is to remove the unmarked material at
cost o(m log m); the construction below does not attain that cost.

## Private witnesses

Let t=2m and prescribe a perfect matching of the t cyclically indexed
column vertices u_0,...,u_(t-1). Begin with the join of this column
cycle and the row cycle

    d_0,a_0,d_1,a_1,...,d_(m-1),a_(m-1),d_0.

It is a sphere S^1*S^1. Assign one matching pair {u_x,u_y} to each
active row a_i; this row assignment is only a construction choice,
not an extra datum to recover. In lk(a_i), the four-cycle

    d_i--u_x--d_(i+1)--u_y--d_i

separates the two column arcs. Split the vertex along this cycle,
using a fresh b_i on one side and its four-tetrahedron collar. The
new actual edge a_i b_i has degree four and link precisely that
four-cycle. Supports for different active rows have disjoint
tetrahedron interiors and fixed common boundary faces. Thus all
splits are legitimate relative sphere operations, at four cells
per pair.

Mark the core edge, the column-vertex roles, and the original column
cycle, including an origin and orientation. The two column directions
in the core's actual link recover {u_x,u_y}. Neither the dummy names
nor the active row names are needed. In particular this inverse does
not require a path from a cap to a separately indexed row vertex.
Later operations are allowed to change those names, provided the
actual marked core star and its two indexed column ports survive.

## Removing both working row vertices

For either endpoint a of a private core, its working half is the
literal relative ball

    [d_i,a,d_(i+1)] * J,

where J is its nonempty proper column arc. Replace it by

    [d_i,d_(i+1)]*J union (d_i a d_(i+1))*boundary(J).

These are the usual complementary three-balls in the boundary of
the four-ball (d_i a d_(i+1))*J, with the same parameter boundary.
The two added cap tetrahedra retain the old attachments to the
private core. The fresh d_i--d_(i+1) axis is a physical new edge;
an existing exterior edge with the same endpoint names is distinct.
The surplus is 2-|J|.

Apply this independently to both column arcs for every pair. The
four-cell core stars remain untouched. The resulting sphere has

    m*t + 8m

tetrahedra: 4m core cells and 2m mixed circular rows. A row's blue
rim is its column arc closed through its old endpoint a_i or b_i,
so its sector length is |J|+2 and its rim is simple. Summed over all
rows, the length is m*t+4m.

Root also realized this replacement by cloning the complement of
the core disk in lk(a), at surplus four, followed by collapsing the
fresh working edge to d_i. The
[occurrence-level checker](verify_pair_core_complement_collapses.py)
performs both endpoint reductions for all four pairs of its complete
sphere. It gives 80 to 64 cells, preserving every actual degree-four
star and every original column-cycle edge. The relative-ball argument
above supplies the all-size proof without requiring an unproved
general edge-collapse criterion.

## The present compression bound and counting target

Between consecutive dummy banks, the two pairs of column endpoints
partition the column circle into at most four long matching runs.
Thus the total number of long compatible bank runs is O(m).
Short cap-side contacts meet the fixed four-cell witnesses. Protect
one working sector containing each original column-cycle edge,
at most t further fixed cells, so later shortening cannot erase the
source indexing. Retiring those sectors creates only O(m) further
row ends and interface breaks. Every blue rim has multiplicity one.

The existing relative shared-turn theorem consequently gives
N=O(m log m), preserving the witnesses and indexed cycle. This is
still the input entropy scale. A subentropy estimate has not been
proved.

There are (2m-1)!! perfect matchings, whose logarithm is
m log m+O(m). A fixed finite palette on the O(N) flags of an N-cell
output allows exp(O(N)) markings; the cycle origin and orientation
fit this allowance. Reading its marked stars recovers the matching,
up to that explicitly priced allowance when marks are forgotten.
Thus an output-size bound N=o(m log m), for a sufficiently large
subfamily and with the same inverse, would imply the desired
unbounded exponential rate. The initializer and normal form alone
do not supply this bound.

## The subgroup and Schreier-graph interpretation

The same family is a direct subgroup-conjugacy family for the fixed
group Gamma = <a,b | b^2=1>, isomorphic to Z*C_2. On t=2m points let
a be the single cycle (0,1,...,t-1), and let b be the fixed-point-free
involution given by the perfect matching. The action is transitive
because a alone is transitive. A point stabilizer is therefore an
index-t subgroup, and changing the point conjugates that subgroup.

Two transitive actions give conjugate stabilizers exactly when their
unrooted generator-labelled Schreier graphs are isomorphic. This is
the usual coset identification: send a chosen point to its stabilizer
coset and extend equivariantly. Within the normalized family where
a is this fixed cycle, an isomorphism must commute with a. Its value
at 0 determines its values at every a^j(0), so it is one of the t
cyclic rotations. Consequently the matchings give at least

    (t-1)!! / t

distinct subgroup conjugacy classes. If cycle orientation is also
forgotten in the geometric reading, allow the extra reversal factor
two. Neither quotient changes the m log m+O(m) logarithmic count.

The private four-cell stars recover precisely the b-edges, and the
marked oriented column cycle recovers the a-edges. Thus the protected
geometric datum is a Schreier graph for one fixed group, without
named row vertices. Passing to conjugacy classes is already priced
by at most a cyclic factor here. The remaining obstacle is the
tetrahedron cost of realizing this many classes while retaining that
graph; the subgroup count alone does not give a sphere-count saving.

For constructions requiring every matching chord to avoid cycle
adjacency, a clean subfamily retains the same entropy scale. Match
the first m consecutive column vertices bijectively to the last m.
Only two cycle edges cross this bipartition. Forbidding each excludes
at most (m-1)! bijections, so at least

    m! - 2(m-1)! >= m!/2, for m>=4,

remain. All matching neighbours are then distinct from both cycle
neighbours. Their subgroup-conjugacy quotient still has orbits of
size at most t. No asymptotic probability estimate is needed.

The geometry agent constructed and checked the private-star
initializer. Root supplied the complement-clone reduction and
its direct relative-ball interpretation, the protected-column
interface ledger, and the stated counting reduction.

The geometry agent independently checked the all-size half-row replacement and subsequent ledger. The two arcs have disjoint working-cell interiors, and both relative refills leave the four tetrahedra of the marked core star intact. The two mixed-row lengths at a given pair sum to t+4. At a fixed dummy bank the two neighbouring chords introduce at most four column-circle breakpoints before the additional fixed-sector guards. Freezing a working sector on each original column edge costs O(t) and introduces only O(t) more exposed bank occurrences; all surviving pieces keep simple blue rims. The normalized cyclic generator has exactly its rotations as centralizer, giving the stated t-fold ambiguity for the unrooted labelled graphs.
