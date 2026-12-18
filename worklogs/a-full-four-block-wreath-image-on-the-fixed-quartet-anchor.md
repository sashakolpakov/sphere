# A full four-block wreath image on the fixed quartet anchor

Let Γ = A₄ ∗_{C₃} S₃ and F be the kernel of its standard quotient onto S₄. This F is free of rank three. A four-matching table with first row the identity gives its coset action, and induction to Γ gives the flag action. For a flag stabilizer H let D be the normal closure in H of the based edge returns. We use the [flag dictionary](a-single-imprimitive-target-for-sphere-triangulations.md) and the [three-return presentation](three-positive-cycle-systems-from-complementary-packet-transports.md).

For n≥1 put m=4n+3. On 4m sites the first three matchings are fixed. Every permutation b on 4n letters gives a different fourth matching. **All (4n)! give epimorphisms from F onto the same full imprimitive group** Sₘ⁴ ⋊ V₄, where V₄ acts regularly on four blocks of m. Their point stabilizers represent distinct conjugacy classes in F, and their flag stabilizers satisfy

    H/D ≅ ⟨Xᵢ | W(b), W(Rₙ b), W(Tₙ b)⟩.

Here Rₙ swaps lᵢ,mᵢ and pᵢ,rᵢ in each quartet, Tₙ has the long cycle (l₀ r₀ l₁ r₁ …) and the private transpositions (mᵢ pᵢ), and W gives the positive words on the cycles. If Mₙ counts the passing b, then S_{32n+24} ≥ Mₙ/48. The [fixed quartet comparison](two-fixed-prefixes-for-the-unrestricted-sphere-count.md) applies for all n, and m may be composite.

## Three additional sites

Insert a new site between l₀,m₀. Replace their transposition in A=Rₙ by the forward three-cycle on the consecutive triple. Extend C=Tₙ and B=b by fixing the new site. Append two sites, fixed by B,C. Make A either fix or exchange these last sites, choosing the one option with sgn(A)sgn(B)sgn(C)=−1. Write L for the forward m-cycle. Both A,C are noncrossing prefixes of L. All A-cycles are consecutive, and the three new C-cycles are singletons in the old circular order.

All three added letters die by singleton B-returns. In AB the interior site subdivides one old arrow, and CB simply fixes it. Deleting the new letters recovers the original relations even if the last pair formed an A-transposition. Apply the [four-phase substitution](four-phases-on-one-fixed-quartet-anchor.md), which preserves this group. It gives fixed matchings 1,R,T⁻¹ and the moving permutation

    q(lᵢ)=r_{L⁻¹i},    q(rᵢ)=l_{Ai},    q(mᵢ)=p_{Bi},    q(pᵢ)=m_{Ci}.

Here R,T are the fixed quartet permutations at size m. On the four roles R and T induce distinct double transpositions, and q induces the same permutation as T. Thus the quotient on roles is V₄.

## Four independent symmetric factors

Let K fix each role setwise. Its projection on each role is G=⟨L,A,B,C⟩. Indeed T² supplies L on the l and r roles. Transport by R,T between any roles acts on indices by a power of L, so every role projection contains L. The restrictions of T⁻¹q to roles l,r,m,p are L⁻¹,L⁻¹A,B,C respectively. Transport those restrictions too, removing the powers of L. Conversely all index transports use these four permutations. Now A² is a single three-cycle on consecutive numerical sites. Its L-conjugates generate Altₘ. The consecutive three-cycles on four sites generate Alt₄, and adjoining each subsequent site gives its triples with any two preceding sites by the two-transitivity of the preceding alternating group. The sign choice supplies an odd generator. Hence G=Sₘ.

The supports in roles of T² and (RT)² are {l,r} and {r,m}. Both act by L at r. Conjugate the second element by an element of K whose r-coordinate sends L to a conjugate that fails to commute with L. Such a conjugate exists since the centralizer has order m and there are (m−1)! conjugates. The commutator now has one nonidentity coordinate, an even permutation at r. The r-projection of K is Sₘ, so conjugating this element yields Altₘ at r by simplicity. Conjugating between roles gives Altₘ⁴ inside K.

