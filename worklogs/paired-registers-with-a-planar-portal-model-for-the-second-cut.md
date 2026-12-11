# A planar surface with handles for the second cut of paired registers

For each permutation π of h letters, there is a distinct rooted paired register of 4h+1 crossings with a complete red cut system meeting its green axis exactly 2h times. Its remaining group problem is a free group problem on a concrete surface. The surface is a sphere with h+1 disks removed, augmented by h bands. The outer ends of the bands occur in π order, and each inner cuff receives one band. A green curve contributes its signed word in those bands. Traversal of an old axis edge has a geometric cost even when it contributes no letter.

## A complete red system on the factorial stock

On 2h+1 coarse slots put

    γ = (0,a₁,b₁,…,aₕ,bₕ)
    B = (0,a_π(1),b_π(1),…,a_π(h),b_π(h))
    A = Bγ = (0,b₁,…,bₕ,a_π(1),…,a_π(h)).

Inflate each nonroot coarse slot to two successive stations in both axes, keeping the root single. These are the red and green coarse orders A and B. They determine γ, whose traversal from the root names all the a and b slots. Hence B recovers π. The actual axes have s=4h+1 crossings. There is one positive disk, one large negative disk and 2h negative bigons. The mixed surface N is the nonorientable surface of genus 2h+1. [Block parity](block-parities-and-geometric-cut-transfer.md)

Write tⱼ and uⱼ for the terminal red and green edges at coarse slot j. In the big negative disk the cycle alternates uⱼ⁻¹,tⱼ, in the γ order of j. In the positive disk the t slots are in A order on one part of its boundary and the u slots in B order on the other. Make a red circle ρᵢ with a chord joining u_{aᵢ} to u_{bᵢ} in each of those two disks. Since the pair is consecutive in both orders, all h circles are disjoint. Each meets the green axis twice. In the surface cut along the red axis, the green intervals are proper arcs cutting into disks. The dual graph, with one vertex per disk and one band per interval, is a spine. Each ρᵢ uses its own pair of different parallel bands, and their disjoint edge supports give h independent binary homology classes. These classes are still independent in closed N, as the once-bordered orientable red cut injects on homology when its Möbius band is restored. Thus the complement of these disjoint circles in the red cut is connected. Euler characteristic gives a genus-zero surface with 2h+1 boundary circles. Reattach the Möbius band of the red axis. Cutting N along the ρᵢ now gives a projective plane with 2h disks removed. Killing all ρᵢ therefore gives C₂*Fₕ.

## The precise second surface and its words

Cut N along its green axis. The dual graph of its proper red intervals has one edge between the positive disk and each negative bigon, as well as 2h+1 edges between the positive and big negative disks. The bigon vertices are leaves. Retain the two main vertex disks and just the terminal edge bands; call this oriented ribbon surface D. Its physical rotations are A on the positive disk and γ⁻¹ on the negative disk. The reverse occurs because orienting the green cut consistently requires that the two facial traversals run in opposite directions along a red edge. Removing the leaves only trims disks from the boundary.

First keep bands indexed 0,b₁,…,bₕ. Their rotations are opposite, giving the planar surface P with h+1 cuffs. Denote by vᵢ the cuff between bᵢ₋₁ and bᵢ for 1≤i≤h, writing b₀=0, and by v₀ the remaining cuff. The red transverse arcs across these h+1 bands run between successive cuffs in the cycle v₀,v₁,…,vₕ,v₀. Cutting those proper arcs separates P into the two original vertex disks. Each aᵢ band joins the v₀ sector on the positive side to the vᵢ sector on the negative side. Its outer ports are ordered by π. Installing the bands joins the h distinct inner cuffs successively to the outer one, giving a genus-h surface with one boundary. This is the full genus of the green cut.

Within D the sole effective portion of ρᵢ is a transverse arc to band aᵢ. Indeed its negative chord isolates just t_{aᵢ} between the two adjacent u slots. The positive chord cuts off no terminal t slot. Take the positive vertex disk of D just inside the t portion, and extend the negatively incident aᵢ strip across its isolating chord. In this realization P is disjoint from all ρᵢ. Every curve of P maps trivially into the group after red compression. It lies in the capped projective-plane component and is orientation-preserving there, since it is two-sided in the green cut. For each i, one passage through aᵢ closed by a path in P gives a generator xᵢ. These freely generate a complementary free factor to C₂: the loop uses the stable letter of the i-th seam just once, and no other seam. Base all of them in P. Their orientations can be chosen arbitrarily.

