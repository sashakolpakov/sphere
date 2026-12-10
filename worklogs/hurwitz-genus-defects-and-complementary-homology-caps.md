# Hurwitz genus defects and complementary homology caps

The positive three-branch transition in [the Cayley graph of matching pages](a-cayley-graph-of-maximum-genus-rows-with-linear-product-transitions.md) splits and fuses genuine disks. For an arbitrary permutation the corresponding pieces have positive genus. Their equal genera do **not** make them the ends of a common embedded product in the lifted braid cylinder. This note proves a stronger, useful distinction: their homology images are disjoint, but their cross-intersection form is exactly the original defect's symplectic form. Complementary meridian caps therefore give an integral homology product. An actual geometric duality condition would upgrade this to a registered product; that condition and its cost remain open.

## Conventions and the smaller defect

Compose permutations right to left. Let c be a d-cycle, with d odd, and let X be a set of m sheets with

    X ∩ c⁻¹X = ∅.

Let Y fix the complement of X, and put

    Z = Y⁻¹c,       W = c⁻¹Yc.

Then YZ=c and [Y,W]=1. The positive Hurwitz convention is

    h(a,b) = (b,b⁻¹ab).

Its square changes the first two branch values of (c,Y,Z) into

    (Y⁻¹cY, W, Z).

The last two branch permutations are simultaneously conjugate to their initial values:

    (W,Z) = Z⁻¹(Y,Z)Z.

Take the actual degree-d cover of a disk with these three branch values, and identify the fibres of the lifted pure-braid cylinder by its product transport. Call the initial fibre S. Its boundary monodromy is cYZ=c², so it has one boundary component. Let H₀ be the preimage of the small disk containing the second and third branch values. Let H₁ be the transported preimage of the analogous disk at the other end. Both are connected one-boundary subsurfaces, because their boundary permutations are full cycles. Simultaneous conjugacy supplies an orientation-preserving identification of their abstract covering surfaces, including the sheet registration.

Write y=Y|X, and let c_X be the cyclic successor on X induced by c. Every cycle of Z meets X. Its first return to X is y⁻¹c_X: the intervening sheets are fixed by Y and simply carry the next point of X to its y⁻¹-image. Consequently

    c(Y) = d−m+c(y),       c(Z) = c(y⁻¹c_X).

The common genus is therefore

    h = [d+1−c(Y)−c(Z)]/2
      = [m+1−c(y)−c(y⁻¹c_X)]/2.

The last cycle count is that of the PRODUCT y⁻¹c_X. In particular this is the ordinary ribbon genus of y on its m active sites, not the maximum genus of the whole d-sheet row. The full three-branch fibre has genus

    G = (d−1)/2 + h.

For m=0 the defect is a disk and there is no positive-genus issue. Below take m≥1.

## The actual graph spine and the two inclusions

Retract S to the usual lifted branch-star graph Γ. Its vertices are the d sheet vertices and one centre for every cycle of each branch permutation c,Y,Z. Each sheet i has one edge to its c-centre, one to its Y-centre and one to its Z-centre. Orient these edges from sheets to centres and call their coefficients A_i,B_i,C_i. This is a graph spine, so a nonzero cycle chain is a nonzero homology class: there are no two-dimensional boundaries to quotient out.

For its ribbon structure use the order (a,z,b) at every sheet, and the FORWARD permutation order at each branch centre. Reversing all surface orientations reverses every intersection sign below and changes none of the conclusions.

A bottom defect cycle has coefficients

    (A,B,C) = (0,f,−f),

where f vanishes off X and has sum zero on every Y-cycle and on every Z-cycle. Conversely these conditions describe all of H₁(H₀;Z). The singleton Y-centres outside X force the support statement.

Under the Hurwitz square, the new second meridian is

    b′ = (ab)⁻¹ b (ab).

For a sheet i in c⁻¹X, Y fixes i. Its pulled-back second spoke therefore runs from i through the c-centre to ci, and then to the Y-centre of ci. A top defect cycle has the chain

    (A,B,C) = (g−c_*g, c_*g, −g),
    (c_*g)_x = g_(c⁻¹x),

where g is supported on c⁻¹X. Here the minus c_*g is the reverse half of the route through the c-centre. The initial Y step is a backtracking spike at a singleton and cancels.

Under the stated simultaneous conjugacy, a bottom cycle f′ corresponds to

    g_i = f′_(Zi),
    k_x := (c_*g)_x = f′_(Y⁻¹x).

All formulas concern actual edges of Γ, rather than only names of branch cycles.

