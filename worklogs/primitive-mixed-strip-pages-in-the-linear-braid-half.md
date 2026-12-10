# Primitive mixed-strip pages in the linear braid half

The [linear A-half of a shortest transposition product](a-disk-wall-and-one-linear-handlebody-for-transposition-words.md) has another actual product structure. One obtains a primitive page by keeping all but one active exterior strip and one inactive reference strip. The supplied A-half then gives a linear-size product on that page, without constructing a straightening homeomorphism. Its page type and registered ribbon chart can vary with the permutation. This does not yet give independent factorial choices on a fixed page.

## The actual strip words form a tree

Use the isolated-support notation: c is a q-cycle, X has m sites, X∩c⁻¹X is empty, and Y is a full m-cycle on X. Put r=m−1. The A-half is a genus-r handlebody with its O(q+r) relative mesh, two full end disks, and the q exterior A-strips t_i—b_i.

The r cheap co-cores are the active double lifts of the disjoint outer bridge disks. Each has two outer traces, on two X-indexed strips, and the two oriented intersection signs are opposite. No inactive strip meets any co-core. The graph on X whose edges are these strip pairs is a tree. Equivalently choose the corresponding branch cuts towards the same outer side of the disk wall: the m sheet disks are joined by the r edges of a minimal transposition factorization of one m-cycle. Prefix conjugations may change the named tree, but not its tree property.

Choose one inactive exterior strip e as reference. Join its ends to all other strip ends inside the two end disks; these basing paths miss the co-cores. Let w_x be the resulting bottom-to-top strip word closed through e, in the free basis a_1,…,a_r dual to the co-cores. Each w_x reads the co-core crossings in their actual temporal order. For every tree edge its letter occurs exactly once in each endpoint word, with opposite signs, and nowhere else. Inactive strip words are one.

Fix a root x₀ of the tree. The words

    {w_x : x∈X\{x₀}}

are a free basis. To prove this, remove a nonroot leaf. Its word contains only its incident edge letter, with exponent ±1. It therefore solves for that letter. Substitute in the neighbouring word and continue on the smaller rooted tree. This expresses every old generator in the displayed words, so the map between the two rank-r free groups is surjective and hence an isomorphism. This proof allows arbitrary orders of the incident letters at each vertex; it does not assume that the transposition history is planar in the original station order.

## A primitive boundary page and its complementary page

Let P be a small regular neighbourhood in ∂A of the two end disks and the following m strips:

    X\{x₀}, together with the one inactive strip e.

Use collars so P is a surface subcomplex and its complement Q has the same boundary curves. All these refinements cost O(q). The surface P is connected and has Euler characteristic 2−m. Its two-disk/m-band spine has free rank r. The preceding rooted-tree calculation proves that

    π₁(P) → π₁(A)

is an isomorphism. In particular P need not be planar. Write its genus as h and its number of boundary components as b; then 2h+b−1=r.

For completeness, the product recognition applies with these possibly multiple boundary components. First Q is connected. A disconnected component would give a zero homology sum on a proper nonempty subset of the common boundary curves. Such a sum is nonzero in H₁(P), contrary to its injection into H₁(A). Components without boundary cannot occur because ∂A is connected. Euler characteristic then gives Q the same genus h and b boundary curves.

Both page maps are integral H₁ isomorphisms. Here is a convenient argument for Q. In the unimodular symplectic lattice H₁(∂A), let L be the meridian kernel of the map to H₁(A). It is Lagrangian. The P-isomorphism gives an integral direct sum

    H₁(∂A) = H₁(P) ⊕ L.

The image of H₁(Q) is H₁(P)^⊥. The cross-pairing of H₁(P) with L is unimodular: in this direct-sum basis the full intersection matrix has lower-right block zero, so its determinant is the square of the determinant of that cross-pairing. Solving the orthogonality equations therefore shows that H₁(Q) also projects isomorphically to H₁(A).

There is no compression disk for Q. Its boundary would be homologically zero in Q, hence cut off a positive-genus subsurface containing none of the original cuffs. The disk separates A because H₂(A)=0. The cut-off side has positive-genus boundary and nontrivial fundamental group. Van Kampen makes it a nontrivial free factor of π₁(A), whereas all of P lies on the other side. This contradicts the surjection from π₁(P). The Loop Theorem gives incompressibility of Q.

Retract A to P up to homotopy, fixing P. Such a map exists because P is a K(π,1) and its inclusion is a π₁-isomorphism. Its restriction to Q fixes the common cuffs and has relative degree ±1. Lifting to its image cover proves that it is π₁-surjective; equal free ranks make it an isomorphism. A boundary-relative surface homeomorphism represents that homotopy class. Since the handlebody is aspherical, the corresponding proper arcs on P and Q are homotopic across A with their ends fixed. The same [Waldhausen parallel-surface argument](normal-generation-chains-share-one-cap-but-are-products.md) therefore identifies the boundary pair with P×I, after absorbing the usual half-collars of its cuffs. The disk case is a ball and the annular case is included.

Thus the existing O(q) A mesh is an actual product on these new horizontal pages, retaining its original wall, strip and station record. This is a topological product certificate for the already supplied mesh; no assertion of a short product-coordinate straightening is needed.

The positive statement extends to an arbitrary Y on X. Its co-core endpoint graph is a forest, with one tree per cycle of Y. Omit one root in each tree and retain every other active strip, together with one inactive reference. There are ℓ+1 retained strips, where ℓ=m−c(Y|X). Leaf elimination gives a free basis of the genus-ℓ A-half, and the same product recognition applies. The full-cycle assumption below is used for the particularly simple index and planar-count statements.

## Why the two obvious unmixed pages fail

The page made from inactive strips misses every co-core and maps trivially on π₁. When it has positive rank it is not a primitive page.

The page made from all m X-strips also fails to be primitive. With strips oriented from bottom to top, their word abelianizations form the signed incidence matrix of the tree. Loops in the two-disk/m-band page have strip coefficients summing to zero. Restricting a tree incidence matrix to this augmentation lattice has determinant ±m. To see the index, the incidence map on Z^m has kernel generated by the all-one vector; its quotient is Z^r, and the augmentation lattice has index m in that quotient. Hence the all-X page has H₁ image of index m. For m=2 it is the winding-two annulus, not the primitive annulus.

The inactive reference strip removes precisely this index obstruction: its word is one, so the selected nonroot X words themselves, rather than their pairwise differences, are the page generators.

## Fixed planar choices are too small for the factorial target

Fix the omitted x₀ and the inactive reference e. A two-disk/m-band orientable surface is planar exactly when its two cyclic band orders agree after reversing the end orientation. Initially the selected order is the c-order on

    S=(X\{x₀})∪{e}.

Finally it is the a_Y-order on S, where a_Y=Y⁻¹cY. Since Y fixes e, this is Y⁻¹ applied to the c-order on

    Y(S)=(X\{Yx₀})∪{e}.

The distinguished e fixes the cyclic starting position. Once Yx₀ is chosen, equality of these two orders forces the images of all other m−1 selected X labels in order. There are therefore at most m choices of Y for which this fixed mixed-strip page is planar, even before requiring Y itself to be a full cycle. Allowing all omitted roots and all inactive reference strips gives at most m²(q−m) choices by this particular planar recipe, up to a harmless global orientation convention.

Positive-genus mixed pages are not excluded. They give the genuine linear product certificate above for every full cycle Y. What remains is to compose many such products with compatible page charts, or retain a small fixed page record while the source remains recoverable elsewhere. The variable ribbon chart and the wall-slot attachments are part of that registration; their omission would discard precisely the data being counted. No superexponential sphere count is asserted here.
