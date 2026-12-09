# Expanding Borromean Schreier covers at linear sphere cost

Use the four-corner chart with transports P,P,S,Q on s sheets. For its degree-16s Borromean cover E the following are equivalent.

1. The quotient of π₁(E) killing every full peripheral subgroup is trivial.
2. The four-coloured table with matchings I,P,Q,S triangulates S³.
3. E admits a sphere Dehn filling.

Every successful E has a sphere filling with a whole ambient mesh of size O(s). The first two conditions are equivalent by truncation and duality. Any sphere filling implies the first by van Kampen. The implication from the first to an actual filling of E uses the fixed marked comparison below. [Native table proof](sphere-tables-from-peripheral-quotients-of-four-corner-covers.md)

## The fixed comparison and its finite covers

At s=1 meridian-fill all eight cusps above the first two Borromean components. Above the third, fill rectangles 01,10,11,12,21,03 along the lifted longitudes and 02,13,31,33 along meridians. Leave 00,20,22,23,30,32 open. Call the result W. Let D₀ be the hyperbolic double of the native two-tetrahedron table. Filling its six β slopes restores the double of its dual handlebody, the connected sum of three copies of S²×S¹. A marked PL homeomorphism takes W to D₀ and its six retained meridians to the six β slopes up to permutation and signs. After peripheral-chain-preserving PL moves on the source, an exact comparison of the 16-tetrahedron tables gives 64 combinatorial isomorphisms, 32 preserving all six slopes. Each witness can be checked directly on affine face maps and integral cusp chains. The volume calculation is unnecessary for this comparison. [Lifted peripheral chains and basis transport](exact-borromean-441-cover-and-rectangle-slope-transfer.md) · [Target and comparison](verify_native_two_chamber_shadow_target.py) · [Marked certificate](native-two-chamber-shadow-transfer-certificate.json)

All source sheet actions factor through the free group obtained by filling W along its retained meridians. To see this, first restore all third meridians before the six helper surgeries. This gives the double of the K₄,₄ graph handlebody. The five ordinary longitude surgeries eliminate five pivot generators. The sixth identifies the R- and P-edges and eliminates R. Geometrically cancel the sixth against the R-edge first, then the five ordinary ones in reverse triangular order. Every later curve avoids the earlier belt sphere. The outgoing four-dimensional handlebody has rank three; inclusion of its boundary induces an isomorphism on π₁. Its three generators are precisely the free generators through which the prescribed sheet action factors. The retained longitudes read the six native word families. [Elimination and rectangle table](four-corner-borromean-voltages-contain-native-face-presentations.md)

Thus E partially fills to an ordinary degree-s cover of W extending across the retained meridian fillings. Under the marked comparison it is a cover of D₀ induced from its β-filled free group. Every such cover is D(T′) for some transitive native table T′, by lifting the four matchings of the graph blocks. An automorphism of the rank-three free group merely reindexes its actions.

Killing all peripheral groups of the partial cover gives the same group as killing all peripheral groups of E: kill the retained meridians first to obtain the index-s subgroup of the rank-three free group, then kill the six families of native longitude elevations. If this group is trivial, the truncated manifold of T′ is simply connected, so T′ triangulates the sphere. A native spanning-tree filling on D(T′) now gives an actual sphere filling of E. [Spanning-tree fillings](../mirrored-link-surgery-graph-count.md)

The helper slopes lift from a fixed collection extending unbranched, with total mesh cost O(s). On the remaining cusps each β has bounded length, and each lifted α has length bounded by a constant times its cycle length. Summing over six base cusps costs O(s). The fixed marked homeomorphism has finite PL complexity, so its charts also lift at O(s) total cost.

## Expansion and simultaneous peripheral profiles

