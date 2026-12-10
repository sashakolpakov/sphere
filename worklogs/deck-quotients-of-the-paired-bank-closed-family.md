# Deck quotients of the paired-bank closed family

The natural sheet involution does not give spheres from the factorial paired-bank construction. For the original alternating Hamiltonian clock it fails to extend over both stationary banks. Making the banks commute repairs that problem, but the resulting quotient is explicitly a connected sum of copies of S¹×S². This note concerns that deck action only, not all involutions of the closed manifold.

## The noncommuting clock

Use the [paired-bank conventions](paired-four-cycle-banks-and-a-factorial-projective-sum-family.md): k=2n tags, stationary pairings α,β, and full Y with Y^n=α. There is no spare in the planar closure. On the physical sheets

    C_i(E_x)=X_x,       C_i(X_x)=E_(i x),    i=α,β.

For an alternating Hamiltonian α/β clock with n≥3, the permutation C_α C_β^(-1) fixes exactly X and acts as αβ on E. A deck permutation commuting with the stationary monodromies must therefore preserve X and E. Commuting with E_x→X_x forces it to act by the same tag permutation h on both. The remaining conditions are

    hα=αh,       hβ=βh.

To extend over the retained Y excursion it must also commute with Y. The centralizer of a full 2n-cycle is its cyclic group, whose unique nonidentity involution is Y^n=α. But α does not commute with β: αβ has order n>2. Hence no deck involution of this branched-cover presentation exists. In particular, taking the square of every local stationary four-cycle on the A bank disagrees with the corresponding B-bank operation.

This is a condition on deck transformations over the given base. It does not exclude an involution which moves that base, another branched presentation, or an abstract spherical quotient with an expensive marked chart.

## Commuting banks and the exact source count

Instead fix the rooted cyclic order Y once, put α=Y^n, and allow any fixed-point-free β commuting with α. Its action β̄ on the n α-orbits is an involution. Suppose β̄ has m transpositions and f=n−2m fixed points.

On a fixed α-orbit, β necessarily equals α. On a pair of exchanged α-orbits there are exactly two lifts of their exchange to a fixed-point-free β. Consequently the exact number of indexed choices is

    n! / (m! (n−2m)!).                                    (1)

Indeed the partial matching of the n orbit names has n!/(2^m m!f!) choices, and each of its m pairs has two lifts. The actual D_X perimeter supplies the Y order; the bottom f bands and the two end-disk roles supply α and β. Forgetting its root and orientation loses at most 4n possibilities. Thus this is genuine registration, without numerical names on the sites. For m=n/2, its logarithm is (n/2)log n+O(n).

## An equivariant minimal-word chart must be chosen

Commutation with the final Y is not enough to make an arbitrary old transposition word equivariant: its individual transpositions may fail to commute with α. There is, however, an equivariant word of the same minimal total transposition length.

The quotient Ȳ is a full n-cycle on the α-orbits. Choose one representative of each orbit so that the transport along Ȳ has no flip except at its closing edge. Factor Ȳ into n−1 transpositions. Lift each factor to the two disjoint transpositions exchanging the corresponding α-pairs, and add one final within-pair flip. Their product is Y, and the expanded length is

    2(n−1)+1 = k−1.

Use one double-transposition branch event for each paired factor. Its two disjoint local ramification charts are exchanged by α. The final single-transposition chart carries the standard half-turn. These are bounded-size replacements of the same outer-bridge event charts, with O(k) total cells. On each stationary disk, α either exchanges two identical four-cycle disks or is the half-turn inside one such disk. Because β commutes with α, the construction is compatible on both banks. The wall rotation P=α also commutes with this action.

Thus the exponent factorization supplies an actual equivariant version of the cheap-half chart. It is a choice of chart, not an assertion that the involution was simplicial on every previously chosen word. The inactive base sheets and all actual endpoint maps remain part of the chart.

## The caps and their quotients

The two-coloured α/β clock has

    c₀ = m+f = n−m

components: m four-site squares and f doubled two-site edges. At P=α each complete incoming and outgoing page component is planar. A square component has six cuffs; a doubled-edge component has four. Cap them by the literal disks and cones of the paired-bank construction.

The action preserves each page component. The two-site component has the two fixed branch-centre points on its A and B disks. The four-site component has two fixed A-centre points and exchanges its B disks. In either case its cuffs are paired by α. Extend over their cap disks in pairs, then cone the resulting sphere action. The quotient cap is a ball; the fixed set in the cone is the proper arc joining its two fixed boundary points. Hence the caps introduce no unpriced extension or new quotient singularity.

The resulting upstairs closed manifold has

    π₁ = F_m * C₂,
    M ≅ #^m(S¹×S²) # RP³.                                (2)

Here is the groupoid calculation, including the gauge when the pages are disconnected. Coning the c₀ bottom components gives c₀ cone vertices. The f relations identify the two spokes at each tag, leaving an edge u_x from its component's cone vertex to the common wall hub. With t based at that hub, the g relations give

    u_(αx) = u_x t.

Choose one u edge to each cone vertex as a spanning tree; setting those tree edges to one is a gauge, not an additional relation. There are n α-pairs and c₀ components, so n−c₀=m free u generators remain. Closing any α-pair gives t²=1. The final sphere caps add no relations. This proves (2), using the same prime-decomposition and spherical-classification facts as the paired-bank note.

In the quotient there are n tag orbits. The stationary data are

    ᾱ=id,       β̄ with m transpositions,       P̄=id.

Both quotient end pages are planar, with c₀=n−m components. The same cone-vertex gauge leaves n−c₀=m free generators, while the g relations now kill t. Therefore

    π₁(M/α)=F_m,       M/α ≅ #^m(S¹×S²).                  (3)

Thus the natural quotient is S³ exactly when m=0. In that case β=α and (1) is one. In the equivalent parametrization which fixes α and varies Y, all full roots are conjugate under the α-pair-permuting centralizer. The apparent factorial count in that case is only naming freedom.

The parameter m measures a possible narrower positive target: one can retain the exact count (1) while reducing the remaining free rank to m. Removing those m handles while preserving the marked incidence is not supplied by the deck quotient. Neither their abstract connected-sum type nor the existence of another involution prices that operation.

## A sufficient finite-to-one spherical quotient criterion

A different involution would yield a sphere lower bound under the following concrete hypotheses. Its action and all retained decoding data must admit an equivariant triangulation with O(k) cells; its quotient must actually be S³ with the ordinary codimension-two branching model; and the original finite-role record must transfer through that quotient with O(k) local flags. No uncontrolled subdivision or separate matching registry can be omitted from that budget.

These hypotheses give the needed inverse bound. A quotient with N tetrahedra has only C^N choices of a marked branch subcomplex, bounded local covering data and finite-role decorations of its two lifts. One may, for example, record the two-sheet transition bits on the quotient cells. For an unmarked sphere and a specified branch link the connected double branched cover is already unique, since every meridian must map to the nonzero element of C₂. The extra flags only restore the retained cell roles. Hence a factorial family satisfying these hypotheses would force superexponentially many sphere triangulations. The commuting-bank action above satisfies the linear chart and cap conditions, but fails the spherical condition whenever its source count can grow substantially.