Since X and c⁻¹X are disjoint, g−c_*g is nonzero whenever g is nonzero. Thus, inside H₁(S;Z),

    V₀ ∩ V₁ = 0,
    V_i = image[H₁(H_i;Z) → H₁(S;Z)].

For h>0 there is no embedded H×I in the lifted product cylinder whose prescribed horizontal ends are H₀ and H₁. Such a product would homotope its two end inclusions, making their homology images equal under the cylinder's canonical identification. This obstruction applies to these prescribed defects; it does not prohibit a different filling or a surgery that changes the cylinder.

## Exact cross-intersection form

For a cyclically ordered list and two zero-sum outgoing flows u,v, let

    Ω(u,v) = Σ_(i<j) (u_i v_j−v_i u_j).

One half of the sum of these local quantities at the vertices of an oriented ribbon graph is its intersection form. The zero-sum condition makes the starting point in each cyclic order immaterial. Write Ω_Y and Ω_Z for the sums at the forward Y- and Z-centres. For two bottom cycles,

    2⟨f,f′⟩_(H₀) = Ω_Y(f,f′)+Ω_Z(f,f′).

The sheet terms vanish. For the bottom f and the top cycle corresponding to f′, the local terms can be evaluated explicitly, using k_x=f′_(Y⁻¹x):

    sheet vertices:  − Σ_x f_x k_x,
    Y-centres:        Ω_Y(f,f′) + Σ_x f_x f′_x + Σ_x f_x k_x,
    Z-centres:        Ω_Z(f,f′) − Σ_x f_x f′_x.

These are TWICE the corresponding intersection contributions. For the Y identity, shifting the second flow back by one position in each forward Y-cycle gives

    Ω_Y(f,k) = Ω_Y(f,f′) + Σ_x f_x f′_x + Σ_x f_x k_x.

The zero sums of f and f′ on every Y-cycle are used here. For the Z identity, in forward Z-order the top-supported site Z⁻¹x is immediately before x; all other intervening flow coefficients vanish. Its coefficient is f′_x. This gives the displayed diagonal correction with the negative sign.

The two diagonal corrections and the sheet contribution cancel. Therefore

    ⟨i₀(f), i₁(f′)⟩_S = ⟨f,f′⟩_(H₀).

Each individual inclusion is orientation preserving, so its own form is also the defect form. If J denotes a symplectic matrix for H₀, the restricted form on V₀⊕V₁ is

    [ J  J ]
    [ J  J ].

In particular its radical consists of the differences i₀(v)−i₁(v). Those differences are nonzero in H₁(S) for v≠0; being isotropic is not a disk-bounding certificate in S×I. Since the cross form is nondegenerate, the two full positive-genus defect surfaces also cannot be made disjoint in S by isotopy.

The independent audit by the words agent uses this same forward-centre / (a,z,b)-sheet convention. Its exact ribbon computation checks the cross form and the top form, in addition to the all-size calculation above. Using forward centres with the opposite sheet order produces the wrong ribbon surface and a spurious diagonal term.

## Complementary caps give an integral homology product

Choose a geometric symplectic basis α₁,…,α_h,β₁,…,β_h on the abstract one-boundary defect. Thus each family is disjoint, and its classes form complementary primitive Lagrangians. On the bottom attach a genus-h handlebody whose meridians are α₁,…,α_h, replacing H₀ by a disk. On the top attach one whose meridians are the transported β′₁,…,β′_h, replacing H₁ by a disk. The remaining horizontal boundary pages F₀,F₁ both have genus G−h; their one boundary is joined by the old outer annulus. Let the resulting compact oriented three-manifold be W_cap.

Equivalently, attach these 2h two-handles to S×I and fill the resulting local spherical boundary pieces. This is an existence statement for the caps with their supplied meridian systems, not a claim that those systems have short charts.

Put L=H₁(S;Z), L₀=span{[α_i]} and L₁=span{[β′_i]}. The cross-form theorem gives

    ⟨α_i,β′_j⟩ = δ_ij.

Thus L₀⊕L₁ is a primitive unimodular symplectic sublattice. The attaching map on the 2h relative two-handle generators is injective, and

    H₂(W_cap;Z)=0,
    H₁(W_cap;Z)=L/(L₀+L₁),

which is free of rank 2G−2h.

The image of H₁(F_i;Z) before taking this quotient is V_i^⊥. The cross form and the internal forms show, integrally,

    L = V₀^⊥ ⊕ (L₀+L₁)
      = V₁^⊥ ⊕ (L₀+L₁).

For example, pairing a vector in L₀+L₁ with the bottom α's first reads all β′ coefficients; pairing with the bottom β's then reads all α coefficients. The unit coefficients also give an integral projection for every vector of L. The top calculation is identical. Consequently BOTH inclusions

    H_*(F_i;Z) → H_*(W_cap;Z)

