# The moved sheets in the one-tetrahedron return pair

Take the rank-two block stabilizer of the one-tetrahedron sphere action in Γ=A₄ ∗_{C₃} S₃. Its physical returns, up to individual basing, are a and w=t a t⁻¹ a t. On a transitive k-sheet fibre write A,T for the permutations effected by the two generator steps. Read the five steps from left to right, writing compositions of maps rightmost first. Thus D=T⁻¹AT, P=AD and W=TP. Write Q(H) for the full filled point stabilizer upstairs. [One-tetrahedron reduction](one-common-return-forest-for-natural-symmetric-fibres.md#which-native-rows-change-the-problem)

Form the graph with the A-cycles on one side, the W-cycles on the other and the sheets as edges. Include singleton cycles. Let c be its number of components. Consider the group

$$ G(A,D)=\langle x_j,\;j\in X\mid x_j=x_{A(j)}x_{D^{-1}(j)}\ (j\in X)\rangle. $$

If the incidence graph is a forest then G(A,D) is the free product Q(H) ∗ F_{c−1}. In particular, a free G(A,D) of rank exactly c−1 certifies a sphere lift. For a general incidence graph, G(A,D) is a free product of F_{c−1} and a quotient of Q(H), so a sphere always requires G(A,D) free of rank c−1.

To see this, use the Schreier graph with its original a,t steps and add a new w-step per sheet with the defining word. Fill all monochromatic a- and w-cycles. The subgroupoid they generate is the fundamental groupoid of the bipartite incidence graph with the sheets at its edge midpoints. Indeed inside each monochromatic cycle the filling leaves a tree of paths up to homotopy. Replacing this tree by the star from its cycle vertex gives the stated graph. In the forest case all such loops already vanish. Collapse one spanning tree in each component and then kill all remaining a- and w-steps. The latter operation in the general case quotients Q(H) by the remaining loops. Finally identifying the c objects to a single vertex freely adds c−1 generators, since the full original presentation complex is connected. Every remaining t-step x_i satisfies x_i x_{D(i)}⁻¹ x_{AD(i)}=1 from the w-step at i. Reindexing gives G(A,D). If G is free of rank c−1, its factor Q(H) in the forest case is free by Nielsen–Schreier and has abelianization of rank zero, proving it is trivial. The sphere criterion is the actual normal-generation identity. [Mother-group criterion](mother-group-permutation-coordinates.md)

## Exact restriction to the intersection of moved sheets

Let U=supp A, V=supp D, I=U∩V. All rows outside I kill just the generators outside C=D⁻¹(U)∩A(V). Indeed when Aj=j the row kills x at D⁻¹j, and when Dj=j it kills x at Aj. The surviving rows are those indexed by I, after substituting 1 for variables outside C.

For j in U outside V, membership in C means j∈A(I) outside I. For j in V outside U it means j∈D⁻¹(I) outside I. For j∈I it means both A⁻¹j and Dj are in I. The number of arrows of each permutation entering I equals the number leaving it. Inclusion-exclusion gives
$$ |C|-|I|=|\{j\in I:A^{-1}j\notin I,\ Dj\notin I\}|. $$
This lower bounds the first Betti number of G over every field. A second obstruction is a row j∈I with both Aj and D⁻¹j outside I. Its two distinct external generators occur in this row alone, leaving at least one free generator upon eliminating the other. For a common return tree either obstruction rules out the pairing.

## A constructive full normal-generation certificate

Suppose I is partitioned into paths u₁,…,uₘ such that Auⱼ=Duⱼ=uⱼ₊₁ on every step. Both predecessor permutations take the initial site outside I and both forward permutations take the terminal site outside I. Different paths have no further internal adjacencies. Then G(A,D) is free with one basis generator per path of length m≡1 mod 3, where length here counts sites.

Indeed, for a single path of size at least two, the surviving generators are x at u₂,…,uₘ₋₁ and the two external generators at A(uₘ) and D⁻¹(u₁). The latter are distinct and private even across all paths, and each occurs in just one remaining row. The two end rows eliminate them. With x at u₁ and uₘ already killed, the interior equations read x at uⱼ₊₁ = (x at uⱼ)(x at uⱼ₋₁)⁻¹. Starting from exponents 0,1 in a single generator gives the periodic exponents 0,1,1,0,−1,−1. The terminal exponent vanishes exactly at m≡1 mod 3, otherwise its absolute value is one. The size-two case has only the two private generators, each of which dies. At size one there are two private generators in a single relation and one survives. No surviving variable is shared between paths. Hence when the A,W incidence graph is a forest with exactly one more component than the number of paths of size 1 modulo 3, the original lift is a sphere.

## Comparing the two pairs of permutation orbits

Put E=P⁻¹DP=W⁻¹AW. Its orbits together with A refine the orbits of A and D. Over any field the difference in the two numbers of orbits is at most the first Betti number of G(A,D). Indeed for a scalar function f constant on the A,E-orbits put v=f∘P⁻¹. Then v is D-invariant and v(Aj)=f(D⁻¹j). The difference z=f−v satisfies z(j)=z(Aj)+z(D⁻¹j), defining a homomorphism from G(A,D) to the additive field. The kernel consists exactly of functions constant on the A,D-orbits. In particular a sphere lift with a common return tree cannot split even one A,D-orbit on passing to A,E. With c incidence components at most c−1 splits are possible. This obstruction uses the actual group of the k-sheet action, before any division by relabellings.

## Recovering the conjugator on these paths

For the directed path condition above put J=(DA)⁻¹AD, so W=A T A J and T=A⁻¹W J⁻¹ A⁻¹. For any path of m≥2 sites its part of J is a product of disjoint transpositions
$$ (A^{-1}u_1, D^{-1}u_1)(u_{m-1},u_m). $$
For one site u the part of J is the cycle (A⁻¹u,D⁻¹u,u), written in forward cycle order. To verify these formulas compare AD with DA on the two private predecessors of the initial site and on the last two sites, or just the last site for m=1. At the other sites A and D commute pointwise. The indicated supports for distinct paths are disjoint.

Given A,W and a bitmap for I, all paths and their order are known from A. For m≥2 the sole apparently unknown transposition entry h=D⁻¹u₁ is forced by the two equations
$$ T(h)=A^{-1}W(A^{-1}u_1),\quad T(u_1)=A^{-1}W(h). $$
Indeed D=T⁻¹AT gives T(u₁)=A T(h), whence h=W⁻¹A W A⁻¹u₁. Thus all transpositions for these paths stay within their A,W component. For the singleton cycle put b=A⁻¹u, h=D⁻¹u. In J⁻¹ the steps between b and u are within their component, with the two remaining steps connecting this component to that of h.

It follows that the only pairs of distinct A,W components connected by any t-step arise from a singleton u matched to its private h. The original action is transitive, so at least c−1 singleton paths are required. If the original filled group is trivial, the earlier calculation forces exactly c−1 paths of size 1 modulo 3 in total. Hence each such path is a singleton, and their matches give a tree on the c components. This necessity holds even if the A,W incidence graph has circuits.

If the A,W incidence graph is a forest, the number of successful unrooted k-sheet actions in this entire directed-path family is at most exp(O(k)). Encode its tree of components rooted at one component. Each component is a bipartite plane tree whose vertices are A- and W-cycles, with their actual cyclic orders, and whose edges are sheets. Root each local tree at a sheet and order its sheets canonically. Record I and the subset of sheets used as singleton mates h by bitmaps. Each singleton and each h occurs exactly once. Across all components, mark the port leading to the parent in each nonroot component, recording whether it is a singleton or an h; the sum of costs of these local root and port choices is O(k). Explore children in the local sheet order of their attachment ports. The rooted local tree descriptions, their lengths, roles and bitmaps total O(k) bits. The serialization now identifies the two ports at each tree edge, hence each singleton cycle of J. All other parts of J were already computed. The displayed formula recovers T. In particular arbitrary many singleton overlaps cannot alone give a superexponential gain through matching components of a common return forest. These arguments require the coherent internal turns of the specified paths.
