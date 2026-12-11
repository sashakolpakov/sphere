# A rectangle recurrence for the actual donor words

The single-use construction has one genuine donor per point of a permutation p. In increasing time define G_t to be the chronological product of earlier letters y_s with p_s<p_t, and H_t=G_t y_t. The H_t form a free basis. A southwest rectangle now gives an exact formula for the reduced length of G_t in that basis. Its first term is the number of lower covers of the point t in the permutation poset. The other terms measure how the principal ideals of consecutive covers overlap. Thus stocks with many permutations and few covers give a concrete further cost to control. [Factorial stock and exact native word price](one-use-pairs-in-sparse-portal-merges.md#exact-price-from-the-two-ends-of-one-prefix-per-donor) · [An iterated-logarithmic stock with linearly many lower covers](stripped-single-cut-inputs.md)

## Ordered intersections

Order the points simultaneously by time and by rank, comparing two points if both coordinates increase. Write I_v for the principal ideal below and including v. For a southwest rectangle I of points, let W(I) be their product of y's in chronological order, expressed in the H basis. Write v₁,…,v_b for its maximal points in increasing time. Their ranks strictly decrease. Put K_j=I_(v_j)∩I_(v_(j+1)). Then

    W(I) = H_(v₁) W(K₁)⁻¹ H_(v₂) … W(K_(b−1))⁻¹ H_(v_b).

The empty rectangle contributes the empty word. To prove the identity, divide I into chronological slabs ending at the successive maximal points. A point after v_(j−1) in slab j is below some maximal point v_l with l≥j, so its rank is at most that of v_j. The slab therefore consists exactly of the points in I_(v_j) after time v_(j−1). The part of I_(v_j) omitted by that cut is precisely K_(j−1), and appears as a prefix of H_(v_j) in the original y letters. This gives the identity in the displayed order, including for a singleton maximal set.

Every letter in the H expansion of W(K) is indexed by a point of K. This follows by induction on the ideal, or by triangular inversion of y_t=G_t⁻¹H_t. Neither adjoining maximal point belongs to its intervening K_j. Thus there is no free cancellation at either end of W(K_j)⁻¹. Across an empty intersection two distinct positive H letters meet. Consequently

    L(I) = b + Σ_j L(K_j),       where L(I)=|W(I)|_H.

This is a length with multiplicity. A rectangle used by two different calls is charged in both, even when its expression has been computed once. The strict predecessor ideal J_t of t is a southwest rectangle, W(J_t)=G_t, and the word for y_t has length 1+L(J_t) because H_t is a fresh letter. For k=n genuine donors, put E=Σ_t L(J_t). The exact word inventory in this basis is 14n+5E. The native compiler on the 4n-entry order gives a sphere on at most 304n+8+40E tetrahedra. Distinct orders have the polynomial ambiguity of the portal construction. The same recurrence applies after exchanging the permutation's two coordinate orders: the maxima reverse, the intersections remain the same, and all lengths agree.

## Charging repeated turns together

All the adjacent turns in all the G words can be counted without expanding those words. Keep the expression for each distinct rectangle as a list of its maximal letters alternating with inverse references to smaller rectangles. Its first and last letters, when present, are its first and last maximal points. Begin with one use for each J_t. Process rectangles from larger to smaller time bound, adding the number of uses of a rectangle to the uses of each of its referenced corners. An internal turn of an inverse word gives the same unordered pair of signed generator ends as its forward turn. Thus internal turns need no orientation flags on the counts. At each junction of two nonempty list entries add its turn weight times the number of uses; a reversed reference starts at the inverse of its last letter and ends at the inverse of its first. There are at most (n+1)² coordinate rectangles. Both upper coordinates strictly decrease in every nonempty reference, so this finite computation also works when the expanded tree is very large.

For a geometric bound in a second basis, view the two ends of signed consecutive letters a,b as the link (−a,b). Aggregate equal unordered links with their weights. Make a multigraph on the unsigned generator names, retaining distinct parallel links and loops. Choose a maximum-weight spanning forest and let B be the omitted weight. There is one basis in which

    Σ_t |G_t| ≤ 2 (#{t : G_t is nonempty} + B),       |H_t| ≤ 2 for every t.

Indeed take a disjoint oriented generator edge for each H_t and join the prescribed ends along the selected links. Contracting the generator edges gives the selected forest, so the entire new graph is a forest. Contract its link edges instead, root each resulting tree, and give each nonroot vertex a private unit potential P, with the root at the identity. Assign H_t=P_start⁻¹P_end. These words form a basis because the unique tree paths recover all the potentials. Every run of selected turns telescopes to at most two letters. This proves the estimates and includes one-letter words. [Forest change of coordinates](forest-bases-for-historical-matching-adjacencies.md)

Equivalently, let M_h retain precisely the links of weight at least h in the multigraph on names. Kruskal's algorithm gives B=Σ_(h≥1) β₁(M_h): at each threshold the retained portion of a maximum-weight forest has full forest rank. Thus a frequently used corner costs only to the extent that its signed links participate in cycles at these thresholds. Using y_t=G_t⁻¹H_t in the native formula gives the independent sphere bound 424n+8+80B. For instance, bounding B by o(n log d) on an exp(Ω(n log d)) substock is sufficient even if the literal inclusive-basis length E is much larger. This criterion requires an estimate on cycle multiplicities across growing inputs.

## Allowing arbitrary endpoint identifications

A signed link omitted by the forest may already have its two ends identified through other selected links. It adds no break in that case. More generally, assign the signed ends to any vertex classes, retaining the H symbols as oriented generator edges between their endpoint classes. Let b count occurrences of turns between different classes in the strict query words. Let o_x count occurrences of H_x or its inverse in those words. Both are available from the shared expression graph. At each use of a rectangle add its use count to the occurrence count of each maximal letter in its rule. Inverting a word preserves its absolute occurrence counts.

In the quotient multigraph on vertex classes, take a maximum-weight spanning forest with edge weights 1+o_x. Put c equal to the sum of the omitted generator weights. Then a single basis satisfies

    Σ_t (|G_t|+|H_t|) ≤ 2(#{t : G_t is nonempty} + n) + 2b + c.

Use one potential for each nonroot vertex and an additional private unit Z_x for every generator edge outside the forest. Send each tree H_x to P_start⁻¹P_end, and each omitted H_x to P_start⁻¹ Z_x P_end. The tree paths recover the potentials, after which the chord equations recover every Z_x. There are exactly n independent coordinates. On a run of compatible turns all intermediate potentials cancel and only the two end potentials and traversed chord letters remain. Apply the same count to each H_t by itself. This gives the bound even if the desired identifications force many cycles. In particular cap endpoints shared by several runs may be identified even when their signed links contain cycles. A chord is paid on its actual traversals, including one charge for the H endpoint itself.

The [checker](verify_donor_rectangle_contours.py) compares all rectangle words, including empty and repeated corners, with direct triangular inversion for all 873 permutations of ranks one through six. It compares the weighted turns with literal freely reduced words and checks the simultaneous forest bounds. These checks verify the word identities and implementation. They do not estimate asymptotic cycle multiplicities.
