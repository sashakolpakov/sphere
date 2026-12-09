# Cutting the Hall recurrence at invariant intervals

In the unrestricted marked Hall family let c be the full successor cycle on d physical sites and let σ be any permutation. Write t=σ²cσ⁻¹, R=ct and η=d+1−c(t)−c(R), with c(p) denoting the number of cycles. The defect η is twice the genus of the connected one-face factorization R t⁻¹=c. Thus η≥0, and η=0 is necessary for a ball. At η=0 the actual completed source group has generators y_j and relations y_{j−1}=y_j y_{σj}, with the predecessor taken around c. [Derivation of the exact group and the rooted normalization](hall-tangle-star-and-near-star.md#one-cyclic-recurrence-for-the-next-construction)

**Every cyclic partition of an Euler-admissible table into nonempty contiguous σ-invariant intervals has at most two parts.** At two parts there is an exact group gluing law. It gives a full ball test from two pairs of integers when the two interval groups defined below are cyclic. One can also insert a reflected interval of any length divisible by six into any permitted gap of an arbitrary successful table without changing its completed group. Some actual balls have no permitted gap at all. These statements concern decomposition of the full permutation and make no assumption on the two meridian indices.

## Exact defect under arbitrary concatenation

Let the k parts be numbered in cyclic order, with heads j_i. Before concatenation, close each interval into its own cycle c_i and write c₀ for their disjoint union. Write t_i,R_i,η_i for the closed tables; their disjoint permutations are t₀,R₀. Set θ=(j₁ … j_k), so c=θc₀. A part is called good at its chosen cut if j_i and h_i=c_iσ_i²j_i belong to the same R_i-cycle. Let g be the number of good parts. Then

    η = Ση_i + 2k−g−gcd(2,g),

including gcd(2,0)=2.

Indeed t=(σ²θσ⁻²)t₀ joins one t_i-cycle from each part, giving c(t)=Σc(t_i)−k+1. The other meridian satisfies R=θφR₀, with φ=(h₁ … h_k). Introduce two serial cuts in each old R-system, first immediately before h_i, then immediately before j_i in chronological order if those sheets coincide. Treat the first type of cut as one port and the second type as a different port, even at the same physical sheet; in that case an intervening path has length zero. A good row has one old circuit touching those ports, on which the first return to this two-port section exchanges them. A bad row has two such circuits, and the first return preserves the port types. Thus 2k−g old circuits touch the section.

In the new system, crossing either cut moves to the same port type in the next row, following exactly the old paths between successive ports thereafter. This is the product θφR₀: after an R₀-step the h-switch acts first and the j-switch acts second. Every k crossings visit every row once. Their return on the two types is a swap if g is odd, the identity if g is even. There are therefore gcd(2,g) circuits touching the section, including when cuts coincide in some or all rows. Serial coincident cuts do not create an empty circuit: an immediate zero-length passage can only go from the first port type to the second, and the next passage traverses an old edge. All untouched circuits persist. Substituting both cycle counts gives the formula.

For k≥3 the extra term is positive. At k=2 it vanishes exactly when both parts are good. Closing either part of any Euler-admissible binary cut therefore yields an Euler-admissible table good at its cut. For a fixed root and a fixed starting gap this permits at most one proper σ-invariant initial segment: two such segments would divide the table into three nonempty invariant intervals. The result includes linear-index meridians and uses no geometric realization of an auxiliary presentation.

## Full group of a binary join

For each proper interval use the group T_i with generators y_j in the interval and relations y_{j−1}=y_j y_{σj} at every site except its head. The two marked elements are l_i=y_{tail(i)} and r_i=y_{j_i}y_{σj_i}. Whenever the binary table has η=0, the exact source group is

    (T₁ * T₂) / ⟪ l₁ r₂⁻¹, l₂ r₁⁻¹ ⟫.

Only the two head relations bridge the intervals, proving the formula. In particular, if the two marked elements freely generate a rank-two free subgroup in each T_i, it is a free product with amalgamation over that free subgroup and cannot be trivial. More generally, if T_i is infinite cyclic with generator z_i and l_i=z_i^{p_i}, r_i=z_i^{q_i} in both parts, the completed source is a ball precisely when |p₁p₂−q₁q₂|=1. Necessity follows by abelianization. At determinant ±1, p₁,q₁ are coprime. Bézout expresses z₁ as a product of powers of z₁^{p₁} and z₁^{q₁}, both powers of z₂ in the joined group. Thus the full group is cyclic, and the determinant kills it. Triviality at η=0 gives a ball by duality, capping and Poincaré.

If both separately closed intervals are balls, their groups T_i have infinite cyclic abelianization. Indeed their presentations have deficiency one and quotienting by l_i r_i⁻¹ gives the trivial group. Orient the abelian group generator so that p_i−q_i=1. The joined integral first homology then has order |p₁+p₂−1| when this is nonzero, and is infinite otherwise. Thus p₁+p₂∈{0,2} is necessary whenever such a join gives a ball. This last necessity alone does not assume that the T_i themselves are cyclic.

## A family of explicit interval replacements

Set σ(j)=L+1−j on an inserted interval of L consecutive sites numbered 1,…,L. Write y₀ for its marked input r=y₁y_L, and y_L for its marked output l. Adjoining the symbol y₀ together with this relation is a Tietze operation on its interval group. From opposite ends the recurrence has the update

    (u,v) ↦ (u v⁻¹, v u v⁻¹),

starting at (u,v)=(y₀,y_L). Indeed a pair of outside relations gives the next variables y₁=y₀ y_L⁻¹ and y_{L−1}=y_L y₁, and the same calculation repeats inward. The update is a free-group automorphism: from the pair (X,Y) recover (X Y X⁻¹,Y X⁻¹). If L=2k, after k updates the two remaining symbols coincide. If L=2k+1, the sole middle relation makes the first symbol the square of the second. These are primitive relations in the two-generator group. Thus the interval group is infinite cyclic in all lengths. The input and output have exponents (A,B) obtained by applying the inverse kth power of the matrix ((1,−1),(1,0)) to (1,1) for even L and (2,1) for odd L. The matrix has order six. Simultaneous sign reversal merely reverses the cyclic generator.

For L divisible by six one has A=B=±1, so this interval transmits **exactly the same group element** to its two ends. The separately closed interval satisfies η=0 since t and R are successive dihedral reflections. Its head and successor lie on the same R-cycle: in the internal labels R=c_i²σ sends 1 to 2 (with the one-site case interpreted separately). It therefore gives a positive, invertible operation at any good gap of any old Euler-admissible table. The binary join still satisfies Euler, and inserting or deleting the reflected interval reproduces the original group by the full gluing law, regardless of whether that group is trivial. At a bad gap insertion of any donor whatsoever as a separate invariant interval cannot give a ball. At fixed old and new degrees, marking the starting site of the inserted interval in the rooted output suffices to delete it, with at most the new degree possible marks when the old root is retained.

There are balls where **every** gap is bad. In native a-coordinates alternate e_i,f_i (i modulo m≥3), put t(e_i)=e_{i−1} and fix f_i. The separated-support noncrossing criterion gives a ball. Conjugating the c-coordinates by σ=t a⁻¹ sends c to a, and the other meridian to aB where B=σtσ⁻¹. This gives R-cycles {e_i,f_i} in these coordinates: B fixes each e_i and sends f_i to f_{i−1}. In the original c-labels R σc⁻¹j = cσ²j, so goodness compares j and σc⁻¹j in their R-cycles. In the native labels this compares k with t a⁻²k, which shifts even row labels by −2 and odd ones by −1. Neither can lie in the original pair. In particular repeated insertions of invariant donor intervals cannot start from these balls. [Separated-support group and Euler proof](separated-support-hall-ball-covers.md)

The cut bound restricts all successful Hall actions, while the interval replacement gives an exact normal-generation certificate on its stated domain. Neither establishes a growth bound for the remaining indecomposable permutations.
