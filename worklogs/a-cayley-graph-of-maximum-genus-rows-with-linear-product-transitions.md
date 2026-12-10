# A symmetric group of maximum-genus rows with linearly priced product transitions

For q=2m+1, there are m! distinct indexed maximum-genus matching pages, all with the same boundary parametrization, on which right multiplication by **any noncrossing permutation on m letters** has a registered product of O(q) tetrahedra. The constant is independent of the permutation, m and the current page. A fixed page thus has Cat(m) different such neighbours including itself. Every one of the m! pages can be reached in at most 2 ceil(log₂ m)−1 of these transitions for m≥2. This supplies inexpensive transitions at every vertex of a factorial family in the [open-book construction](crossing-row-singularities-and-open-book-fillings.md).

## A row as a cover of a disk with two branch values

Compose permutations from right to left. Let s be the boundary cycle. An ordered factorization a b=s into two q-cycles determines a degree-q disk cover totally ramified at two interior points, with one boundary component. Cut the disk along a properly embedded arc between two boundary points separating its branch values. Its lifts match the two alternating sets of q boundary sites. Label a lift at the first site by its sheet and continue the name along the first oriented boundary interval to the second site. Returning from the second site by the lifted separating arc gives the permutation of the first lobe, which we take to be a. The other lobe, based using the other side of the first, has cycle permutation s a⁻¹, conjugate to b=a⁻¹s. In this convention the complementary boundary walk first applies a, then s a⁻¹. Equivalently one chooses the based meridian for the second point conjugate to that second lobe, so that the ordered product of the two named meridians is s. This is just a choice of access paths in the twice-punctured disk.

Cutting the covered surface along these q lifted arcs gives two disks. In the row table the matching arcs similarly divide the surface into the stars at its two edge midpoints, cut along the rims and target arcs. More generally there is one such disk per cycle of each lobe permutation. Thus the lifted contour is the actual matching page F(a) with its marked rim and target arcs. To recover the page with the additional b-cycle, attach its q outside triangles on the prescribed alternating boundary intervals as in the row construction. Linear-size end charts for these descriptions can be exchanged relative to the marks. The cell disks have O(q) total boundary length. After synchronizing their sides, cone the boundary of a disk-times-interval for each disk to match the two triangulations. This also works in the characteristic disks when sides are identified later.

## Split one full branch value, braid once, and fuse

Write |p|=q−c(p), the transposition length. Suppose b=t z with |t|+|z|=q−1. In a small disk about the second branch value replace it by two branch values of monodromies t,z. Its covered disk has connected boundary since t z=b is full. Its Euler characteristic is q−|t|−|z|=1, so it is a disk. This recharting has a three-dimensional product relative to the outer collar. The old and new lifted disks and their common rim collar bound a sphere. Coning that sphere gives the disk-times-interval piece. The complement of the small disk uses its lifted product chart. This records the actual sheets on their common annulus.

For the ordered triple (a,t,z) perform a positive Hurwitz move on the first two values twice, using h(a,t)=(t,t⁻¹ a t). The endpoint triple is

    (a', t', z) = (t⁻¹ a t, (a')⁻¹ t a', z).

This middle cobordism is a product of the covering surface: transport the disk and its branch values along the fixed braid isotopy and transport its cover. The braid fixes the outer boundary pointwise and we choose the lift with the corresponding product sheet registration. If b'=(a')⁻¹s=t'z is full then |t'|+|z|=q−1, since t' is conjugate to t. The last two values can now be fused in a lifted disk by the reverse construction. This yields a true product between the two *specified* rows, with the outer boundary fixed.

All three operations use O(q) tetrahedra in total. In the braid interval take a fixed triangulation of the three-point disk times interval with the braid arcs as edges. Its lift has q times the fixed number of open tetrahedra. Ordinary fixed subdivisions may be used at branch edges. The split and fusion pieces charge their actual lifted disk charts and intervening collars, also O(q). The q outside triangles per end extend by products on the registered boundary. There is no sheetwise interpolation between unrelated endpoint triangulations.

## The group of indexed rows

Let c advance by one on Z/q and choose s=c². Renumbering along s identifies it with the usual row successor. Let X={1,3,…,2m−1}, so X and c⁻¹X are disjoint and 0 is outside X. Regard every Y in Sym(X) as fixing the other sheets. Put

    w_Y = c⁻¹ Y c,       a_Y = Y⁻¹ c Y,       b_Y = w_Y c w_Y⁻¹.