Consequently a green loop in D reads, up to conjugacy, the cyclic word in xᵢ obtained by retaining just its signed aᵢ passages. The square of the old red axis is already trivial in the capped projective plane. The square of the old green axis is the boundary of its cut surface, hence parallel to ∂D. Upon traversing ∂D, each aᵢ excursion goes around its private inner cuff of P and returns along the same band. The remaining portions lie in P. Thus this square too is already trivial. For any family of disjoint new green curves in D the squared group is exactly

    C₂ * (Fₕ / normal closure of the green band words).

The repaired sphere test is triviality of the displayed free-group quotient. The forward construction permits repeated visits to earlier a bands, including geometric triangular presentations. With normal arcs in the two disks, each band traversal costs one crossing with the old red axis, and every a traversal also costs one with a red meridian. Thus a green family with T total band traversals of which j are a passages gives a downstairs diagram with s+2h+T+j crossings. Curves and the two disks can be kept transverse without increasing this inventory. A component entirely in a vertex disk can be omitted. The [annular compiler](geometric-normal-generation-for-paired-block-registers.md) gives eight tetrahedra per downstairs crossing and polynomial ambiguity in the unmarked output.

## Explicit routing with one visit to each handle

There is always a geometrically dual green disk system with a bound that can be read from π. Write dᵢ for the position of i in π and put

    K = Σ_{1≤i<h} #{j>i+1 : dⱼ is strictly between dᵢ and dᵢ₊₁}.

Choose a proper arc in P from the outer end of band aᵢ to its inner end, simultaneously for all i. Returning through aᵢ gives a green loop with word xᵢ. The following drawing achieves at most K+2h crossings of the neutral red arcs of P. In particular this gives n≤s+6h+K downstairs crossings and an unconditional explicit sphere for every π.

Cap the cuffs to points. Place v₀ at (0,0) and vᵢ at (i,i dᵢ). Draw the h green arcs as radial spokes. Join successive vᵢ,vᵢ₊₁ for i≥1 by straight segments. A spoke to vⱼ can cross the interior of such a segment only if j>i+1, and then it crosses exactly when its slope dⱼ lies strictly between the two endpoint slopes. The segments have disjoint interiors by their x ranges. Join v₀ to v₁ by two segments via (1/2,−2), adding at most h spoke intersections. Close vₕ to v₀ to the right of x=h and then below the drawing, arriving at v₀ vertically from below. This simple closing arc misses all spokes. The h=1 cycle uses separate edges in the two constructions.

Now reopen the capped cuffs. All outer spoke ends lie in one side sector of the neutral cycle, in the required π order. Name that disk positive and reverse all slope ranks if its boundary direction requires the reverse order. The other end of each spoke must enter the negative sector at vᵢ. If necessary slide its endpoint across one adjacent cycle arc in a small private cuff collar, adding at most one crossing. The resulting picture identifies with the prescribed P, both vertex disks and their labelled sides. Endpoints within a sector can be adjusted to the exact band ports. The disjoint loops now have h a passages and at most K+2h neutral passages, giving the stated bound.

This standard dual system can realize arbitrarily large h at linear crossing cost for any stock with K=O(h). The location of i relative to the already inserted i+1,…,h, in descending insertion order, is determined by its side of i+1 and the corresponding summand Kᵢ. Thus K≤D allows at most 2ʰ binom(h+D,h) input orders under this estimate. The unresolved target is a system of normally generating, possibly nonstandard words with T+j=o(h log h) on exp(Ω(h log h)) permutations. The free-group calculation allows those systems to use the a bands as shortcuts while keeping their actual cost visible.

[Independent face and routing checks](verify_paired_register_planar_portals.py) recover the two rotations from the expanded mixed faces, verify the private cuff attachments, reduce the boundary words and compare the straight-segment intersections with K.
