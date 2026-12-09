# Recursive plane-map blocks give a larger native sphere constant

The two-noncrossing-bank construction admits arbitrary plane-map blocks at its B and C slots, followed by a decodable recursion. For uncoloured generalized sphere triangulations this proves

    liminf_N S_N^(1/N) >= 4.37299474883673... .

This improves an exponential constant only. The particular recursive class still has a positive generating-function radius and does not prove superexponential growth.

## Splicing and the one-level inverse

Normalize the identity matching in a native oriented table (I,A,B,C). For two disjoint sphere tables, cross-splice B(x)=y and B(r)=t into B(x)=t, B(r)=y, leaving all other edges unchanged. This is the usual edge connected sum: the colour-B face is an embedded triangle with three distinct vertex colours. Remove a small regular ball neighbourhood of that disk in each manifold and identify the two boundary spheres. Suppressing the product collars gives the displayed crossed identifications. The result is the connected sum, hence a sphere, with additive sheet count and no auxiliary tetrahedra. The C operation is identical.

A table with A=I is a sphere if its B,C map is connected and planar. Two three-colour residues are that planar map; the other two consist of the elementary spheres around the B and C cycles. In the dual spine the mixed disks are the planar map's faces and kill its graph fundamental group. Thus the resulting closed manifold is simply connected and is S3.

Start with A one full s-cycle, s>=2, and B,C independently noncrossing. Splice an A-fixed plane-map block into each chosen B or C slot, or leave that slot empty. The old sheets are exactly the nontrivial A-cycle. Delete them from the normalized permutation graph. Every inserted block remains connected: its one deleted root arrow lies on a permutation cycle, so deleting it cannot disconnect the underlying undirected graph. A singleton loop also causes no problem. This includes plane maps with cutvertices.

Each resulting component has exactly two boundary arrows, both of the slot colour. These recover the slot, the missing root arrow r->t and the rooted block. First returns of B,C to the old A-cycle recover the original noncrossing permutations. No 2-connectedness or separate block mark is needed.

For rooted connected plane bipartite maps with m edges the exact count is

    c_m = 3*2^(m-1)*(2m)! / (m!*(m+2)!),    m>=1.

The root edge fixes its bipartition convention. These are precisely the rooted A-fixed native blocks. The first counts are 1,3,12,56,288. Put M(x)=1+sum c_m x^m, with the empty option represented by 1. Then

    M(x) = [8x^2+12x-1+(1-8x)^(3/2)]/(32x^2).