The permutations Y and w_Y commute, by their disjoint supports. Since c w_Y c⁻¹=Y, one obtains

    (a_Y)⁻¹ s = Y⁻¹ w_Y c = w_Y c w_Y⁻¹ = b_Y.

Both factors are full cycles. The marked page therefore has genus m, the maximum possible. Its first permutation a_Y determines Y: if two values agree, their quotient centralizes c and fixes 0; such a rotation is the identity. Actual cyclic origins and orientations of the physical boundary cost only O(q) if they are subsequently forgotten.

Use the cyclic order on X induced by c. A noncrossing permutation has the elements of each cycle in forward order and the cycle blocks form a noncrossing partition. If t is such a permutation on X, it is also noncrossing in the cyclic order of b_Y on all sheets. Indeed b_Y is conjugate to c by w_Y, which fixes X pointwise, and all other points are singletons of t. Consequently

    |t| + |t⁻¹ b_Y| = q−1.

For a direct proof place the q elements of the full cycle on the rim of a disk. Join the k elements of each block by its k−1 edges along the forward polygonal path through those elements, perturbing rim edges slightly inwards. The paths form a planar forest; each of its sum(k−1) edges cuts the disk into one further region. On the regions the boundary successor followed by the backward block turn traces precisely t⁻¹ b_Y, one cycle per region. Thus c(t⁻¹ b_Y)=1+|t|. This argument also accounts for singleton blocks.

Apply the three-branch product to the current pair (a_Y,b_Y) with this t. The next first factor is a_(Yt), and the second is automatically the full cycle b_(Yt). This proves the asserted Cayley graph construction. There are Cat(m)=binom(2m,m)/(m+1) noncrossing partitions of an m-gon. Different choices at the same Y give different destination rows. Reversing these product meshes is also allowed.

## Reaching all factorially many states in logarithmically many layers

In an interval of m sites pair its two ends, its two next-to-ends, and so on. Any subset of these mirror transpositions is a noncrossing involution. The same holds for a union of such subsets in disjoint intervals. These switches suffice to route any specified permutation in at most 2 ceil(log₂ m)−1 layers. Here is the argument, including odd m.

Make input and output groups consisting of each mirror pair and, for odd m, the central singleton. Make a bipartite multigraph from the prescribed routing, one edge from its input group to its output group per item. All pair vertices have degree two. Colour each alternating cycle with two colours. For odd m there is also one path connecting the input and output singletons. It has odd length; colour both end edges with the colour for the larger half. The initial and final mirror switches at each pair can now place its two colours in their respective contiguous halves, the first of size ceil(m/2). Within each half the prescribed routing is a permutation again. Perform the two recursions in parallel, padding shorter sequences with identities. A pair needs at most one layer and a singleton none. The recurrence gives the stated bound. This proof uses only allowed noncrossing permutations of one fixed cyclically ordered set. The [finite verifier](verify_hurwitz_row_routing.py) checks the refactorizations through m=5 and every routing target through m=8, including odd widths.

Conversely a word of d forward layers has at most Cat(m)^d possible destinations, and even allowing reversed layers gives at most (2 Cat(m))^d. Reaching all m! destinations from one start requires d≥log(m!)/log(2 Cat(m))=Ω(log m). This lower estimate concerns the stated layer alphabet. It leaves open cheaper three-dimensional meshes for their composites.

## Consequence for sphere counting

Independent walks of length r in these maximum-genus pages give Cat(m)^r different indexed page lists from one start. Follow the walk and its reverse and close with a fixed sphere open-book monodromy at the initial page. The total is O(rq)+B(q) tetrahedra in S³, with the pages, binding and matching arcs present. A single marked starting binding sector and finite cell roles recover the walk up to boundary registration. This is a positive, exponential-branching family at maximum genus. One can also prescribe independent arbitrary Sym(X) states at chosen times, at a cost O(q log(m+1)) per such transition by the routing above.

For an unbounded logarithmic count per tetrahedron it would suffice to realize products from the fixed start to sufficiently many of the m! destinations below their logarithmic count, for example all of them at o(q log q) average cost. A separate O(q) chart for each noncrossing layer gives O(q log q). The remaining question is whether successive layers can share mesh, or use other registered products or fillings.

For a direct jump to an arbitrary Y the same braid creates two equal higher-genus defects. Their actual inclusions, intersection pairing and common O(q)-size compression system are computed in [the defect and cap calculation](hurwitz-genus-defects-and-complementary-homology-caps.md).
