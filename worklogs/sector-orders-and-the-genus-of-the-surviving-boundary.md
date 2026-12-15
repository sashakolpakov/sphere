# Sector orders and the genus of the surviving boundary

In the eight-packet terminal example, two choices of where to cut the same triangulation give different answers for arbitrarily many copies. Cuts at pages 2 and 5 give planar complementary regions for every order. Cuts at pages 0 and 3 place the matching in one connected region whose genus is twice the genus of the corresponding chord diagram.

## Reading the initial surface

The fixture specifies the three-dimensional face pairing, the ideal vertex, both poles, the polar faces in the seven ordinary packets, and the seven separator pages. Number pages from zero. On the closed link of the ideal vertex, separate the numerical star from the chronological comb at each pole, and the two tripods at each packet. Contracting each of these trees within its own disk preserves the complementary surfaces. In the link map one separates their incident darts into contiguous intervals of the actual cyclic vertex orders. The faces of the surrounding surface remain part of the calculation.

Cut along the two resulting horizontal graphs. Eight of the complementary surfaces are annuli and the ninth is a four-holed sphere. Each selected page traces a proper arc of two link edges. In the computation, tracing both sides of these edges identifies the boundary circle of the cut region on which each bank lies. The input triangulation and its marked flags are included, so these assertions can be checked before any copies are joined. [Native checker](verify_fan_boundary_regions.py) · [Compressed fixture](fixtures/fan-boundary-regions.json.gz)

## Joining copies

Pages 2 and 5 lie in different complementary regions. Cutting along both gives seven untouched annuli, a disk and a pair of pants. In each of the two cut pieces its two banks are intervals on one boundary circle. Cut $d$ copies this way and reglue the sectors in any cyclic order using the indicated orientable page maps. The touched pieces join in cycles, with an entering interval and a departing interval on the same boundary circle of every piece. Connecting successive pieces of a chain adds no genus and keeps its two unused intervals on a common boundary circle. Its final orientable gluing splits that boundary circle in two. This proves planarity for every ordering and every $d$.

Pages 0 and 3 both cut the four-holed sphere. They leave an annulus, with the two banks of the first arc on one rim and the two of the second on the other. Pages 5 and 6 have the same property. In either construction, let $O$ be the prescribed $2d$-cycle of sectors and $R$ the fixed-point-free involution exchanging the two sectors of each copy. Moving from an entering bank across its sector and into the next sector gives the return $OR$, with composition read right to left. Its $q$ cycles assemble the rim collars into $q$ planar pieces by the preceding interval-gluing argument.

The $d$ middle annuli of the original copies now connect these pieces. Their incidence graph is connected because $\langle OR,R\rangle$ contains the full cycle $O$. Joining along a spanning tree adds no genus. Every remaining middle annulus attaches to two boundary components of the same connected surface and adds one handle. The reassembled exceptional region therefore has genus
$$
                          d+1-q .
$$
The other $8d$ regions are annuli. Thickening the circle with its $d$ matched pairs as an orientable one-vertex ribbon graph gives $q$ boundary circles. Its genus is $(d+1-q)/2$. Thus the exceptional region passes the genus-at-most-one test precisely for the noncrossing pairings.

The calculation determines the two-dimensional input to the [cuff-filling theorem](removing-a-proper-product-between-two-boundary-roses.md). Applying it to a sphere count also requires a proper product in the three-manifold and distinguishable data in its exterior. For example, the arbitrary order at pages 2 and 5 is originally read around the common numerical edge. If that edge is removed with the product, its cyclic order is unavailable as a mark in the output. An independent record of the order is needed for a factorial lower bound.
