# The star transition has a second product structure

For every full cycle on the isolated sites, the costly half of the [disk-wall construction](a-disk-wall-and-one-linear-handlebody-for-transposition-words.md) admits a product structure over a sphere with holes. The two new horizontal faces are specified subsurfaces of its actual boundary. The change of marking between these planar faces matters for the tetrahedron count. It can already be seen in the free group, where the meridian crossings have explicit words.

## Following the exterior strips

Use q=2m+1 sheets, n=m−1≥1, and write X_k=2k+1 and E_k=2k for 0≤k≤n. The spare sheet is 2m. Number the targets of a star word by a permutation p₁,…,pₙ of 1,…,n. Its jth transposition exchanges X₀ and X_(pⱼ). Their product is a full m-cycle, and the cycle recovers the target list by following the anchor orbit in reverse. This gives n! distinct targets.

The B half is a boundary-connected chain of n solid tori, one for each excursion. In each choose the horizontal meridian whose cycle of z=t b contains X₀. The before and after parts are joined by two middle disks, so this choice at each event gives a complete disk system. Orient crossings from the initial time towards the final time and call the resulting free generators a₁,…,aₙ. A rail is a path from bottom to top along an exterior strip, with its ends based using the initial and final disks. The spare rail misses every chosen meridian and identifies the two basepoints. Both banks of any one strip give the same based word.

Just before event j the second full cycle is b=w c w⁻¹, where w=c⁻¹Yc for the preceding prefix Y and c is the sheet shift. The chosen cycle of t b is the half-open interval from X₀ up to X_(pⱼ) in b order. Indeed t swaps the two incoming arrows of the b-cycle into these sites. In c order this interval contains X_k for k<pⱼ, and E_k for 1≤k≤pⱼ. Conjugation by w leaves the X sites fixed and sends E_k to E_(Yk), writing Y on site indices.

Write U_k and V_k for the words on X_k and E_k respectively. In products below the a letters occur in chronological order. Set

    L_j = product of a_i for i<j with p_i>p_j,
    R_j = product of a_i for i>j with p_i>p_j,     R_(n+1)=1.

Then the entire set of rail words is

    U_k       = product of a_i for p_i>k,
    U_(p_j)   = L_j R_j,           U_(p_j−1) = L_j a_j R_j,
    V_(p_j)   = L_j a_j R_(j+1),   V_0       = R_1.

For the even rail tagged pⱼ, the inverse prefix leaves its tag unchanged before and at event j. At the next event its preimage is 0, excluded from the interval on even sheets. At all subsequent events its preimage is p_(j+1). For tag 0 the preimage is p₁ after the first event. These observations also handle the terminal case using the empty suffix.

## An actual planar page inside the boundary

Take P to be the two end disks joined by just the m exterior strips indexed by X. Round their corners inside the boundary of B. The order of those strips at both end disks is the original cyclic order on X, since w fixes X. The disk orientations induced on the boundary of B are opposite at the two times. Thus P thickens a planar graph with two vertices and m parallel edges, and has m boundary circles.

The last odd rail U_n is empty. Using it to base loops in this graph, the inclusion of P in B takes a free basis to U₀,…,U_(n−1), up to the simultaneous choice of path convention. These n words form a basis of the full free group. In descending target order U_(pⱼ−1) is an old word on larger targets, followed by the new generator aⱼ, followed by another old word. Each such substitution is invertible while fixing the old generators. In particular P→B is a homotopy equivalence.

Let Q be the closure of the complementary boundary surface. If Q were disconnected, the oriented boundary of one component would give a relation among a nonempty proper subset of the cuffs of P in H₁(B;ℤ). Such a class is nonzero in H₁(P;ℤ), contradicting injectivity. Every component meets a cuff because ∂B is connected. Thus Q is connected, and Euler characteristic shows it is planar with m cuffs as well.

Here is a disk proof that these are product faces. Separate P and Q by thin annuli at their cuffs. Retract B up to homotopy onto P, taking the retraction to fix P and to project these annuli onto their P boundaries by homotopy extension. The resulting map Q→P takes every cuff homeomorphically to its corresponding cuff with consistent orientation. It has relative degree of absolute value one. The cover associated to its fundamental group image cannot be infinite, since an infinite connected cover has zero ordinary relative top homology. A finite covering degree divides one. This gives a surjection of free groups of the same finite rank, hence an isomorphism. By the classification of surface homotopy equivalences with prescribed peripheral maps, it is homotopic relative to the cuffs to a homeomorphism f:Q→P. For the annulus this also follows directly by its classification of winding numbers.

Choose disjoint arcs cutting P to a disk. Each arc, its f-preimage, and the two short annular connectors form a simple closed curve in ∂B. Its image under the retraction is null-homotopic, so it bounds a proper disk in B by Dehn's lemma. All these disks can be chosen disjoint by innermost-circle surgery since their boundary curves are disjoint. Compressing the boundary along them gives the doubled cut disk, a sphere. Cutting the handlebody therefore gives a ball. Matching this ball to the corresponding cut ball of P×I, with identical disk banks, proves the claimed product with the specified horizontal faces and vertical cuff annuli.

This supplies a genuine complete disk system meeting P in any chosen planar cutting arcs. The lengths of the partner arcs on Q relative to its wall and outer-strip marking have to be paid in a registered mesh. Product recognition alone supplies no estimate for those lengths.

## Peripheral generators and the surviving rank intervals

In the X-strip graph use the consecutive-cuff generators

    b_k = U_k⁻¹ U_(k−1)     for 1≤k≤n.

Here b_k denotes a free generator, distinct from the sheet permutation b above. Changing from U₀,…,U_(n−1) to these generators is invertible since U_n=1. The based cuff loops run along adjacent odd strips with connectors in the two end disks. Directly,

    b_(p_j) = R_j⁻¹ a_j R_j.

In this new basis the suffix R_j is the product of b_(p_i) for i>j and p_i>p_j, in **decreasing target order**. To see this, insert the eligible letters one at a time in decreasing target order, maintaining their word in chronological a-order. Inserting a_i changes M R_i to M a_i R_i, because all greater targets later than i have already been inserted and i>j. This multiplies the old word on the right by b_(p_i). Starting with the empty word gives the identity.

The discrepancy between the two nearby exterior strips has word U_(p_j−1)⁻¹ V_(p_j)=R_j⁻¹R_(j+1). The two terms are prefix-comparable in decreasing target order. All still-unvisited targets greater than both pⱼ and p_(j+1) occur as their identical prefix. The remaining letters lie between the two successive targets. Equivalently, let h_j count the later targets larger than pⱼ and set h_(n+1)=0. The exact reduced length of this discrepancy in the cuff basis is |h_j−h_(j+1)|. This is a group calculation on paths based through the end disks. The two indexed strips are different, so the cancellations do not by themselves specify short arcs on Q.

The digits h_j independently range from 0 to n−j in the sense that every admissible digit sequence corresponds to exactly one permutation. At step j choose the remaining target having precisely h_j larger remaining targets. In particular, one can recover the target order just from the signed successive differences of the suffix lengths and the terminal zero. This explains exactly which order information survives the change of generators.

The [finite verifier](verify_star_handlebody_rails.py) follows the actual cycle of t b through the anchor, independently reconstructs every odd, even and spare rail, freely reduces words, and compares the two end-disk cuff orders. It checks all 5,913 star orders for 1≤n≤7. The product statement above is for every n. The missing estimate is a relative triangulation matching the planar markings with cost below the logarithm of the number of choices on a sufficiently large family.
