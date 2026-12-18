# One plane permutation map and oppositely paired directed edges

Fix named permutations γ,U on d sites for which (γ,U⁻¹) is a connected plane permutation map. Write S(i) for the γ-cycle of site i. Form the directed graph D with vertex set the γ-cycles and one arc i from S(i) to S(U⁻¹i). The data give D a plane drawing: in the incidence map of the two rotations, replace each U⁻¹-vertex with its directed cyclic polygon and carry the polygon arcs along the incidence bands to the γ-vertices. Each position in the γ-rotation now has an incoming and an outgoing slot.

Let P be any fixed-point-free involution of the d sites. Make H by identifying each arc i with the reverse of arc Pi, including their endpoints. The vertices of H are the orbits of ⟨γ,U⁻¹P⟩. The edges are the P-pairs. In particular H can have loops.

**Sphere test at 6d tetrahedra.** Every P satisfying the following two conditions gives a sphere.

* The permutation map (γ,U⁻¹P) is planar in all its orbits.
* Under D→H, the closed walks in D normally generate the free group of H.

The underlying table records P with at most 144d unmarked ambiguity. The new map has arcs at the old tails and interchanges the heads of each two paired arcs. Both conditions are necessary as well.

## Three packets in the comparison mother

On packets 0,1,2 with d sites each, let a advance all packets with identity coordinates. Let b advance with transports U, V=γU⁻¹, 1, respectively. Let w move backwards with transports 1,P,P from packets 0,1,2 respectively. The moving return on each packet is the identity. The b-return at packet 0 is γ. The old (a,b) anchor is connected by transitivity of γ,U. Its Euler sum for opposite rotations is

    c(a)+c(b)+c(ab⁻¹) = d+c(γ)+c(U)+c(V)+d = 3d+2.

Here c(U)+c(V)+c(γ)=d+2 is exactly the assumed old map equality. The side (a,w) has one orbit for each P-pair and is automatically plane: a restricts to two triples per pair, w to two triples and aw has four cycles on these six sites.

On the b-side, identify the three copies by their w-arrows. The transports of b in these coordinates are PU, VP and 1. Their product around the packets is γ. The three restrictions of bw are 1, UP and VP. As c(w)=d, the b-side Euler equality is exactly the new map equality for (γ,U⁻¹P), orbit by orbit.