are isomorphisms in all degrees. The complementary caps always produce an integral homology product.

This does not establish a fundamental-group surjection from either page, a product pair, or an S³ closure. Those are stronger properties than homology. In particular the [shared-cap product recognition theorem](normal-generation-chains-share-one-cap-but-are-products.md) cannot be invoked from this conclusion alone.

## The concrete geometric condition that would suffice

After attaching just the bottom handlebody, the result is the standard compression body obtained from F₀×I by adding h one-handles. On its S boundary the co-core boundaries are the bottom curves α_i. If the top meridians can be chosen and isotoped on the ACTUAL S so that

    |α_i ∩ β′_j| = δ_ij

as geometric intersection counts, their two-handles cancel those h one-handles simultaneously. The remaining manifold is a product F₀×I, with whatever registered endpoint map the supplied charts induce. This is the usual explicit one-/two-handle cancellation criterion, not merely an invertible algebraic intersection matrix.

The cross-form theorem supplies the necessary algebraic matrix for every Y, but it does not remove pairs of extra geometric intersections. A useful positive continuation is therefore an actual choice of dual meridian curves, with paid collars and controlled simultaneous mesh. Even a proof of the abstract product would leave its registered triangulation cost to be established. No such all-permutation geometric simplification is asserted here.

## A common short compression system on the other side of both defects

For d=2m+1 with m isolated sites there are m explicitly paired meridian disks available after adding a compression body. This supplies a common *geometric* compression at O(d) cost. It acts on the genus-m complements of the defects.

For j in X put x=Yj and i=c⁻¹x. In the initial ribbon spine use the closed walk

    j → Z-centre → i → c-centre → x → Y-centre → j.

The three turns lie between consecutive spokes: Zi=j, ci=x, and Yj=x. If x=j, erase the doubled leaf at the fixed Y-centre. In particular every walk has length at most six. Realize the m walks simultaneously in thin ribbon sectors. At the c-centre their consecutive pairs are disjoint since X is isolated. At the Z-centres the turns are disjoint adjacent sectors. At a Y-centre the sectors run successively round its boundary. For a nonfixed j, the two passages through the spoke at j use its opposite banks: the sheet corners are (a,b) and (b,z), and the corresponding corners at the centre are the two neighbours of j in its Y-cycle. Their order reverses along the spoke as required for disjoint parallel lanes in an oriented band. This includes a two-cycle, where the two different sectors have the same endpoint names.

The curves are independent in integral homology. Each has a c-spoke at i used by no other curve. They form a disjoint system with connected complement. Indeed, a disconnected cut surface would give a nonempty signed boundary relation among the curves by taking a proper collection of components on one side of a cut. Choose the collection away from the external boundary. Thickening the walks and placing the lanes uses O(d) cells in total.

Each curve can be placed in the row complement of H₀. The Y,Z path from i through j to x follows one interval along the outside boundary of the covered Y,Z disk, since YZ sends i to x. It closes through the c-disk, whose successor also sends i to x. Push the first part onto the exterior bank. At the other end the corresponding two successors are a'=Y⁻¹cY and WZ, both sending i to j. Use their outside meridian between i and j. Under the actual braid transport its a' segment first makes a trivial Y-excursion at i, then goes via the c-centre to x and back through the Y-centre to j. Its second segment uses Z between i and j, since W fixes j. The resulting closed curve is precisely the displayed one, with orientation chosen accordingly. Each end system is disjoint and the corresponding essential simple curves have the same free homotopy classes in the common fibre. The simultaneous isotopy class of the multicurve therefore agrees; at either end the disjoint lane placement above supplies the registered representatives.

Attach two-handles along this multicurve to compress the fibre. This can be done directly on its O(d) ribbon chart: the disjoint annular attaching strips have linear total size, with two disk caps per annulus. The resulting connected surface has genus h and one original boundary circle. In either end description the defect itself is untouched. Its complement, which before compression had genus m and two boundary components, becomes an annulus. Keeping the 2m disk feet in the chart records exactly where to restore the handles. The [independent finite ribbon check](verify_hurwitz_defect_intersection.py) checks the rotations, opposite lanes, top pullback and cross form for every permutation on up to six isolated sites.

In the surface cut open along the meridians the two charts still carry their actual paired feet. Capping and forgetting the feet would leave two boundary-parallel curves in a genus-h page. Transporting the feet while identifying these two descriptions is an additional geometric operation; the homology obstruction above rules out simply deleting a common defect in the original product. This distinguishes the verified linear compression cost from the outstanding restoration cost.
