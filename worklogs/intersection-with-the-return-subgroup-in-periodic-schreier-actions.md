# The column stabilizer and the return subgroup of a repeated packet action

Use right actions, with words read from left to right. Consider a repeated packet pattern in the [four-matching action of the flag mother](normal-generation-on-the-marked-orbits-of-an-interval-exchange.md). Suppose a step of type i always changes column c to cP_i. Suppose that after the first-return prefix test, the remaining presentation has one letter X(i,c) per type and column, with relators exactly the lifts of fixed words r_j at every column. This holds in ordinary periodic interval exchanges with each transported interval contained within a column: the internal phase follows the base exchange and the [marked-orbit calculation](normal-generation-on-the-marked-orbits-of-an-interval-exchange.md#proof-from-the-native-permutation-rows) then supplies precisely these relators. A numerical carry that changes the transport within a type requires its own calculation.

Let F be free on the t packet types and let L be the subgroup **generated** by the r_j in F. Each F-orbit of columns has its own disjoint letters and relators. In one transitive component with n columns, let H be the stabilizer of its root o.

* If L has q orbits on the component, the lifted presentation surjects onto a free group of rank q−1.
* If L is transitive there, the lifted presentation is isomorphic to H / ⟪H∩L⟫_H.

Thus the remaining mother-group test is F=HL and normal generation of H by H∩L in each component. Here H belongs to the auxiliary free group of packet types. Its displayed quotient computes the filled flag stabilizer in Γ = A₄ ∗_{C₃} S₃ in the transitive case.

## Proof on the Schreier graph

Take the directed Schreier graph of F on the columns. For the first assertion give each L-orbit a potential v, setting the root orbit's potential to 1. Map each edge from c to d to v(c)⁻¹v(d). Each lifted relator telescopes. Paths from the root in the connected graph give every potential, proving surjectivity.

For the second assertion choose u_c in L sending o to c, with u_o=1. Its path from o dies in the lifted presentation since it is a concatenation of lifted r_j paths and their inverses. Send the edge X(i,c) to the class of u_c x_i u_{cP_i}⁻¹ in the displayed quotient. Each lifted r_j maps to a loop in H∩L by cancellation. Conversely read a word of H from o as a product of edge letters. Free reductions cancel inverse edge pairs. A loop in H∩L dies by the same concatenation argument, so this map factors through H / ⟪H∩L⟫_H. The two maps are inverse by telescoping and triviality of the paths u_c.

There is also an exact formula for q>1. Pick one representative d_j=o v_j of each L-orbit, with v_1=1. In the jth orbit take u_c=v_j l_c with l_c in L and l_{d_j}=1. Then the full group is the free product

    F_{q−1} * ( H / ⟪ H ∩ v_j L v_j⁻¹ for all j ⟫_H ).

To see this, give the jth orbit a free letter z_j, with z_1=1. In the jth-to-kth transition send the edge X(i,c) to z_j⁻¹ [u_c x_i u_{cP_i}⁻¹] z_k. A lifted relator lies within one orbit and its middle factor is killed. In the inverse direction read H-loops based at o and send z_j to the path v_j from o. Every loop of H ∩ v_j L v_j⁻¹ is v_j followed by an L-loop at d_j and the return along v_j, so it dies. The path of u_c equals the path of v_j in the lifted presentation. These observations give the two identities on generators.

## Extensions of a fixed return action

Fix the actual transitive L-action on n named columns with root stabilizer L₀. Its extensions to F on these same columns are in bijection with index-n subgroups H of F satisfying H∩L=L₀. Indeed the map L₀l ↦ Hl identifies the rooted L-action with the restriction of the right coset action of F: the image already has n distinct cosets. A rooted identification is unique by transitivity. Therefore the exact number passing the lifted group test is

    #{ H ≤ F : [F:H]=n, H∩L=L₀, H=⟪L₀⟫_H }.

For unrooted readings of this fixed labelled L-action, take orbits under its centralizer, which has size at most n.

For a fixed periodic template with t marked starts per column, independently assignable packet permutations, and transitive F-action this gives an exact growth reduction. Call a rooted L-action admissible at degree n if some numbering puts its lifted first return below the reverse numerical cycle. Let h_n maximize the displayed overgroup count over admissible transitive L-actions (zero if there are none). The number of passing named registrations with the switch equal to the first return lies between h_n and Cat(tn) h_n. Indeed each admissible named return has exactly the indicated number of extensions, and its permutation on the tn starts determines the action of every r_j on every column. There are at most Cat(tn) such permutations. A nontransitive L-action has no passing transitive extension by the free quotient above. Thus an unbounded logarithmic rate in this template is equivalent to an unbounded rate of h_n at one admissible subgroup per degree. When the table recovers the column registration up to an exponential factor, such a divergent rate transfers directly to unmarked spheres.

Suppose the image B of L acts regularly. For a passing extension ρ, every element of L₀ fixes all columns, hence lies in ker ρ. Normal generation gives H ⊆ ker ρ. Since ker ρ ⊆ H, the full F-image acts regularly and equals B: both groups have order n. Thus at most n^t extensions can pass at any prescribed regular return action.

If B is abelian and the t base words have exponent matrix of determinant ±1, at most **one** extension passes. The word map on B^t then has an integer matrix inverse. The same uniqueness holds for finite nilpotent B: if two candidate tuples agree modulo a term of the lower central series, their differences are central modulo the next term. The differences of the word values on that central quotient are the exponent matrix applied to the tuple of differences. Invertibility and induction from the abelianization force the tuples to agree in B. No sufficiency for passing is assumed.

In particular any construction producing more than n^t passing completions of one transitive return action must use a return image with a nontrivial point stabilizer. The exact overgroup count above still applies in that case.

## One transitive return action with exponentially many full symmetric extensions

For every prime s put n=8s. One named action of the fixed subgroup L=⟨c,ab,b²a⟩ ≤ F(a,b,c) extends to at least 2^s−2 distinct rooted actions with full image S_n satisfying the mother-group sphere condition. The L-action preserves eight blocks of size s. The construction gives at least (2^s−2)/(48s) unmarked sphere triangulations on 24n tetrahedra, with all named first returns fixed. Paths read a then b in ab. The sign ∘ below denotes function composition.

The six slots in each column have source types c,b,b,b,a,a and target types a,a,b,b,b,c. Their column permutations are P for a, B for b and D for c; match the sites in each interval in order. From the target starts 0,2,5 the slot permutation reads c,b²a,ab and lands at phases 5,0,2 respectively. Set U=B∘P and V=P∘B². For numerical column successor e the return μ on the 3n starts has cycle count c(V∘U∘D), where c counts cycles. Composing μ on the left by the forward cycle on the starts gives e∘D,V,U on the three individual phases. Thus the noncrossing prefix condition is exactly

    |V∘U∘D| + |e∘D| + |V| + |U| = n−1

in transposition length. The lifted singleton words kill all c-letters. The ab words eliminate the a-letters. The b²a words give y_i y_{B(i)} = y_{V(i)}, the entire remaining presentation.

On each eight columns use these lists in the original order 0 to 7:

    U  = (0,1,2,3,5,4,7,6)    V  = (2,3,5,6,7,0,1,4)
    B₀ = (1,4,5,6,7,0,2,3)    B₁ = (7,0,5,6,2,3,1,4).

Both give P∘B²=V for P=B⁻¹∘U. For B₀ the equalities B(i)=V(i) kill letters 2,3,4,5. The equations at 1,0,6,7 kill the others in order. For B₁ the initially killed letters are 2,3,6,7; use the equations at 0,1,4,5. Both choices therefore pass in the nonabelian group.

Take s disjoint copies and choose B independently in each. The cycle of V∘U in each copy is (0,2,5,7,1,3,6,4). Define e by concatenating these lists into one full cycle and D=e⁻¹. We have |U|+|V|=7s and |V∘U∘e⁻¹|=s−1, since the latter cycles the s junction sites. This proves the prefix condition. The L-action is identical for every choice, and is transitive because D is full. Thus these extensions have distinct rooted stabilizers H with precisely the same H∩L.

Number positions consecutively in the e-order. The permutations U,V,D preserve the eight residue classes modulo 8. Comparing e with V∘U gives an s-cycle on a single residue class fixing its complement. Every block system for a group containing e is congruence modulo a divisor d of 8s, since the block through zero is a subgroup in this regular cyclic action. If neither d divides 8 nor 8 divides d, a congruence class meets both the support of the s-cycle and its complement. Preservation would require the movement by 8 (up to sign) to be zero modulo d, a contradiction. Since s is prime, the remaining proper candidates are 2, 4 and 8. In e-order the images of the eight positions under B₀ and B₁ are

    (4,2,0,5,7,6,1,3),   (3,2,5,7,0,6,4,1).

Each violates congruence modulo 2 and modulo 4. For a nonconstant choice the images of position 0 modulo 8 have two different residues. The F-action is therefore primitive. It contains a prime s-cycle fixing 7s points and the odd cycle e, so its image is S_n. [Jordan's cycle theorem, stated in Jones, Theorem 1.1](https://www.cambridge.org/core/journals/bulletin-of-the-australian-mathematical-society/article/primitive-permutation-groups-containing-a-cycle/BBF3021D8434AD2C0BB0D3D6CE637008)

An isomorphism between these extensions centralizes e and the single-residue s-cycle. Every permutation commuting with e is a power of e, and preserving the support of the s-cycle restricts it to a power of e⁸. Conversely e⁸ rotates the s copies and commutes with U,V,D. Each nonconstant binary sequence has orbit size s for prime s. Thus exactly (2^s−2)/s conjugacy classes occur among these full-symmetric column actions.

The native table uses two copies of the 6n sites on each of its two shores. There are at most 48 readings of colours and shore. Each reading recovers the numerical cycle and both partitions on it with their correspondence. The source singletons identify the columns. Each singleton is the common start of a source column c,b,a and target column a,b,c. The interval correspondence therefore recovers the three transports on the columns without choosing an origin. This proves the unmarked count.

[Verification of the two registrations, site returns, filled group and numerical block systems](verify_fixed_return_symmetric_extensions.py). A different [two-type construction](split-registrations-at-one-noncrossing-interval-return.md) also gives exponential multiplicity at fixed returns.

## An upper bound for all completions of the six-slot words

Put T=V∘U. In the prefix equality above the sum of the terms containing D is at least |T∘e⁻¹|, and |U|+|V| is at least |T|. Their lower bounds sum to at least n−1. Equality forces |U|+|V|=|T| and T below e. Both U and V are below T. Their joint orbits are the cycles of T: both preserve the cycles, and their product runs around each. On a cycle of size h the two restricted lengths sum to h−1, by additivity and the triangle inequality on each restriction.

After the singleton c words die, apply the free-quotient argument to the remaining words ab,b²a. Passing forces P and B to preserve each orbit of U,V. On such an orbit U=B∘V∘B⁻², so c(U)=c(V∘B⁻¹) and c(V)+c(U)=h+1. The permutations B,V generate U,V among their words and act transitively. The permutation Euler inequality gives

    c(V) + c(B) + c(V∘B⁻¹) ≤ h+2.

Thus B is a full cycle and V is below B. Up to relabelling at most Cat(h) such pairs (B,V) exist, by fixing the full cycle first. The pair determines U. Identifying its transitive U,V action with the prescribed one takes at most h choices. At one fixed return action there are therefore at most the product of h Cat(h) over its T-cycles passing completions, hence at most 8^n. This estimate uses the particular two-word equation; the overgroup formula above allows arbitrary base words.
