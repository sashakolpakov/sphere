# Crossing row permutations, their exact singularities, and a common sphere filling

A row permutation on q sites has a linear-size tetrahedral record even if all its native edge reads cannot be performed. In that record the obstruction is an explicit surface, with genus determined by two cycle counts of the permutation. Rows of a common genus can be retained in one S³ by resolving their successive singularities as products of surfaces. The cost of the products is a separate geometric parameter. With many rows the final choice of monodromy can be paid only once.

## The matching surface inside one fan

Start with the [stellar cycle join](opposite-edge-reads-with-unlabelled-cell-coordinates.md), using r row edges and q column edges. In cell (i,j) the four children of the central token t_ij split two and two. The two containing a_i a_(i+1) belong to the row fan at that edge. The two containing b_j b_(j+1) belong to the column fan. Thus each tetrahedron belongs to precisely one fan. A row fan is e*C where e=uv is its physical axis and C is a circle of 2q actual sites alternating b_j,t_ij. Its boundary is the suspension of C by u and v.

Pair t_ij with b_(π(j)) for an arbitrary permutation π. Open the 2q original face gluings uvx at the matched sites. For each pair x,y add two tetrahedra uvxy. Join these to each other across uxy and vxy. One new tetrahedron joins the successor bank at x to the predecessor bank at y, the other joins the two remaining banks. Here successor is measured in the one initially chosen orientation of C. This is a simultaneous orientable face table with the old outer boundary. For noncrossing choices it agrees with the consecutive native moves. For crossing choices there was no requirement that both faces still belonged to the same physical edge.

Let ρ be the circular successor on the 2q sites and M the fixed-point-free pairing. Walking round a surviving physical uv edge traverses an old gap and takes the crosswise continuation at its paired end. The number of such edges is f=c(ρM), with c denoting number of permutation cycles. Writing s(j)=j+1, the two restrictions of ρM to the token and site positions give

    f = c(π) + c(sπ⁻¹).

Subdivide each physical uv at its own midpoint. Every old or new uvxy tetrahedron becomes two tetrahedra on the common triangle mxy. The face maps on the u and v sides induce the very same triangle maps on those middle triangles. Thus the patch is exactly the suspension of a triangulated surface F(π), relative to its original outer suspension. Concretely, cut the original disk fan into sectors at the stations, join the sectors at paired cuts by orientable bands on the inner side of a boundary collar, and cap each of its f inner boundary circles by the fan on its midpoint. This gives a connected orientable surface with one outer rim C. Its 4q triangles have 7q physical edges and 2q+f vertices, so

    genus F(π) = (q+1−c(π)−c(sπ⁻¹))/2.

The physical target edges on F are the matching bands' middle edges. An old rim edge and a matching edge with the same endpoints remain different edges. In a full r-by-q table with both sorts of reads, the formal table has 8rq tetrahedra before midpoint subdivision. Row and column contributions to the link genus of a token vanish. At a_i the two adjacent row genera add, and at b_j the two adjacent column genera add. To see additivity, the initial link is a sphere, with disjoint small direction disks about the two axes through that vertex. Each fan replaces its disk by a once-punctured surface of the indicated genus. On the boundary rim of a fan the link replacement has the ordinary local half-ball type. This accounts for all token sites and all other fan appearances. The [formal face-table verifier](verify_crossing_grid_ribbon_charts.py) checks these assertions independently of the cycle formula.

## Factorial multiplicity at a single genus

For odd q≥3 the maximum g=(q−1)/2 occurs exactly when both π and sπ⁻¹ are full q-cycles. There are exactly

    L(q) = 2(q−1)!/(q+1)

such permutations for fixed s. Indeed they correspond to ordered factorizations of s into two full cycles. The class multiplication formula gives ((q−1)!/q) times the sum of (−1)^j/binom(q−1,j), for j=0,…,q−1. Only hook characters contribute at a full cycle, with values (−1)^j and dimensions binom(q−1,j). For q odd, evaluate the sum by substituting 1/binom(q−1,j)=q∫₀¹ x^j(1−x)^(q−1−j) dx. The alternating geometric sum integrates to 2q/(q+1). This proves the claimed count. Alternatively, for all q, a uniform π and sπ⁻¹ have individually uniform distributions. Their expected total number of cycles is 2H_q, so some value f=O(log q) already accounts for at least q!/O(log(q+1)) choices.

Thus the same two physical copies of each row axis, in the sense of the same edge count f=2, suffice throughout a factorial family. Their two apices carry high-genus links. For independent rows the logarithm of the source count is r log L(q). In the affine expansion construction these are distinct conjugacy classes on a square grid. For rectangular grids the two named coordinate translations alone allow at most rq simultaneous renamings. [Schreier actions on the square grid](dense-catalan-rows-and-their-affine-schreier-actions.md)

