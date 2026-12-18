# One auxiliary generator for shifted cross-visit returns

Retain the [three-involution mother](adding-corner-returns-in-the-modular-schreier-action.md) M=C₂*C₂*C₂ with involutions e,t,rt. Use the [two-phase action on k matched sextuples](ports-in-the-colour-kernel-of-a-phased-sextuple.md) and put j=π(i). For every cyclic shift Tˢ of the numerical k-clock there is a new transitive action with 6k extra darts, two new paired r-orbits, and one new generator Z after the r and er returns. Its exact group is Q * ⟨Z⟩ modulo one further relator per cycle of σ=Tˢπ (function notation):

    (U_i Z)(U_{σ i} Z) ⋯ (U_{σ^(l−1)i} Z),
    U_i = Y_(e_barDᵢ) Y_(M_barCⱼ),     l = cycle length of i.

Here Q is the old filled group, with all its original relations retained. The shift may depend on k or on π.

## Construction on the cosets

In the graph on b=re orbits with labelled edge reversal rt, take the two successive oriented edges

    (e_barDᵢ,1,+),   (M_barCⱼ,2,+).

These form a path from the long type-1 orbit H₁ to the long type-2 orbit H₂. The first left corner is at the pivot visit i on the exterior u-orbit. Its shifted right corner lies at h(e_barDᵢ)=M_Cⱼ, of type 2. The x-orbit on M_Cⱼ and M_barCⱼ is the same two-cycle, giving the second left corner. Its unshifted right corner lies at h(M_barCⱼ)=e_Bⱼ, on the packed visit j of the long x-orbit. The caps affect a different x-orbit. The intermediate vertex is private and the paths have distinct edges.

Put one new dart in each corner traversed by a path, including both ends of each used edge. Pair these 4k new darts under t as required by reversal of the old rotations. At each private intermediate b-vertex connect the two slots there by e. Make a new r-orbit of k darts at H₁ and another at H₂. Join their darts by e-spokes to the starts and ends, respectively. At each new r-orbit take the reverse of the order of the selected corners around its host b-orbit. This subdivides the old face into k faces by the spokes: the successor at the centre sends the later endpoint of each complementary interval back to the earlier one. For k=1 the single spoke is a pendant edge. All old darts retain their old e,t images. Connectivity and the Euler equality c(e)+c(r)+c(re)=number of darts+2 follow.

The starts at H₁ occur backwards in pivot indices since its left successor is u⁻¹. The ends at H₂ occur forwards in packed indices since the left successor there is x⁻¹ and x³ runs over Dᵢ,B_(i−1),D_(i−1) on exterior darts. The right corner at e_Bⱼ follows the left at that same site via the identity matching. These opposite orders let t send the terminal star dart at packed index j to the initial star dart at pivot index Tˢj. The inverse sends it back and trt=r⁻¹ holds. Orient Z from the terminal star to the initial star.

The old te-orbits still occur. From an added start, te first reads the two letters of its path on successive steps. Its second e-step lands at the terminal star. The next t-step reads Z and its e-step returns to the initial port of the path with index Tˢπ(i). The opposite readings give the inverse cycles. These account for all 6k new darts. Marking original darts recovers the old registration.

## A factorial family and the rank actually removed

For even k choose σ to be any perfect matching τ and set π=T⁻ˢτ. There are (k−1)!! named choices. The new words are exactly

    U_i Z U_(τ i) Z = 1

once for each pair. They transport U_(τ i) to Z⁻¹U_i⁻¹Z⁻¹. These equations act on the previously surviving visit differences for arbitrary intersecting matchings.

To compute their rank, assign to packet i the visit potentials 0 at its pivot and λᵢ at its packed part, and assign each old Y the potential at its registered right site minus the potential at its left site. Then U_i has value λᵢ. Indeed h takes e_barDᵢ to M_Cⱼ in the packed part and takes M_barCⱼ to e_Bⱼ inside that part. For these fixed two positive phases the original te relators vanish for arbitrary independent λᵢ. One proof uses the [two exceptional native edges per owner](ports-in-the-colour-kernel-of-a-phased-sextuple.md#same-visit-comparisons-leave-a-chord-obstruction-for-every-phase). Cutting the original returns at those edges leaves the same two-port transition in every packet. Between exceptional edges all p- and h-steps stay inside the owner, and every other x-step uses the fixed local roles. The transition is therefore the one of the single packet. In that packet the original short rows leave generators A,B,C with visits λ,λ,−λ and the only remaining word is (AC)²(BA⁻¹)²BC, of value zero. A switched one-chord tour would instead have two words of values λ and −λ. Thus this transition is straight. All old words vanish on the independent λᵢ by the tour rule.

With z the value assigned to Z, the added rows on these characters are λᵢ+λ_(τ i)+2z=0, one per pair. The k/2 rows are independent on k+1 parameters. The resulting space of these particular characters has dimension k/2+1, down from k on the old table (a net drop k/2−1). In fact the group maps onto ℤ^(k/2+1): take one positive basis vector λᵢ in each pair and a separate basis vector z, then set λ_(τ i)=−λᵢ−2z. The words U_i on the chosen representatives and Z attain the entire basis. In general the dimension is k+1−c(Tˢπ), because different cycles use disjoint λ variables. This is a calculation on a specified quotient of the abelianization. The full nonabelian presentation is the one given above; these inputs still have surviving infinite characters. [Check of the extended permutations and signed returns](verify_cross_visit_star_returns.py)

## Reversing matched cyclic orders without changing the old group

Before adding the stars, choose an independent sign on each of the k owners. Replace r by its inverse at every vertex of that owner's pivot and packed visits, leaving e,t fixed. This preserves every te word, every generator label and the Euler equality for the anchor.

Partition the native cubic anchor into its 2k physical visits, each a pivot pair or a packed quadruple together with its cap sites and all roles on both shores. The identity and p matchings stay within each visit. In the x matching the only passage from each visit to another is the edge at its first exterior site, leading to the preceding visit's last site in the cyclic exterior order. This follows from x(e_i)=L_(ρ⁻¹i) before the caps. The three cap exterior darts are internal to one packed visit, and the cap matchings and internal cusp changes remain there. Each visit is consequently incident with precisely two edges to other visits. Cut these two external edges, reverse every cyclic order on the visit, and rejoin the same ends. The two attachment ends lie on a common boundary in its planar embedding; reflection exchanges its two sides without changing any other rotation or edge. The planar pieces still join along the same cyclic chain.

The registered partner h sends a vertex only to a vertex of the same owner. Giving its two physical visits the same sign ensures that t still inverts the new rotation, including at the phase-shifted pairs. The generator attached to a pair depends only on the sets of its rotation orbits, and the relators read te. At a reflected visit the old corner indexed by d, the gap from d to dr, acquires index dr. This carries the old corner edge rt to the new one r⁻¹t there. Internally the face order reverses, and the exterior sides exchange which portion of the visit they traverse. One bit per vertex suffices to recover all old rotations even if the signs depend on the registration. These alternative rotations can be used before choosing the additional returns.