Since m is odd, L is even. The product of the four coordinate signs of T⁻¹q is −1. Its sign vector has weight one or three. The regular V₄-translates of a weight-one vector give the four unit vectors. The translates of a weight-three vector are their complements, also a basis over 𝔽₂ since I plus the all-ones matrix squares to I in dimension four. This proves K=Sₘ⁴, giving the full stated wreath group with the role quotient V₄.

## Conjugacy and recovery

In the original mother this is a tower H < H₀ < F < Γ with indices m, 4, 24. The intermediate subgroup H₀ is fixed independently of m and b. It is the kernel of the role action F → V₄, free of rank nine by Schreier's formula. Its one-quartet table has rows 1,R₁,T₁,T₁ and passes by the four-phase formula with one input index and A=B=C=1. Each constructed H is a maximal subgroup of index m in H₀: the action of H₀ on the chosen role is the natural action of Sₘ, with maximal point stabilizer Sₘ₋₁. The four role actions of H₀ are jointly onto Sₘ⁴.

There is an equivalent test internal to this fixed H₀. On the four base sites the six unordered pairs of rows have respectively 2,2,2,2,2,4 cycles (in lexicographic order), hence fourteen based edge returns in H₀. For each base return, take its cycles in the m-point coset action of H₀, base each first-return power back to H, and take their normal closure in H. This is D because these are precisely the lifts of every downstairs return. Thus the same fourteen fixed conjugacy classes in a free group of rank nine test every constructed subgroup.

The simultaneous centralizer of R,T consists of the m numerical rotations. A commuting permutation restricts on the unique long T-cycle to a rotation. R identifies each long-bank site with one private site, determining the remaining images. Commuting with the private T-pairs says that the rotation preserves the consecutive pairs {lᵢ,rᵢ} on the long cycle, so it shifts by whole quartets. Conversely every such rotation commutes. The unique A-three-cycle has support {0,1,2} and no nonidentity numerical rotation preserves that support. Therefore two constructed actions are conjugate as F-sets only if they have identical q, from which B and b can be read. The 24 vertex colourings and two choices of shore give at most 48 readings in an unmarked sphere. Before the stabilizer test the exact number of constructed epimorphisms up to simultaneous conjugacy is (4n)!.

## Uniform expansion is compatible with the wreath image

Take input from the [expanding quartet reduction](maximal-edge-connectivity-on-the-fixed-quartet-anchor.md#the-quartet-graphs-can-also-be-uniform-expanders). Suppose the old quartet graph of b has expansion δ. The new quartet graph on m vertices is the union of L⁻¹,A,B,C. Its numerical cycle connects clusters made from the old four-slot quartets, assigning the inserted middle site to the first and the two end sites to the last. Clusters have size at most seven and B represents every old b-arrow. The bounded-cluster cut estimate in the linked proof gives expansion at least δ/(63+7δ). In the F-Schreier graph on 4m sites each numerical quartet is connected by R,T edges, and q represents the new quartet graph. Applying the same estimate with cluster size four gives another uniform positive lower bound.

Expansion transfers to the induced Γ-flag action. Choose representatives along a rooted spanning tree for the fixed 24 cosets of F. For each fibre site x its 24 translates by these representatives form a connected cluster. Each old F-Schreier arrow at the distinguished fibre has a path of bounded length in the Γ-Schreier graph because the three generators of F are fixed words. These paths have bounded congestion. For a specified word and a specified step its initial site is determined by the directed edge there. Hence at most b clusters split at a flag cut of size b and at most O(b) old edges pass between whole clusters on opposite sides. Rounding split clusters gives a uniform positive expansion bound on flags as well. The exact wreath image asserted above is on the distinguished F-fibre.

The [verifier](verify_four_block_quartet_image.py) checks orders in GAP and compares native recognition before and after the transfer.