In the anchor graph each site i gives three edges from one a-vertex i to the b-vertices S(i),S(U⁻¹i),S(γ⁻¹i)=S(i). The target of the side comparisons has left vertices the P-pairs, right vertices the orbits of ⟨γ,PU⟩=⟨γ,U⁻¹P⟩, and d edges labelled by the returning sites. The three source edges have labels i,Pi,i, respectively. Fold the first and third edges, which are parallel with identical images. Suppress the resulting degree-two source vertices i, orienting their paths from S(i) to S(U⁻¹i). Suppress the degree-two left vertices in the target. The paths indexed i and Pi now map to the same edge in opposite directions. This gives exactly D→H, so the [native normal-generation criterion](splitting-permutation-cycles-in-a-mother-group-chart.md#the-sphere-predicate-and-the-lower-bound) proves the test. The old connected anchor on 3d named sites has at most 3d commuting relabellings. Forgetting the colours and shores costs at most another 48.

## Universality of this single changing map

Start with an arbitrary connected planar anchor α,β on h sites and an arbitrary registration σ. Use d=2h sites in two banks, let U swap corresponding sites, and take γ to act by α in bank zero and β⁻¹ in bank one. The old map (γ,U⁻¹) is connected and planar. Indeed c(γ U⁻¹)=c(αβ⁻¹) and the Euler test reduces to the old anchor test. Pair bank-zero site i to bank-one site σi by P. Now U⁻¹P restricts to σ on bank zero and σ⁻¹ on bank one. Thus the new planarity test comprises exactly the old tests (α,σ) and (β,σ), with both rotations inverted on the latter bank.

The directed graph D has one arc in each direction for each edge of the original anchor graph. Label each P-pair by its bank-zero end. The opposite-source digon at i equates target edge i with target edge σ⁻¹i, read in the same orientation. Imposing all such digons recovers the original graph with edges indexed by σ-cycles. The remaining source loops are precisely the old anchor loops. This identifies the entire filled group on passing planar side charts. Thus a uniform exponential estimate in this single changing map model would imply the unrestricted exponential estimate by the [linear connected-anchor reduction](projecting-blocks-in-the-flag-stabilizer-count.md#reduction-of-the-unrestricted-counting-question-to-partitions). Any superexponential supply here already gives the unmarked sphere lower bound.

## A sufficient loop test and its exact counting limitation

If each P-pair contains at least one loop of D then every edge in the connected H is a loop, and hence H has one vertex. Every one of its free generators is the image of an old loop up to a based conjugation and choice of sign. The sole remaining test is planarity of (γ,U⁻¹P).

For a fixed connected old map the number of these passing matchings is at most Cᵈ. Indeed the new map is connected since its components are the vertices of H. Record its rooted unlabelled plane map with named shores, and mark one representative i per P-pair which was a loop in the old graph. At each γ-vertex record the old incoming slots for these selected loops. Their match to the marked outgoing slots is noncrossing in the doubled cyclic order at this vertex: remove its little open vertex disk from the sphere and the loop cores are disjoint arcs in the complementary disk. The masks and these local noncrossing pairings have exponential inventory in the total number of sites. They recover U⁻¹i for every chosen representative on the new map's own site names. Since PU is known from that map, Pi=(PU)(U⁻¹i) is recovered on all representatives and hence on all sites. Now U=P(PU) is recovered as well. Connectedness of the old chart leaves at most d ways to reinstate the old numeric labels. This argument includes separating loops and parallel arcs with their original occurrences.

The [permutation regression](verify_opposite_plane_pairings.py) builds the full three-packet tables in both the loop test and the universal embedding.

## A fixed product of 3-cycles for the retained rotation

The same test retains the full problem if every γ-vertex has three positions. This uses one uniform substitution for any old diagram. Replace each site i by three sites oᵢ,lᵢ,eᵢ. Let Γ be the product of the disjoint 3-cycles (oᵢ lᵢ eᵢ). Put

    X⁻¹(oᵢ)=o_{U⁻¹i},    X⁻¹(lᵢ)=lᵢ,       X⁻¹(eᵢ)=e_{γi},
    P⁺(oᵢ)=o_{Pi},      P⁺(lᵢ)=eᵢ,        P⁺(eᵢ)=lᵢ.

The components of (Γ,X⁻¹) correspond to those of (γ,U⁻¹): Γ connects the three copies at each i, and X⁻¹ supplies U⁻¹ and γ. The face return ΓX⁻¹ sends oᵢ through lⱼ,eⱼ to o_{γj}, where j=U⁻¹i. The three cycle counts in the Euler formula are therefore d, c(U)+d+c(γ), and c(γU⁻¹). Subtracting the new site count 3d gives the original Euler characteristic. This applies within each component.

After the head swap, X⁻¹P⁺ restricts on old sites to U⁻¹P, and its l,e cycles alternate the two banks around the γ-cycles. Components again correspond to the original ones. Now ΓX⁻¹P⁺ sends oᵢ through lⱼ to o_{γj} with j=U⁻¹Pi, and fixes each eᵢ. The cycle counts are d, c(U⁻¹P)+c(γ), and c(γU⁻¹P)+d. This preserves the new Euler test as well.

In the expanded directed source the vertices are now the old individual site names. Each lᵢ is a directed loop at i, and eᵢ is an arc from i to γi. Pairing these two arcs in reverse identifies i with γi in the target and creates a loop killed by the image of lᵢ. Killing these filler loops for every i leaves exactly H. All old arcs oᵢ run between the old γ-vertices as prescribed. In the source the removed arcs connect all the sites in each old γ-cycle and have trivial target images after the filler loops are killed. Consequently every remaining projected source walk lies in the old image and every old source walk can be read using these connectors. The filled group agrees with the original one.

The enlarged X and Γ depend only on the old chart. Each original P is recovered from the o-bank, and the native three-packet table has 18d tetrahedra. Thus the unrestricted growth question already occurs for oppositely paired arcs of a connected plane graph with exactly three incoming and three outgoing arcs at each vertex in alternating order. One permutation in both planar tests is the fixed product of disjoint triples shown above.
