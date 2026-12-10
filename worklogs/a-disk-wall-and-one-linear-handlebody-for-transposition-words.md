# A disk wall and a linear-size handlebody on one side of a factorial row transition

Consider the [registered products on maximum-genus rows](a-cayley-graph-of-maximum-genus-rows-with-linear-product-transitions.md). A direct composite built from transpositions has a useful cut. For a shortest transposition factorization of any Y on the isolated sites the cutting surface consists entirely of disks. For a full m-cycle Y there are exactly three such disks, for every m. One of the two complementary handlebodies has an O(q) triangulation with all required boundary identifications. For the other half an explicit relative mesh costs O(q plus the sum of the transposition lengths measured around the site circle). In these estimates q is paid once for the whole word.

## Cutting the actual product

Take q=2m+1, X={1,3,…,2m−1}, c the unit shift, and the boundary permutation c². At a state P use the pair (a,b)=(P⁻¹cP,w_P c w_P⁻¹), where w_P=c⁻¹P c. Here P acts on X. To multiply by a transposition t on X, split the second branch point into t,z with z=t b. Run a simple branch point of monodromy t once round the first, fully ramified point, and fuse it back over the second disk. Use the Hurwitz direction of the cited construction. The outer boundary registration is unchanged. The split and merge can also be made into maps of balls: cone the boundary disk-cover charts of the local base ball. Their union upstairs is a sphere because the two disk charts have the same single boundary rim. These junctions lie strictly on the second side below.

Choose the same separating base arc δ in every time slice, with its endpoints on the outer boundary of the base disk. The first branch value remains on side A. All splitting and fusion is on side B. During each event the simple point crosses δ to enter A and crosses it again to leave. The crossing times of distinct events lie in disjoint intervals. The inverse image of δ×I is a properly embedded orientable surface L in the actual covering product. It is a degree-q cover of a rectangle with exactly 2r simple branch values for a word of length r.

Index a bottom lifted arc by its end t_x, so it joins t_x to b_(cx). The corresponding top arc joins t_x to b_(a_Y x), where Y is the final product of the word. The vertical sides carry the identity on their corresponding stations. Round the wall boundary the sheet permutation, up to inversion or conjugation, is

    a_Y⁻¹ c = Y⁻¹ (c⁻¹Y c).

The two factors have disjoint supports X and c⁻¹X. If k=m−c(Y|X), the transposition length of Y, the wall has q−2k boundary components. Its Euler characteristic is q−2r. If it has d components of total genus h, then

    h + (q−2k−d) = r−k.

Every component has boundary, since it covers a disk with branch values in its interior. When r=k both terms on the left vanish. Thus L consists of q−2r disks. The [finite verification](verify_hurwitz_row_routing.py) also follows the actual entry and exit transpositions through every shortest word on up to five isolated sites. It compares their wall permutation and the lengths of both middle-disk boundaries with the endpoint formulas.

The product before cutting is a handlebody of genus q−1. Cutting a handlebody along properly embedded disks gives handlebodies. Both sides are connected: in each base half every sheet is connected to the others over the initial full-cycle branch point, and paths in the complement of the branch graph reach that initial surface. The boundary of each half covers a sphere with two full-cycle branch points at the time ends and 2r simple wall branch points. Its Euler characteristic is 2q−2(q−1)−2r=2−2r. Hence each half is a genus-r handlebody. For an m-cycle, r=m−1 and the two rank-(m−1) pieces meet in only three disks.

## A relative linear mesh on side A

The branch tangle in this half has one vertical full strand and r simple proper arcs with both ends on the wall, one excursion per time interval. Each simple arc is boundary-parallel away from the full strand. To see the *registered* boundary trace, isotope the excursion, in its own time interval, towards the long way round the boundary of the half-disk, through its outer side. The arc from the wall to the wall makes one turn about the first point when completed by the short wall path. Push it from the inside to a boundary arc with the same turn, choosing the bridge disk on the outer side, away from the full strand. The different bridge disks have disjoint time intervals. Their boundary arcs each run along the wall to one end of δ, across the single base exterior strip, and back from the other end along the wall. The length here is one base excursion, independent of how far apart the two affected sheet labels are.

