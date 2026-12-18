# All cyclic packet lifts when the retained rotations use the same seam

Fix a connected planar anchor on d sites, with permutations α,β, and take r≥2 named copies of its sites, indexed cyclically from 0. Both retained rotations advance one packet. Between packets 0 and r−1 they preserve the site name. From packet r−1 to packet 0 their permutations are α and β respectively. Write these new rotations as a and b. Their anchor graph replaces each original edge by r parallel edges in consecutive order at its two ends. It is connected and planar. Equivalently, a and b have the same cycle counts as α and β, and ab⁻¹ acts as αβ⁻¹ on packet 0 and fixes its complement.

Allow the moving permutation w to step backwards one packet everywhere. Write Dⱼ for its permutation on the step j→j−1, 1≤j<r, and z for its step 0→r−1. Define

    P₀ = 1,   Pⱼ = D₁⋯Dⱼ,   R = Pᵣ₋₁ z,   T = ∑ⱼ |Dⱼ|,

where |u|=d−c(u) is transposition length. The return of w at packet 0 is R. The return can have any cycle lengths.

**Classification.** The rd-site table passes precisely when the original d-site table with moving permutation z passes and

    T + |R| = |z|.

Thus lifting one passing z of cycle lengths k₁,…,kₛ gives exactly

    ∏ᵢ binom(rkᵢ,kᵢ) / ((r−1)kᵢ+1)

named passing lifts, where each displayed denominator divides its corresponding binomial factor. This is at most (er)ᵈ, uniformly in the number of packets. All changes of the moving permutation inside these packets give a weighted count of the original passing permutations. The two-packet [transversal transfer](transversal-matching-partitions-on-two-schreier-packets.md) corresponds to r=2, R=1.

## The simultaneous Euler equalities

Let E be the orbit partition of all Dⱼ and z on the d sites. Write e for its number of blocks and m=c(z)−e for the number of merges from the z-cycle partition to E. The orbits of (a,w) correspond on packet 0 to the orbits of α and E. Indeed the forward a-steps embed each packet using identity transport, the return aʳ contributes α, and the backward w-steps give all Dⱼ and z in this trivialization. Write o(α,E) for the count of these orbits. The permutation aw restricts to αz on packet 0 and Dⱼ on packet j. Since w has c(R) cycles, the Euler equality for planar components reads

    c(α) + c(z) − |αz| = 2o(α,E) + T + c(z) − c(R).       (1)

The β side is identical. Planarity on all components follows from equality in the sum, since each connected component has Euler characteristic at most two.

The relation D₁⋯Dᵣ₋₁ z R⁻¹=1 gives T+|z|+|R|≥2(d−e). Factor each term minimally into transpositions on its cycles. In each E-block the transposition edges connect all its sites by construction. At least one cycle merge is required each time two previously disconnected sets of sites first join. Since the total product is identity, there are as many splits as merges. This proves the bound and hence T+c(z)−c(R)≥2m.

On the other hand, the ordinary Euler inequality for (α,z) bounds the left side of (1) by 2o(α,z). Merging z-cycles into E-blocks decreases this orbit count by at most m. Both inequalities are therefore equalities. The old (α,z) side is planar, and every merge decreases the α-side orbit count by precisely one. The same holds on the β-side.

## The remaining free factor

Use the [graph quotient for the filled stabilizer](splitting-permutation-cycles-in-a-mother-group-chart.md#the-sphere-predicate-and-the-lower-bound). In the fine target there is one edge per R-cycle and vertices corresponding on either shore to α,E and β,E orbits. Each site i has r parallel representatives in the anchor source graph. In the target they read as the R-blocks of Pⱼ i, since a site in packet j returns to the 0-packet reading Pⱼ i under the first j backward w-steps. Imposing the source digons thus identifies, as oriented paths, the R-label at i and each R-label at Pⱼ i. The resulting edge classes are exactly the E-blocks: all prefixes Pⱼ generate the Dⱼ, and adjoining R is equivalent to adjoining z. After the digons the remaining source loops are the ordinary old anchor loops.

Denote by I_z the old target which identifies edges by z-cycles, and by I_E its further quotient identifying them by E-blocks. The vertex deficits from (1) show that each of the m extra mergers identifies two edges with distinct endpoints on both shores. In a connected graph identifying disjoint edges this way includes the old fundamental group as a free factor of corank one. To see it, join the edge midpoints by a new connector, then contract it and fold each pair of half-edges. The connector adds a free generator, while the subsequent contraction and the folds sharing only one endpoint are homotopy equivalences. This argument applies at every step since the old anchor is connected. The remaining source map factors through I_z. Consequently the **entire** fine stabilizer quotient, when both fine Euler tests pass, is

    G(α,β,z) * Fₘ,

where G(α,β,z) is the old filled stabilizer quotient and Fₘ is free of rank m. A sphere therefore requires m=0 and G(α,β,z)=1. Equation (1) now gives T+c(z)−c(R)=0, the asserted length equality.

Conversely that length equality is the triangle equality for the ordered factorization z=Dᵣ₋₁⁻¹⋯D₁⁻¹R. In a minimal transposition factorization, starting at the identity every step merges two separate cycles, so every factor preserves every final cycle. Thus E is precisely the z-cycle partition, m=0, and (1) reduces to the two old planar tests. The free factor calculation then gives the old group unchanged.

## Counting the independent factors

It remains to count the ordered minimal factorizations of a fixed cycle of length k into r permutations, allowing identity factors. Make one site node with r labelled incident slots for each letter, and one node for each cycle of each factor, using the corresponding slot colour. Connect site i at its j-th slot to the cycle of factor j containing i. Give each factor node its cycle order, and take the same fixed cyclic order of the r slots at every site. This graph is connected because the product is a full cycle and is a tree by the sum of the transposition lengths. Its plane contour, taking one step of each successive slot colour, reads the product cycle (reverse the slot order if using rightmost-first products). Root at site 1. Conversely a rooted plane tree of this form recovers the numbered sites by this contour and the given cycle. There is no independent site labelling.

A site root has r ordered branches. At a factor node the parent site is followed by an ordered sequence of child sites; each child has r−1 remaining ordered branches. If B is the ordinary series of a single branch counted by its nonroot sites, this gives B=1/(1−xB^(r−1)), equivalently B=1+xBʳ. A whole rooted tree has series xBʳ=B−1. Coefficient extraction gives binom(rk,k)/((r−1)k+1). Distinct z-cycles factor independently. The binomial bound binom(rk,k)≤(er)ᵏ gives the uniform estimate.

The [permutation check](verify_cyclic_common_seam_lifts.py) compares the formula with native signed groups in the multi-packet model, including a nontrivial surplus free factor.
