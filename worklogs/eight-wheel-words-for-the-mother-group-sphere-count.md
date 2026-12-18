# Eight fixed peripheral words on a rank-four free quotient

In the free group P=⟨L,A,B,C⟩ use the eight words

    L, A, B, C,    AL⁻¹, CL⁻¹, AB, CB.

They are the edge differences, up to conjugacy and inversion, of a wheel with centre 1 and rim L,A,B⁻¹,C in that cyclic order. For an index-m subgroup U let D(U) be the normal closure in U of their based first returns on its cosets. For each word w take one conjugate of the least positive power returning to each orbit representative. Write Pₘ for the number of P-conjugacy classes of such U where L acts as a full cycle, the permutation image is Sₘ, and D(U)=U.

For m≥2 this gives Pₘ ≤ 48 S_{8m}. Conversely if Mₙ counts all successful permutations on the old fixed n-quartet anchor, then Mₙ ≤ P_{4n+3}. Together with the [comparison for Mₙ](two-fixed-prefixes-for-the-unrestricted-sphere-count.md), these inequalities show that unbounded (log Pₘ)/m is equivalent to unbounded (log S_N)/N. All subgroups counted by Pₘ are maximal. The wheel and its words are independent of the index. We use left permutations, acting rightmost first.

## Quotient of a fixed subgroup of the flag mother

Use F=ker(Γ→S₄) in Γ=A₄ ∗_{C₃} S₃. Choose a free basis u,v,z of F by writing the four matchings as 1,u,v,vz. For the one-quartet action u=R₁, v=T₁⁻¹, vz=T₁. The image is the regular Klein group on the four roles l,m,p,r and z acts trivially. Its point stabilizer H₀ is free of rank nine. The base edge words in F may be written

    u, v, vz, u⁻¹v, u⁻¹vz, z.

Their first returns on the four roles give fourteen conjugacy classes in H₀. We compute a free quotient of H₀ by five of them. In the four-vertex Schreier graph choose the tree consisting of the u-arrows l→m and r→p, and the v-arrow r→l. After tree collapse, the remaining u,v arrows are u_m,u_p,v_l,v_m,v_p, with subscripts denoting tails. There is also a z-loop at each role.

The u² returns at l and r kill u_m and u_p respectively. The (u⁻¹v)² return at m traverses v_m and then, apart from tree edges, the inverse of u_m. It kills v_m. The v² return at m then kills v_p. Finally the z return at l kills z_l. These five relators leave a free group on

    L=v_l⁻¹,    A=z_r,    B=z_m,    C=z_p.

This is P. The surviving v² and (u⁻¹v)² returns each read L⁻¹ up to inversion or cyclic basing. The surviving z words read A,B,C. The two (vz)² returns read AL⁻¹ and CB, and the two (u⁻¹vz)² returns read CL⁻¹ and AB. This gives the wheel list after deleting a duplicate L.

Given U in P, take its inverse image H in H₀. In the coset action of H₀ each of the five killed words fixes every sheet. All its H₀-conjugates occur among the based degree-one lifts, up to conjugacy in H. Consequently these lifts normally generate the entire kernel of H₀→P inside H. The remaining base classes project onto the based first returns of the wheel words, and every such first return lifts. Hence, for the peripheral normal subgroup D in the flag stabilizer,

    H/D ≅ U/D(U).

This identity holds for every transitive choice of the four permutations, with no prefix assumption.

## Counting in the natural symmetric action