Equivalently, for t=sqrt(1-8x), M=(t^2+10t+5)/(4(1+t)^2). The counting formula is [Walsh's formula (4)](https://www.info2.uqam.ca/~walsh_t/papers/Biased_survey.pdf#page=2).

The one-level uncoloured count is at least

    (1/48) sum_{s=2}^m [Cat(s)^2/s] [x^(m-s)] M(x)^(2s).

The 48 accounts for propagated tetrahedron colours and shore; s accounts for rotations of the old A-cycle. Its radius rho solves 16rho M(rho)^2=1, giving

    rho = 0.05492943607357871...,
    rho^(-1/2) = 4.266752285529356... .

## All 2s slots remain available in the recursion

Root every sphere block at a black sheet. When it is inserted at a slot of colour c, cut its outgoing c-edge. This edge need not stay within the block's principal A-cycle; it may already run into a descendant. Deleting any single c-edge leaves the block connected, because the edge lies on an I/c bicolour cycle. After restoring it, the root black sheet is still on the block's principal A-cycle.

Use these two disjoint cases:

* A leaf is any nonempty rooted A-fixed plane-map block.
* An internal block has a two-bank core with s>=2, rooted at sheet 0 on its A-cycle. Independently fill each of its 2s B,C slots by either nothing or a recursively constructed rooted block, inserted using that slot's colour.

Only finite construction trees are used. All outputs are native spheres by the splice lemma. There is NO reserved root slot; rooting a black sheet suffices.

The inverse is unique. If the supplied root sheet is A-fixed, the object is a leaf, and every sheet is A-fixed. Otherwise its A-cycle is the principal core. Remove that cycle. The nonempty components are exactly the children with their cut root edges omitted; each is connected and has precisely one outgoing and one incoming boundary arrow of one colour. Their ends restore that child's root edge, and its black source gives its root. Recurse. First returns to the principal cycle recover its B,C core. Equal parent and child cycle lengths cause no ambiguity. In particular the decoder never chooses a largest A-cycle.

With the root fixing the cyclic naming, a size-s internal core has exactly Cat(s)^2 choices. Consequently the generating series F for nonempty rooted blocks satisfies the exact equation

    F(x) = M(x)-1 + H(x(1+F(x))^2),
    H(z) = sum_{s>=2} Cat(s)^2 z^s.                      (1)

These are counts of actual rooted coloured tables, not counts of construction histories. Forgetting the colours, shore and black root loses at most 48m possibilities at m sheets.

## The radius calculation

Set W=1+F. Equation (1) becomes

    W = M(x) + H(xW^2).                                 (2)

The radius of H is 1/16, and

    H(1/16) = 16/pi - 81/16 = 0.03045817894065106... .

One direct evaluation uses

    Cat(s)/4^s = (4/pi) integral_0^(pi/2) sin(theta)^2 cos(theta)^(2s) dtheta.

Insert this into one factor of sum Cat(s)^2/16^s and sum the other factor by the Catalan generating function. The result is (8/pi) integral sin(theta)^2/(1+sin(theta)) dtheta =16/pi-4. Removing the s=0 and s=1 terms gives the displayed value of H.

No recursive branch singularity occurs earlier. The derivative of the right side of (1) with respect to F is

    (2/W) sum_{s>=2} s Cat(s)^2 z^s,   z=xW^2.

For z<=1/16 and W>=1, the elementary induction bound Cat(s)<=4^s/(s+1)^(3/2) gives an upper bound

    2 sum_{s>=2} s/(s+1)^3
      <= 2 sum_{s>=2} 1/(s+1)^2
      = 2(pi^2/6-5/4) < 0.79.

The positive branch is therefore regular until xW^2=1/16. This occurs before x=1/16 and hence before the map singularity 1/8. Its radius rho is characterized by

    W = M(1/(16W^2)) + 16/pi-81/16,
    rho = 1/(16W^2).

The left side increases with W and the M term decreases, so the root W>1 is unique. Numerically

    W = 1.0932486872091847...,
    rho = 0.05229282308528015...,
    rho^(-1/2) = 4W = 4.372994748836739... .

The singularity of H cannot disappear: if F were analytic through rho, then z=x(1+F)^2 would be analytic there with positive derivative, and (2) would analytically continue H through its positive singularity. Positivity and the derivative bound give analyticity below rho. Thus rho is the actual radius.

Coefficient growth has a limit. A fixed s=2 core with two designated filled slots and its other slots empty injectively joins an ordered pair of blocks of sizes a,b into size a+b+2. Hence f_(a+b+2)>=f_a f_b. There is a plane-map leaf at every positive size. Repeated joins of a fixed-size block, followed by one bounded-size filler leaf, prove the shifted supermultiplicative limit lim f_m^(1/m)=rho^(-1). The polynomial 48m inverse loss gives the asserted even-size sphere rate. The [single stellar insertion with polynomial inverse](audit-of-two-planar-banks-and-an-intrinsic-melon-enrichment.md#the-lower-bound-at-odd-sizes) gives the same liminf at odd sizes.

## Arbitrary finite block libraries

Any fixed finite library of rooted native sphere blocks can decorate a sufficiently long A-cycle: choose its length greater than every A-cycle in the library. The old cycle is intrinsically unique, and the same component decoder works using A,B,C inside each block. If L(x) includes the empty option, the one-level radius satisfies 16xL(x)^2=1. Excluding finitely many short core lengths does not change this radius. This does not presume that an arbitrary library has a known exponential or superexponential supply.

The recursive construction above removes that length restriction by a root-defined principal A-cycle and disjoint leaf/internal cases. Its own equation has the positive radius just computed. More elaborate libraries may improve the constant, but a recursive use requires a similarly faithful decomposition; names assigned to the same rooted component do not create new tables.

## Audit history

Words checked the one-level cutvertex case and the arbitrary-library decoder. Routing identified and independently checked the improvement allowing all 2s slots: a child root edge can enter a descendant, because deleting that one edge leaves the full child connected and its restored black root still identifies the principal A-cycle. This removes the unnecessary reserved-root-slot restriction. Root requested this combined version with planar-map leaves.
