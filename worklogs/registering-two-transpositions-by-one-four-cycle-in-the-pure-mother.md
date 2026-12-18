# Registering two transpositions by one four-cycle in the pure mother

In the [paired-factor construction](splitting-a-commutator-return-in-the-five-generator-mother.md) a tree edge and a star edge share one generator. Its disjoint transpositions can be registered by taking the square of one four-cycle. The fixed mother F(P,Q) stores every such registration on four cosets per pair. Here is its exact normal-generation test.

Let T be a tree with k≥1 edges. At edge i distinguish ends Aᵢ,Bᵢ. Let q give a cyclic order to the ends incident at every vertex. Take another 2k cosets Sᵢ,Zᵢ and a full cycle b on the edge indices. Define

    P = ∏ (Sᵢ Aᵢ Zᵢ Bᵢ),
    Q|{Aᵢ,Bᵢ} = q,       Q(Sᵢ) = S_b(i),       Q(Zᵢ) = Zᵢ.

P² interchanges the tree ends and also the corresponding star slots. The Q-cycle on S records the star order. Connectivity of T gives transitivity. The two banks form a block system: Q preserves both and P exchanges them. Passing means that the returns of P,Q,[P,Q] normally generate the point stabilizer. Each passing class gives a sphere with 96k tetrahedra by the [pure-mother transfer](origami-sphere-lifts-on-one-four-cube-base.md).

Let p and t be the permutations of the edge indices obtained by deleting respectively all B and all A ends from the vertex cycles of q, omitting empty cycles. Write |f|=k−c(f). The action passes **if and only if** both conditions hold.

1. At each vertex of T its ends are all A or all B.
2. Both p and t are on a shortest transposition path from the identity to b. Equivalently, |p|+|p⁻¹b|=|t|+|t⁻¹b|=k−1.

The number of passing records with an indicated first star site is between Cat(k) and Cat(k)², allowing the tree and its rotations to vary. The four-cycles retain the complete registration at linear cost. The second condition restricts which orders pass.

## The two return families

First impose the returns of P and Q. The resulting incidence graph has a vertex for each P-cycle and Q-cycle, and an edge for each coset. The A,B incidences give T subdivided at the P-vertices. The Z incidences are leaves. Contract this tree. Two vertices and k edges remain. Orient the edges uᵢ from the contracted vertex to the clock vertex. Choosing one as a tree edge leaves the free group of rank k−1. A Q step at Sᵢ contributes uᵢ u_b(i)⁻¹. Other Q steps have trivial weight. A P step stays at its P-vertex.

A commutator circuit alternates a negative Q step on one bank with a positive Q step on the other. Start with a positive step on Sᵢ. The next index in this bank, before skipping Z sites, is obtained by applying b extended by the identity on Z and then the inverse tree rotation under Sᵢ↔Aᵢ, Zᵢ↔Bᵢ. Deleting Z gives successor r=p⁻¹b on S. On each r-cycle the word is the product of uᵢ u_b(i)⁻¹ in that cyclic order. Circuits missing the S sites have trivial weight. For the other family start with a negative step on Sᵢ. The positive tree step now uses the opposite ends. The next S index is t b⁻¹(i). Thus the same rule applies with b replaced by b⁻¹ and p by t⁻¹.

In each family the abelianized rows sum to zero. The first contributes rank at most c(p⁻¹b)−1≤|p| by the triangle inequality. The other contributes at most c(t b⁻¹)−1≤|t|. Each vertex contributes one cycle of p or t if monochrome and two if mixed. Thus

    |p|+|t| = k−1 − #{vertices incident to both kinds of end}.

For k−1 independent rows every inequality must be equality. This proves both necessary conditions.

## Nonabelian sufficiency

Consider the first family and set r=p⁻¹b. At a geodesic equality the incidence graph of the cycles of p and r on k letters is a tree. It is connected since pr=b, and c(p)+c(r)=k+1. Put eⱼ=u_p(j)⁻¹ uⱼ, a loop based at the clock vertex. For each p-cycle these loops multiply to one in reverse p-order by telescoping. A return word on an r-cycle is a cyclic product of uᵢ u_p(r(i))⁻¹. Changing its starting point makes it the product of the eⱼ on that cycle in forward r-order. Consequently every leaf of the incidence tree forces its unique incident eⱼ to be one. Delete its edge and continue. Conversely imposing eⱼ=1 gives every row. Thus the first family identifies the u's precisely within each p-cycle. Applying the argument to b⁻¹ and t⁻¹ identifies the u's within each t-cycle. Under condition 1 the incidence graph of p and t is T, so all u's become equal. The entire filled stabilizer is trivial.

Each geodesic p corresponds to a rooted plane tree with k edges via the incidence rotations of p,p⁻¹b. Thus there are Cat(k) choices. At success the cycles of p and t are the two types of vertex and edge i joins the two cycles containing i. This reconstructs T, its rotations and end names. Conversely take any geodesic p and set t=p⁻¹b. The incidence graph is a tree, both permutations are geodesic to b, and this gives a passing record. Once the first star site is specified in (P,Q), its Q-cycle gives the ordered Sᵢ, and P reads Aᵢ,Zᵢ,Bᵢ from each. Thus there are at least Cat(k)/(4k) passing simultaneous-conjugacy classes even after forgetting all roles.
