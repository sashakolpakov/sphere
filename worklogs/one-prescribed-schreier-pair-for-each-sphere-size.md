# A single prescribed Schreier pair for each input size

For n≥2 set m=18016n−16. Prescribe the following edge degrees for the [order-three conjugator model of Γ=A₄ ∗_{C₃} S₃](order-three-conjugators-at-fixed-edge-degrees-in-the-flag-mother.md).

| degree j | 4 | 5 | 6 | 9 |
|---|---:|---:|---:|---:|
| multiplicity e_j | 14504n+4 | 2720n+16 | 2624n−32 | 2304n |

Write δ_n for this partition of 6m. It prescribes B_n,R_n on 36m letters before any choice of input. The three grades consist of regular S₃ graphs, regular A₄ graphs, and alternating circuits of lengths 8,10,12,18 with the indicated multiplicities. Fix any labelling of the disjoint copies. Only A varies. In particular ABA⁻¹=R_n fixes [A,B_n]=R_n B_n⁻¹ as a literal permutation. Every candidate satisfies A³=B_n⁶=[A,B_n]¹⁸⁰=1.

Let C_n count the orbits, under C(B_n,R_n), of those A satisfying A³=1 and AB_nA⁻¹=R_n for which ⟨A,B_n⟩ is transitive and the based A,B_n,[A,B_n] returns normally generate the point stabilizer in the free two-generator group. If g_n counts unmarked one-vertex spheres on n tetrahedra, then

    g_n ≤ C_n ≤ 2 S_m.