At each simple branch arc the two active lifts of its bridge disk join along that arc to form a proper disk upstairs. Its boundary consists of two lifts of the outside trace. Ordinary one-sheet lifts need no marks. These r disks are disjoint. Cutting along them undoes the simple branch bridges; in the model cut along the base bridge disks this just opens the crosswise gluing of the two moving banks. The residual cover is a ball over the ball with the one full strand, with boundary collars. Equivalently in each single-event piece the nonseparating bridge disk cuts its solid torus to a ball, and consecutive pieces meet along their full disk ends.

The surface boundary chart consists of the two end disks, the wall disks and the outer strips. It has O(q) total rim segments before adding the meridian traces. Each chosen co-core contributes a bounded number of intersections with these seams: it uses the two active lifts of a path crossing a bounded number of BASE seams. On each wall disk or outer strip the resulting arcs are disjoint. Triangulate their complementary disks, adding auxiliary arcs in empty regions if needed. Cutting the handlebody, meshing the two copies of every meridian consistently, and coning the resulting sphere builds a marked handlebody with O(q+r) tetrahedra. This construction includes the disk-wall boundary order, the outer station intervals and both end charts. It does not lift the full width over every event.

## A weighted relative mesh on side B

For one event the B-side is a solid torus by the same disk-wall calculation at r=1, using the current full cycles as the starting point. During the excursion its middle horizontal slice consists of the two disks associated to the cycles of z=t b. For t=(u v), the lengths of those cycles are the two circular distances between u and v in the full b-cycle. This follows by cutting the cycle b at its two incoming arrows to u and v and reconnecting crosswise. Choose the disk on the shorter cycle, of length d_t.

That disk is a meridian of the event solid torus. Indeed the two disks together separate the before and after portions of the event, each connected since it meets a full-cycle time end. Cutting only the chosen disk leaves the two portions joined by the other disk. A nonseparating proper disk in a solid torus is a meridian. Consecutive event pieces meet along entire disks in the B-side at the times between excursions. Thus the r chosen meridians form a complete disk system of the whole B-side: after cutting, event balls are joined successively along disks and give one ball. The intermediate full time slices certify this fact and need not be installed in the final mesh.

The boundary of the chosen disk alternates d_t lifted wall arcs and d_t exterior arcs in its horizontal time slice. Distinct events have disjoint levels. The total boundary-seam and disk-cap cost is therefore O(q+Σ d_t), by meshing and coning the single cut ball as above. In fact the price can be read in advance in the original c-order: the state b=w_P c w_P⁻¹ is a conjugate by a permutation fixing every point of X, so the cyclic distances between u,v in b equal their distances in c. Both end-disk charts can be retained or matched by ordinary disk collars.

Glue the two meshed halves back. On each wall disk the A and B triangulations can differ substantially. First synchronize its boundary subdivisions and then use a disk-times-interval collar coned on its triangulated boundary. Its size is linear in the sum of the two disk charts and their boundary lengths. This realizes the original gluing, since a homeomorphism of a disk is determined up to isotopy relative to its boundary by its boundary restriction. The outer vertical strips and the prescribed page ends extend over those collars at the same cost. There is no need to overlay the competing meridian traces inside a disk.

This proves an actual boundary-registered product for a shortest transposition factorization with

    cost ≤ C (q + Σ_t dist_c(u_t,v_t)).

The earlier O(q log(m+1)) routing bound still applies independently. The weighted construction saves the repeated full-width charge when the chosen transpositions are short. It supplies a linear-cost A-side even for arbitrarily long jumps.

## A target on just one handlebody

Take the (m−1)! distinct m-cycles on X and choose one shortest factorization per cycle. In this case the A-side and all three interface disks are paid at O(q), apart from any subdivisions required by the B-side chart. For the B-side one may use any relative triangulation equivalent to its prescribed handlebody with the marked boundary seams and disk ends. Interior branch loci and the displayed time slices need not be retained.

If factorially many such states have B-side cost o(m log m), their genuine products supply independent out-and-back choices in the fixed-start sphere open book, with its closure paid once. A weaker subfamily also suffices whenever its logarithmic count divided by q plus its uniform B-side cost is unbounded. The single handlebody estimate with that gain remains open. Substituting a second outer-excursion handlebody with the same registered rim kills at least m−1 independent classes on the initial page modulo two, even when its transposition tree is chosen independently. The [wall reflection calculation](two-cheap-braid-halves-have-a-wall-reflection-kernel.md) gives those classes explicitly.
