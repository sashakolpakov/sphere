# One matching on regular octagons in a three-block action of the flag mother

Let Γ=⟨x,y,z | x³=y²=z²=(x⁻¹y)³=(x⁻¹z)²=1⟩=A₄ ∗_{C₃} S₃. Both growth questions reduce to a fixed three-sheet block action with one variable perfect matching.

On k sites fix two involutions a,t in regular D₈ orbits of size eight. Their edges alternate on each octagon. Choose a fixed-point-free involution b commuting with a, with ab also fixed-point-free. Equivalently, pair the k/2 two-point a-orbits and choose one of two equivariant identifications on each pair. Require ⟨a,b,t⟩ to be transitive. Work in the fixed group

    K=⟨a,b,t | a²=b²=t²=(ab)²=(at)⁴=1⟩=V₄ ∗_{C₂} D₈.

With J the stabilizer of a site, require the based first returns of the single word v=b t a b t to normally generate J inside J. Let D_k count the passing matchings up to the centralizer of a,t. Then

    S_N ≤ 24 D_{96N},       D_k ≤ 6 S_{k/4}.

Every native input of N sphere tetrahedra with degree multiplicities e_j has a record with the following v-cycle counts (add overlapping terms):

    12N cycles of length 2,   16N cycles of length 3,   4e_j cycles of length j for each j.

## Why the three blocks retain the full problem

Subdivide the input once barycentrically. In each complete flag of the subdivided table record the global ranks of its four ordered vertices. Divide the global ranks into {0,2} and {1,3}. Their positional partition is one of the three ways of dividing four flag positions into unordered pairs. With x=r₀r₁, y=r₀r₂, z=r₀r₃, the induced x is a 3-cycle. The double transposition y acts trivially, while z acts as a transposition because crossing a facet by r₃ preserves the four global ranks in order. Label the blocks 0,1,2 with x advancing and z negating. The 288N even flags of the subdivision give k=96N letters in block 0.

The stabilizer H of block 0 in Γ is V₄*C₂. Both finite factors act transitively on the three block labels with stabilizers V₄ and C₂, and their common subgroup ⟨x⟩ acts freely and transitively. The quotient of the amalgam tree by H has one edge with trivial edge group. Put y_i=x⁻ⁱyxⁱ, a=y₀, b=y₁ and t=z in H. Then y₂=ab in the Klein four subgroup. In the coordinates xⁱ from fibre zero, z sends i to −i with transport t, and y preserves i with transport y_i. The native edge word w=yz has first return u=at on block 0 and v=b t (ab)t on block 1 after two steps. Each w-cycle over blocks 1 and 2 has one v-cycle.

The fixed grade for w consists of flags whose edge endpoints have rank pair {0,2} or {1,3}. Each kind supplies 6N edges of degree four, accounting for all 24N cycles of u of length four. Each remaining native edge of degree 2d contributes two v-cycles of length d. Rank pair {1,2} gives 6N degree-four edges, and {0,3},{2,3} together give 8N degree-six edges. Both new edges over an original edge of degree j have degree 2j and rank pair {0,1}. This proves the displayed counts.

All u-returns are lifts of u⁴. Their based loops kill the full kernel of H→K inside the preimage of J, because the conjugate of u⁴ by any access path is a based return. Freeness on the finite factors of Γ is equivalent to V₄ acting freely on the fibre and t acting freely there. Together with uniform period four for at this is equivalent to V₄ and D₈ both acting freely: each reflection of D₈ is conjugate to a or t and every nonidentity rotation acts freely. This proves the one-word test using the [native stabilizer criterion](mother-group-permutation-coordinates.md#the-exact-sphere-subset).

Conversely any such K-action induces from H to a transitive Γ-action on 3k even flags. The native criterion gives an oriented sphere with k/4 tetrahedra for every pass. At most three H-conjugacy classes merge to a Γ-conjugacy class since H has index three, and orientation costs at most two. This proves the upper comparison. The subdivision construction records all input spheres, and one assignment of the four ranks on a chamber, with at most 24 choices, recovers the unsubdivided table. This proves the lower comparison. The [verifier](verify_one_matching_in_the_three_block_flag_mother.py) traces both returns and their complete cycle counts on four native tables.

## One profile with all periods prescribed

Use the [unmarked four-degree family](one-prescribed-schreier-pair-for-each-sphere-size.md) as input. For m=18016n−16 and its multiplicities e₄,e₅,e₆,e₉ the k=96m sites then have fixed v-cycle partition

    2^{12m} 3^{16m} 4^{4e₄} 5^{4e₅} 6^{4e₆} 9^{4e₉}.

All matchings in this family factor through K/⟪v¹⁸⁰⟫. The number of passing classes within this single sequence has a uniform exponential upper bound in n if and only if unrestricted S_N is exponentially bounded. Unbounded logarithmic count per n in either model implies it in the other. The relabelling group of the fixed octagons is D₈ wr S_{k/8}, of order 8^{k/8}(k/8)!. A commuting permutation of a transitive action fixing one site is the identity. Thus dividing the labelled success count by this order gives the class count within a factor k.