The construction gives at least g_n different unoriented spheres with this one profile. By the [one-vertex equivalence](../sphere-reduction.md#starting-from-generalized-face-pairings), this single explicit sequence tests both alternatives for unrestricted S_N. In the probability normalization of the conjugator model the superexponential alternative is equivalent to unbounded m p_{δ_n}^{1/m}.

## Direct subgroup statement in the mother

With the flag names x,y,z used in the conjugator model, Γ has presentation

    ⟨x,y,z | x³=y²=z²=(x⁻¹y)³=(x⁻¹z)²=1⟩.

Put w=yz and Γ₁₈₀=Γ/⟪w¹⁸⁰⟫. Equivalently C_n counts conjugacy classes of index-12m subgroups H of this one fixed quotient with the following properties on Γ₁₈₀/H.

* The A₄ and S₃ factors of Γ act freely.
* The cycle partition of w is exactly 4^{2e₄} 5^{2e₅} 6^{2e₆} 9^{2e₉} with the displayed multiplicities.
* The based first returns of w normally generate H inside H. Explicitly take h⁻¹wʲh for the j-cycle through hH and use one representative per cycle.

The native x,y,z action is the restriction to a grade after identifying the other two grades by A. A physical edge contributes two w-cycles. Passing from Γ to Γ₁₈₀ loses no actions at this profile, because every cycle length divides 180. It also preserves the filled stabilizer: every conjugate of w¹⁸⁰ in the preimage of H is a power of a based first return. Thus both the full based test and the correspondence of subgroup classes carry over. This gives the same growth equivalence using one peripheral word in a fixed presentation.

## Counting the four multiplicities

Use the [four-degree construction](../bounded-edge-retriangulation.md#a-smaller-fixed-quotient-and-preservation-of-a-knot). For an input with n tetrahedra and v vertices put P=sd²(T). One subdivision sends (n,v) to (24n,4n+2v) since there are n+v edges and 2n faces. Thus P has M=576n tetrahedra, V=104n+4v vertices and E=680n+4v edges. It is simplicial. Its edges have even degrees k≥4 since each edge link is a simplicial circle alternating in the two unused barycentric colours. Their sum K is 6M.

On the dual k-gon of each edge use the inner k-gon and triangulated annulus of the cited construction. Triangulate the inner polygon by alternately removing the two ends of an interval. Its diagonals form a path on k−2 vertices. Thus 2 vertices meet no diagonal, 2 meet one and k−4 meet two. The disk has 3k−2 triangles and 4k−3 internal edges including the sides of the inner polygon. After coning from both sides its internal edges all have degree four. The two copies of radial edges ending at inner vertices contribute 4,4,2(k−4) edges of degrees 4,5,6. Old dual edges have degree six and number 2M. Radial edges ending at old dual vertices have degree nine and number 4M. Summing gives

    e₄=4K+E,     e₅=4E,     e₆=2M+2K−8E,     e₉=4M,
    m=6K−4E.

At v=1 these give the table. At arbitrary v the constants +4,+16,−32,−16 in e₄,e₅,e₆,m are multiplied by v.

## Unmarked inverse

The graph of degree-nine edges and their endpoints is exactly the vertex–tetrahedron incidence graph of P. On the tetrahedron side its degree is four. On the vertex side its degree is at least eight: a vertex link in P is a simplicial 2-sphere balanced in three colours. Each colour occurs at least twice because every edge in the other colours belongs to two distinct triangles. The number of link triangles is at least 2·6−4=8. Hence the sides are intrinsic. The degree-four vertices give the four-element vertex sets of the tetrahedra of P, which reconstruct P because it is simplicial.

One can invert both barycentric subdivisions with at most 24² readings by propagating ranks from one chamber. For a one-vertex input with n≥2 the rank assignments are unique. In P the class sizes are 4n+2,28n+2,48n,24n in rank order, the simplex counts of sd(T). In sd(T) they are 1,n+1,2n,n. All four sizes in each list differ. A rank assignment is determined up to one global permutation by chamber connectivity, and the counts select that permutation. The [ranked flag inverse](../bounded-edge-retriangulation.md#recovery) recovers the original face pairings even for identified simplex occurrences. Nonisomorphic one-vertex inputs therefore give different unmarked outputs. The upper inequality follows because C_n counts the oriented spheres of this profile by the conjugator theorem.

## Independent choices at this same pair

Rotate the zigzag in each inner k-gon by each of the k cyclic shifts. Its two ears are distinguished as an unordered pair, so at most two shifts preserve the triangulation. Choices at distinct polygons are independent and keep all four degree counts.

Each inner vertex is adjacent to the two recovered ball centres at the ends of its primal edge. These specify its polygon in the simplicial P. Its two adjacent old dual vertices then specify its position uniquely within the polygon. An output isomorphism inducing the identity on P thus preserves every chosen diagonal. Identifications among the choices cost at most |Aut(P)|, which is at most 24n on the one-vertex stock: the intrinsic ranks just recovered give the original flag action and an automorphism is determined by the image of one original flag.

For one subdivision of t tetrahedra the edges have degrees 4 repeated 18t times, 6 repeated 8t times and 2d_e twice per original edge e of degree d_e. The rank pairs (0,2),(1,2),(1,3) each supply 6t degree-four edges. The pairs (0,3),(2,3) each supply 4t degree-six edges. The pair (0,1) supplies the two ends of each old edge. Applying this twice, the degrees in P are 4 repeated 432n times, 6 repeated 192n times, 8 repeated 36n times, 12 repeated 16n times and 4d_e four times per original edge. The product of k/2 over the polygons for a one-vertex input is therefore

    2^{524n+4} 3^{208n} ∏_e d_e⁴.

The number of unmarked spheres over the single prescribed conjugator model is at least

    (2^{524n+4} 3^{208n}/(24n)) ∑_{one-vertex T on n tetrahedra} ∏_{e in T} d_e⁴.

Consequently liminf C_n^{1/n} ≥ 2^{524}3^{208}·11.6945 using the [one-vertex lower rate](unrestricted-sphere-ratios-from-pillows-and-stellar-centres.md#combined-lower-bound). Here n is input size and m=18016n−16 is the output size. The proof supplies an exponential stock for a single fixed pair. Unbounded log C_n/n is the remaining estimate.

The [verification](verify_single_flag_profile.py) builds all output simplices, counts incidences of every edge and face, and reconstructs every tetrahedron of P from the degree-nine graph. One one-vertex and one five-vertex input give 18,000 and 90,000 output tetrahedra respectively.
