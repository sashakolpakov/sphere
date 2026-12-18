# Exact permutation voltage chains in a subdivided bouquet

Fix a numerical cycle S on d petal indices and k≥2 stages. For each stage j choose an arbitrary permutation σⱼ on the indices. There is one fixed transitive plane anchor on 2kd sites per shore. Among these voltage tuples, the sphere sector is exactly

    K=σₖ⁻¹σ₁ ≤ S⁻¹,    σ₁ ≤ K,
    1=σ₁⁻¹σ₁ ≤ σ₁⁻¹σ₂ ≤ … ≤ σ₁⁻¹σₖ=K⁻¹.

The order is transposition order: F≤G when |F|+|F⁻¹G|=|G|, with |F|=d−c(F). Thus for fixed K every choice of the endpoint prefix and every independent multichain displayed above works. The number is

    ∏_{C a cycle of K} Cat(s) · binom((k−1)s,s)/((k−2)s+1),     s=|C|.

The full count is the sum of these terms over K≤S⁻¹. At full K=S⁻¹ and k=d it has logarithm d log d+O(d). Across all d stages only d−1 transpositions of change are needed. The completely recorded action uses 4kd tetrahedra; it retains all stage assignments including changes on disjoint sets.

## Native action and word reading

On outgoing and incoming sites oⱼ,ᵢ and eⱼ,ᵢ at each stage and index, let E pair corresponding o,e sites. The fixed U exchanges eⱼ₋₁,ᵢ with oⱼ,ᵢ at every j≥2. At the common hub let U send o₁,ᵢ to eₖ,ᵢ and eₖ,ᵢ to o₁,ₛᵢ. This is the ordinary plane rotation for a bouquet of d circuits with k edges each; each circuit bounds its own internal face and their other sides form one exterior face. Equivalently c(U)=1+(k−1)d, c(E)=kd and c(UE)=d+1, and the permutations are transitive. On oⱼ use V=σⱼ and on eⱼ use V=σⱼ⁻¹. The [three positive systems](three-positive-cycle-systems-from-complementary-packet-transports.md) for 1,E,U⁻¹,V are W(V), W(EV), W(UV). Simultaneous relabelling can put the two fixed inverse matchings under a common numerical clock. The permutations preserve the stage and dart-role block system as a whole, giving an imprimitive action for d>1.

The EV digons equate the letter at eⱼ,σⱼᵢ to xⱼ,ᵢ⁻¹, where xⱼ,ᵢ is the oⱼ,ᵢ letter. Then W(V) reduces to the pure cycle families of the σⱼ. For j≥2 the UV circuits at the internal vertices compare consecutive stage arrows: at i the two-step word is xⱼ,ᵢ xⱼ₋₁,δᵢ⁻¹, with δ=σⱼ₋₁⁻¹σⱼ; here the superscript −1 on x denotes its group inverse. At the hub the corresponding word is x₁,ᵢ xₖ,ᴋᵢ⁻¹ and the next index is SKi. The moving row on the fixed named sites recovers every σⱼ by restriction. The connected anchor gives at most 2kd commuting site relabellings, and colour and shore roles add at most 48. The named count divided by 96kd is a lower bound for S₄ₖd.

## All possible voltages

Regard the stage-j arrow at i as running from i to σⱼi. Pure and internal comparisons are closed walks on these d objects. The last pair at the hub runs from i to Ki before the numerical step. Assign each arrow the difference v_[i]⁻¹v_[σⱼi] in free symbols indexed by the K-cycles. All prescribed words telescope, including at the hub because [Ki]=[i]. A passing tuple must therefore preserve each K-cycle at each stage. Its joint orbits are then precisely those cycles, since the generated group contains K. Put o=c(K).

Omit the hub words temporarily. For each adjacent pair of stages, sew the two families of pure polygons and the comparison polygons along the two arrow types. This gives one closed orientable rotation surface per joint orbit of σⱼ₋₁,σⱼ: split each object into two vertices with a matching edge, and take the three edge matchings 1,σⱼ₋₁,σⱼ with the opposite rotations on the two shores. Contract the object-matching edges again. Its Euler sum, with oⱼ orbits and sum of genera gⱼ, reads

    c(σⱼ₋₁)+c(σⱼ)+c(σⱼ₋₁⁻¹σⱼ)−d = 2oⱼ−2gⱼ.

Two consecutive pair charts meet in just the shared stage and its pure polygons, one filled disk per cycle. This description uses only consecutive intersections for attachment: adding the next chart identifies its d objects through the pre-existing shared stage. With one node for each adjacent-chart component and one edge for each middle-stage cycle joining the nodes on its two sides, the resulting graph has o components and cycle rank b=∑₂≤ⱼ<ₖ c(σⱼ)−∑₂≤ⱼ≤ₖ oⱼ+o. Gluing the charts along these contractible components gives the free product of the surface groups on each component and the free groups of the graph components. Finally identifying all d objects to one gives d−o additional free generators. This can be seen by first identifying them within each connected component, then wedging the components at their chosen roots. Thus before the hub rows the rational rank is d−o+2∑gⱼ+b.

There are c(SK) hub words. Their abelianized sum is zero after the pure first and last rows, since each first-stage arrow appears once positively and each last-stage arrow once negatively. Triviality requires

    d−c(K)+2∑gⱼ+b ≤ c(SK)−1 ≤ d−c(K).

The second inequality is the transposition triangle inequality using the full S. Equality forces K≤S⁻¹ and all gⱼ=b=0. Substituting the orbit and genus formulas gives

    c(σ₁)+c(σₖ) + ∑₂≤ⱼ≤ₖ c(σⱼ₋₁⁻¹σⱼ) = (k−1)d+2c(K).

The first two counts sum to at most d+c(K); the consecutive counts sum to at most (k−2)d+c(K). These inequalities are the two paths from σ₁ to σₖ, one through the identity and one through the intermediate stages. Both paths are therefore geodesics, giving exactly the two remaining prefix conditions.

Conversely those geodesics imply preservation of every K-cycle at all stages, by the cyclewise description of transposition intervals. Both bounds on cycle counts are equalities, and the same Euler identity yields 2∑gⱼ+2b=0. The internal chart is simply connected on every K-cycle. All arrow letters in the one-object presentation are then differences of site potentials with one chosen root per K-cycle. Write yᵢ for the potential difference from i to Ki. The W(K) products of the yᵢ telescope, and the hub now imposes W(SK) on these letters. Their incidence graph is connected since K and SK generate S. At K≤S⁻¹ it has d+1 vertices and d edges, so leaf elimination gives all yᵢ=1. The K-cycles exhaust the components, and this kills all site potentials. This proves sufficiency in the full group.

Finally the two geodesic choices separate by K-cycles. The ordinary noncrossing partitions count the first prefix; the noncrossing multichains with k−2 intermediate elements have the displayed Fuss–Catalan count. For instance, the series H for one intermediate refinement sums weights ∏Cat(block size); iterating the first-block decomposition gives H=1+xH^(k−1) for k−2 intermediates. Lagrange inversion gives the coefficients in the formula, also for k=2. The [native verification](verify_bouquet_voltage_chains.py) compares the criterion directly with sphere recognition and checks the counts and retained voltage variation.