For full L put the sheets in numerical L-order. The lifted u,v arrows are exactly R,T⁻¹ on 4m quartet sites. Among their non-tree arrows only v_l shifts an index, by L⁻¹. The four z-arrows have transports 1,B,C,A at l,m,p,r. Thus vz is precisely the [four-phase moving row](four-phases-on-one-fixed-quartet-anchor.md). The flag index is 96m, or 8m tetrahedra. When U=D(U) the flag test gives a sphere. An isomorphism of the named four-matching actions must centralize R,T. For m≥2 this centralizer consists of numerical rotations by whole quartets, as proved in the [wreath-image construction](a-full-four-block-wreath-image-on-the-fixed-quartet-anchor.md#conjugacy-and-recovery). Thus an unmarked output has at most 48 P-conjugacy classes of readings after restoring the vertex colours and the shore. This proves the upper comparison for Pₘ.

In the reverse direction the wreath-image construction inserts three sites into each n-quartet input. Its L,A,B,C generate Sₘ at m=4n+3. The consecutive A-three-cycle fixes the numerical origin, so distinct original inputs give nonconjugate index-m subgroups of P. The stabilizer identity proves the lower comparison. An index-m subgroup in the natural Sₘ action is maximal because Sₘ₋₁ is maximal.

One can check the wheel directly on the prefix sector. Collapse a spanning path of the full L-cycle, and use the L-return to remove its remaining arrow. If A is a noncrossing prefix of L, the returns of A and AL⁻¹ now use only A-letters. Each letter occurs once in each family, and their connected incidence graph has m+1 vertices and m edges. Eliminating a leaf at a time kills every A-letter. The same applies to C. The three remaining words give the positive cycle systems W(B),W(AB),W(CB). This explains algebraically how the eight fixed words retain the all-index normal-generation problem. The native calculation also covers permutations outside the prefix sector.

The [regression](verify_wheel_peripheral_quotient.py) compares a direct Schreier presentation for the eight words with the native four-phase tables.

## A positive stock of maximal subgroups at every index

There are at least 16^{m−o(m)} successful, pairwise nonconjugate maximal subgroups counted by Pₘ, already when A=L. Choose B⁻¹ and C independently as noncrossing prefixes of L. The preceding leaf eliminations remove the A and C letters. Each B-letter occurs once in each of W(B) and W(LB). Their incidence graph is connected because the two permutations generate a group containing L. It has m+1 vertices by the prefix equality for B⁻¹, and m edges. Leaf elimination removes all the B-letters independently of C.

To keep the full symmetric image, fix k≥2 and a prime p>k. Give C a forward p-cycle on the first p consecutive sites. Partition the next sites into consecutive intervals of length k with fewer than k leftovers, reserving the last two sites. Choose an arbitrary noncrossing permutation independently on each k-interval and fix the leftovers. Use the last two sites to make C odd, either fixing or exchanging them. The resulting C is still a prefix. Raising C to a multiple of lcm(1,…,k) congruent to 1 modulo p isolates the forward p-cycle. Its numerical translate by one shares p−1 sites with it. The product of the first cycle and the inverse translate is the three-cycle on 0,1,p. Its L-translates have connected support hypergraph since they contain every consecutive pair. Three-cycles on a connected triple hypergraph generate the alternating group on its vertices. Indeed triples meeting an already generated alternating set in two sites adjoin the third. For a one-site overlap, conjugating an old three-cycle by the new triple first supplies a triple with two old sites and one new site. The second new site can then be joined. The initial four-site case consists of two triples sharing two sites and generates Alt₄. Oddness gives Sₘ.

The unique p-cycle of C pins the numerical origin since its support is a specified proper consecutive interval. Thus simultaneous conjugacy removes none of these choices. For m>p+2 there are at least

    Cat(m) Cat(k)^{⌊(m−p−2)/k⌋}

distinct successful maximal subgroups. Taking the lower m-th root limit and then letting k increase gives 16. Conversely in the A=L slice a passing four-phase row forces C≤L by [prefix necessity](four-phases-on-one-fixed-quartet-anchor.md#the-exact-count-with-all-four-phases-free). The resulting positive group is also the stabilizer quotient of the native four-matching table 1,L⁻¹,C⁻¹,B since its fixed prefix pair acts transitively. Its three rows 1,L⁻¹,B must have planar permutation map. Because L is full this gives c(B)+c(LB)=m+1, hence B⁻¹≤L. The whole slice thus has at most Cat(m)² choices before quotienting by conjugacy. Its exact exponential rate in maximal-subgroup classes is 16.

Allowing A to vary gives the stronger unconditional bound **Pₘ ≥ 27^{m−o(m)}**. Take a noncrossing chain B⁻¹≤A≤L and choose C independently as in the full-image construction above. In each A-cycle, B restricts to the inverse of a prefix of the induced cycle. The W(B),W(AB) incidence graph on that cycle is again a tree, so all the remaining B-letters die block by block. For each pair A,B choose the final transposition of C so that sgn(A)sgn(B)sgn(C)=−1. The isolated p-cycle still gives Altₘ, and at least one of A,B,C is odd. This gives Sₘ and retains the origin. Moreover the block-kernel sign vector of T⁻¹q has product −1 because its two L⁻¹ factors cancel in sign at every m. The single-role commutator proof in the wreath-image construction applies unchanged. These examples therefore have the full Sₘ⁴ ⋊ V₄ image on the four blocks. To count the chains, a block of A of size j has Cat(j) choices of the refining B⁻¹ within it. If F(x) counts the chains with the empty one, cutting at the block containing the first position gives F(x)=Cat(xF(x)) and hence F(x)=1+xF(x)³. The exact number of pairs is binom(3m,m)/(2m+1). Consequently, for the same fixed k,p and every sufficiently large m,

    Pₘ ≥ [binom(3m,m)/(2m+1)] · Cat(k)^{⌊(m−p−2)/k⌋}.

The first factor has exponential rate 27/4. Sending k to infinity gives the stated rate 27. All these subgroups pass the full normal-generation test. The construction uses 8m tetrahedra per subgroup, with at most 48 readings per unmarked output.