Every uncoloured sphere table has a recoverable expanding honest sphere enrichment of linear size. Barycentrically subdivide this honest sphere once, colour by dimension and gauge the first face matching to the identity. The coloured order complex recovers the honest sphere exactly. This gives a successful triple above. The derived tetrahedra in each old chamber form a bounded connected cluster, with every old dual adjacency retained. The new dual therefore still has uniform expansion. Contracting the first perfect matching retains expansion on unions of matched pairs and gives the sheet graph with P,Q,S edges. [Expanding enrichment](expanding-sphere-enrichment.md)

The K₄,₄ cover has an eight-vertex tree in every sheet, with each P,Q,S adjacency represented between sheets and only boundedly many extra edges per sheet. It inherits uniform expansion. The Schreier graph of the two order-four generators has the edges of this graph as vertices, with consecutive edges at each graph vertex joined in a 4-cycle. This replacement preserves uniform expansion. For instance insert a centre in each 4-cycle and join it to its four representatives. The augmented graph contains the subdivided incidence graph. Each passage between two representatives via a centre can also be replaced by at most two cycle edges, with bounded congestion. This gives expanding, sphere-fillable Schreier actions over a fixed Borromean base.

Distinct sphere inputs give distinct coloured order complexes and hence distinct simultaneous-conjugacy classes. Passing to conjugacy in C₄*C₄ costs at most 16. Forgetting the hyperbolic exterior's covering projection costs O(s²). There are at most p(s)⁶ complete cusp profiles since the words only use the six pair-return cycle partitions and identity, while the first two cusp families have fixed lattice types. Here p(s)=exp(o(s)). The cusp count is 16s plus the number of edges of the native table plus c(P)+c(Q⁻¹S), by the rectangle table. For a sphere with V native vertices this is 18s+V+c(P)+c(Q⁻¹S).

Thus superexponential sphere growth is equivalent, at linear size scale, to superexponentially many expanding sphere-fillable covers in this specific family. A single complete peripheral profile per degree would suffice. In reverse, use the at-most-48 coloured readings of a native sphere table. Even if counting exterior types alone, the arithmetic projection bound loses only a polynomial. The missing estimate is the number of successful three-permutation classes. [Unmarking bound](forgetting-the-borromean-cover-map-costs-quadratically.md)

## Independent all-degree audit

The transfer passes for every s once the fixed marked PL comparison is
supplied; it is not an extrapolation from the degree-16 example. In
particular, the meridians of the longitude-filled helper components must
not be silently discarded. After the retained meridians are filled, the
six geometric cancellations give a genuine four-dimensional rank-three
1-handlebody. A helper meridian bounds the corresponding 2-handle cocore
there. Since its boundary inclusion is an isomorphism on fundamental
groups, that meridian already dies in the boundary group. This explains
why killing the retained full peripheral groups gives exactly the full
peripheral quotient of the original exterior.

The prescribed monodromy kills every fixed partial-filling slope and
every retained meridian. Thus all these covers extend unbranched across
the fixed partial filling and factor through its beta-filled free group.
The fixed meridian-preserving homeomorphism therefore lifts in every
degree, even if it induces a nontrivial automorphism of F3. The new native
table need not have the original named generators: its full peripheral
quotient is the same group, and triviality makes its truncated manifold
simply connected. Poincare--Lefschetz duality forces all vertex links to
be spheres, after which the sphere conclusion and the primal spanning-tree
filling apply. The finite base charts, bounded meridians and total cycle
lengths give the claimed linear ambient cost.

For clarity the sixteen third-component returns contribute
8s + 2c(P) + c(Q) + c(S) + c(P^-1 Q) + c(S^-1 P) + 2c(Q^-1 S)
cusps. The first two components contribute another 8s. This is precisely
16s + E_native + c(P) + c(Q^-1 S), including fixed points and short
cycles. Each third cusp has covering lattice generated by its meridian
and the cycle-length power of its zero longitude, so the six partitions
indeed determine the complete cusp-covering profile. The expansion
arguments use only uniformly bounded connected clusters, retained
adjacencies and bounded-congestion paths in four-cycles; all constants
are independent of the permutations and s.