The saved [verification results](crossing-grid-ribbon-chart-verification.json) include all permutations in degrees 3, 5, 7 and 9. The maximum-genus counts are respectively 1, 8, 180 and 8064. Six geometric fixtures also check the links and suspended surfaces through a 4096-tetrahedron subdivided chart.

## Resolving a cycle of rows

Use arbitrary row matchings of one genus g and leave the column fans in their initial stellar state. For each (i,j), the two remaining column tetrahedra are the suspensions from a_i and a_(i+1) of the triangle b_j t_ij b_(j+1). Adjoin this triangle to F(π_i) along its two old rim edges. Doing this at all j replaces the alternating b/t rim by the original b-cycle and preserves the genus. Denote the extended surface by P_i. Its actual matching, its tokens and both its former rim and new boundary remain available in the chart.

The whole space is now a cycle of suspensions of the P_i. Consecutive suspensions meet in the disk which cones the common b-cycle from their common a vertex; nonconsecutive ones meet along the b-cycle. This is an explicit gluing description. For g>0 the suspension apices are singular. In particular the suspension of P_i itself cannot be replaced relative to its whole boundary by a modification confined away from those apices.

Truncate the a_i vertices in a fixed subdivision. At a_i the exposed surface consists of copies of P_(i−1) and P_i glued at their boundaries, with an annular collar if the seams are separated. Fill with a handlebody P×I using the two pages as its ends and that annulus as its side. Here P is an orientable genus-g surface with one boundary component. Use the actual end charts and the common parametrized b-cycle, including a chosen b origin. Each filling determines a boundary-relative page transition, whose triangulation and end identifications must be supplied.

The result is the closed open book of the product of the page transitions. Away from the b-cycle, the parts between an equatorial page and its truncated copy are page collars; the inserted products concatenate these in row order. Near the b-cycle, the angular circle through successive rows bounds a meridian disk of the unchanged binding solid torus. Its other direction is the b-cycle. This fixes the filling slope, including the boundary-twist convention. A positive Hopf stabilization preserves the ambient three-manifold. Starting with the disk book of S³, perform one stabilization that splits a boundary component and one that joins the two components, repeating g times. The resulting once-bordered genus-g page supplies an S³ monodromy. Transport that monodromy to a chosen initial marked page fixing the boundary parametrization. [Open-book stabilization](https://annals.math.princeton.edu/wp-content/uploads/annals-v182-n2-p08-p.pdf#page=3)

If the actual product meshes use τ cells altogether, the closed marked sphere uses O(rq+τ) tetrahedra. The linear term includes the fan charts, the fixed truncation and the binding collars, with no unpriced overlay of surface triangulations. The middle P_i survive as marked pages. Their cyclic order is read in the physical link of any oriented binding edge. Within each marked page, follow the original rim from b_j to t_ij and then the marked matching edge to b_(π_i(j)). Finite roles on cells specify all of this, without row or site names. At most O(rq) cyclic starts and directions need be chosen. Forgetting the finite roles loses at most exp(O(N)) at sphere size N. The degree-two inverse of the unfilled table is unnecessary after the apices have been removed.

## Paying for the sphere monodromy once

Fix q and any one initial chart of the same genus. Suppose a walk of length m through marked row charts is supplied with registered triangulated product transitions, of total cost T. Traverse that walk and then its exact reverse, using copies of the transitions with the two ends exchanged. The boundary-relative monodromy cancels, even if the forward product is complicated. Close at the initial chart with the single S³ monodromy just constructed. Its finite triangulation cost B(q) is independent of m and of the walk. Repetitions of the first or last chart can be used at the turnaround. A marked start and direction recover the forward list; even without these marks the loss in reading the list is only polynomial.

In particular, let a finite connected simple graph of row charts at width q have distinct indexed matching tables as its vertices and degree at least D(q). An edge must have a registered product of cost at most A(q), usable in either direction. From a fixed start there are at least D(q)^m distinct walks. For arbitrarily large m they yield sphere records with cost O(m(q+A(q))+B(q)). Hence

    log D(q)/(q+A(q)) → ∞

along any sequence of widths would prove superexponential growth. Alternatively, a single central chart with D(q) distinct inexpensive neighbours suffices, using independent out-and-back excursions. Neither a global monodromy constraint nor its possibly expensive mesh needs to be charged on every step. Equal genus provides the topological products and the factorial supply of candidate rows. A rich enough family of inexpensive *registered* products is still missing.

A separate [local-tube filling](unequal-genus-page-caps-and-the-registration-cost.md) permits arbitrary row genera and keeps the binding unknotted. Its cost charges explicitly for the two cut systems and seams on each input page. The [disk-book cost theorem](disk-books-and-the-direct-sum-cost-of-row-matchings.md) explains why retaining full intervening disk pages instead would charge independent relative tangle costs.
