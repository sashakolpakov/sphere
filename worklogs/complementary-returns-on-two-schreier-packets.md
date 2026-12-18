# Killing a free edge-return quotient by changing the backward transport

Use the flag mother group Γ = ⟨A,B,T | A³=B³=(AB)²=T²=(AT)²=1⟩. For a point stabilizer H write D for the normal closure in H of the based returns of B⁻¹T. The [flag criterion](mother-group-permutation-coordinates.md#the-exact-sphere-subset) says H/D=1 is precisely the sphere sector. We use its [four-matching coordinates](splitting-permutation-cycles-in-a-mother-group-chart.md#the-sphere-predicate-and-the-lower-bound) to compute this quotient. The coordinate permutations act on one shore of a four-coloured table. The Γ-action has 12 flags per tetrahedron.

**Proposition.** For every r≥1 there is a fixed connected anchor on two packets of 3r sites each and a fixed forward transport p with the following properties. The reverse transport p⁻¹ gives H/D free of rank r. There are 2ʳ explicit reverse transports τ giving H/D=1 at the same degree. The named tables have 12r tetrahedra. Forgetting all names leaves at least 2ʳ/(288r) classes.

Write (f,g) for the permutation taking site i of packet zero to site f(i) of packet one and site j of packet one to g(j) of packet zero. Products act from right to left. The coordinates and matchings are

    a=(1,α),    b=(ζ,ζ⁻¹),    w=(p,τ),
    matchings 1, ab⁻¹, a, aw.

On the 3r coordinate names take triples Aᵢ,Bᵢ,Cᵢ. Set Q=∏(Aᵢ Bᵢ Cᵢ), S=(A₁ … Aᵣ), ζ=S Q, p=S Q⁻¹, α=∏(Aᵢ Bᵢ) and q=ζ⁻¹p=Q. Both ζ and p are full cycles. The ζ-order is the concatenation Aᵢ,Bᵢ,Cᵢ and the p-order is the concatenation Aᵢ,Cᵢ,Bᵢ. Independently in each triple choose τᵢ=(Bᵢ Cᵢ) or (Aᵢ Cᵢ), and put τ=∏τᵢ.

## The permutation equalities

Write c for number of cycles and o for number of joint orbits. A pair x,y passes its rotation test when c(x)+c(y)+c(xy)=d+2o(x,y) on d sites. The anchor uses a,b⁻¹. It is transitive since a⁻¹b acts on packet zero by the full cycle ζ and a exchanges packets. Here c(a)=2r, c(b)=3r and ab⁻¹ restricts to αζ and ζ⁻¹. The disjoint transpositions of α are noncrossing in ζ, so c(αζ)=r+1. The cycle sum is 6r+2.

Put u=τp. The w-cycles correspond to u-cycles by their packet-zero sites. The packet-zero parts of the (a,w) orbits are the orbits of α,p,u, since a², a⁻¹w and w² generate the packet-preserving action there. In particular (a,w) is transitive. The restrictions of aw are αp and τ. Thus c(aw)=r+1+2r by the noncrossing α-pairs in p, and c(w)=c(τp)=r+1 by the noncrossing τ-pairs in p. The a-side sum is 6r+2.

The packet-zero parts of the (b,w) orbits are the orbits of q,u, since b²=1 and b⁻¹w restricts to q. On the two packets bw restricts to q and ζτ. In each triple τQ⁻¹ is a transposition containing τAᵢ. Multiplication by the cycle τSτ⁻¹ joins these transpositions into a single 2r-cycle of u, leaving one singleton in each triple. The rotations q,u therefore generate a transitive action on the coordinate names. The τ-pairs are also noncrossing in ζ, giving c(bw)=r+(r+1) and the b-side sum 6r+2.

The reference τ=p⁻¹ has u=1. Its a-side is transitive with cycle sum 6r+2, since c(aw)=(r+1)+1. Its b-side has r orbits and c(bw)=c(q)+c(ζp⁻¹)=2r, giving cycle sum 6r+2r. Thus the same normal-closure formula applies to both choices.

## The two nonabelian quotients

Let L have one edge per named site, incident to its a-cycle and b-cycle. Form I by identifying all edges of L in each w-cycle together with their endpoints. Its two vertex sets consist of the (a,w) and (b,w) orbits. The [normal-closure formula](splitting-permutation-cycles-in-a-mother-group-chart.md#the-sphere-predicate-and-the-lower-bound) identifies H/D with the free group of I modulo the normal image of the closed walks of L. Write E(j) for the edge of I named by the u-cycle of j. A site j of packet one has label E(p⁻¹j).

Every b-vertex has degree two. Its path indexed by j goes from the α-cycle of j to that of ζj, with image E(j) E(q⁻¹j)⁻¹ since p⁻¹ζ=q⁻¹. The source after suppressing b-vertices is therefore the directed ζ-cycle with Aᵢ and Bᵢ identified for each i. The arc j=Aᵢ is a closed walk and imposes E(Aᵢ)=E(Cᵢ).

For a selected τ, I has one vertex on each shore. One of Aᵢ,Cᵢ belongs to the large u-cycle and the other is the singleton in its triple. The r displayed equalities therefore identify every edge with the large-cycle edge. The free group of the resulting single edge is trivial. This proves H=D for all 2ʳ choices.

For τ=p⁻¹, I has one a-side vertex and r b-side vertices. Each b-side vertex receives three parallel edges Aᵢ,Bᵢ,Cᵢ. After imposing the r equalities it receives two. Deleting the r source loops j=Aᵢ leaves a single circuit through the merged Aᵢ,Bᵢ vertices and the Cᵢ vertices. Thus the r loops and a complete ζ-tour suffice up to normal closure. The three factors of that tour in triple i are

    (E(Aᵢ) E(Cᵢ)⁻¹)(E(Bᵢ) E(Aᵢ)⁻¹)(E(Cᵢ) E(Bᵢ)⁻¹).

They cancel after E(Aᵢ)=E(Cᵢ). The remaining graph has 2r edges and r+1 vertices, hence H/D≅Fᵣ. More generally, for this p and any τ passing the two rotation tests, the same cancellation proves that H/D is free of rank

    o(u, all the individual transpositions (Aᵢ Cᵢ)) − o(u,Q).

Indeed the first term counts the edges after imposing the equalities, and the second counts the right vertices. The left vertex is unique because p is a full cycle. This provides a permutation-only test for every backward transport in this model.

Any equivariant relabelling of a transitive anchor is determined by one site image, giving at most 6r possibilities. A connected unmarked table admits at most 24 choices of colour names and two shore choices. This gives the stated loss. Furthermore, for any p and τ over the displayed fixed α,ζ the source graph L has only one independent circuit after its parallel edges are merged. The [digon inventory bound](surplus-after-equalizing-parallel-schreier-edges.md) bounds all successful choices over this anchor by exp(O(r)). A faster-growing construction must change the fixed rotations as well. The [verifier](verify_complementary_packet_returns.py) constructs the native tables directly.
