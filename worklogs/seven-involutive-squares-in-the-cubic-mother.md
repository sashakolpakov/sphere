# Seven involutive squares suffice in the cubic mother

Use the [nine-square test](the-nine-square-return-test-in-covers-of-k33.md) on n-sheeted covers of K₃,₃, or equivalently the one-commutator test in C₃∗C₃ on 9n cosets. Write U(n) for the following restricted count over the named base. Fix in advance the two exceptional squares: both use rows 1,2 and one uses columns 0,2 and the other columns 1,2. Seven of the nine square permutations are fixed-point-free involutions. The square on rows 1,2 and columns 0,2 has only 2- and 3-cycles. The last square has unrestricted periods. Count only passing connected covers up to isomorphism over the base. Then

    S(N) ≤ 4 U(48N),               U(n) ≤ 5184 S(216n).

This gives the entire sphere growth question even with all these restrictions on the same fixed nine words.

## A Klein four-group on the edge sites of each shore

Start with a bipartite four-colour flag diagram on 12N sites per shore and use its 48N edges as the new fibre. At each black vertex let a interchange the colours by (0 2)(1 3) and let b interchange them by (0 3)(1 2). This defines permutations everywhere because every vertex has precisely one edge of each colour. Define c,d using the same two exchanges at each white vertex. On each shore the two generators and their product are fixed-point-free involutions of a regular Klein four action. Put these four actual permutations in the normalized K₃,₃ table

    1   1   1
    1   a   b
    1   c   d.

The six squares whose row pair contains the reference row have permutations a,b,ab,c,d,cd up to inversion or conjugacy. Filling their returns first imposes exactly the Klein relations on each shore. More explicitly, quotienting the four-generator free mother by the lifted relations makes the ambient mother V₄∗V₄: a²,b²,(ab)² and their counterparts on the white shore. All have singleton lifts as relations because the corresponding square words have exact period two. The two factor actions are regular on their packets. Their incidence graph has one edge per original edge site and vertices the black and white packets. It recovers the original four-valent graph. The point stabilizer before the last three fillings is the free group of this graph.

The three remaining word classes are ac, bd and (ab)(cd), up to cyclic shifts and inversions. In the last case the literal square word is b d c a, cyclically a b d c. Following either factor means turning to the opposite edge in the selected pair of colours at that end of an edge. Thus ac returns go around the 02 and 13 circuits, bd around the 03 and 12 circuits, and (ab)(cd) around the 01 and 23 circuits. A step of the word advances two edge incidences. Opposite starting parities can repeat a circuit with reversed orientation or changed basepoint, which preserves its normal closure. Together these are precisely all six of the original bicolour relations.

For flags, changes of nonadjacent ranks commute and give four distinct flags on each such circuit. Both 02 and 13 are of this form, giving the seventh fixed-point-free involution. The 03 circuits have length four as well, while 12 has length six by the two adjacent transpositions on an ordered tetrahedron. Hence bd has only periods two and three, each on half the sites. In the last pair, 01 has length six and 23 records the actual degrees of the original edges. These calculations use flag occurrences, so repeated vertices and face identifications are allowed. [Flag action and inverse](pure-triple-origamis-encode-sphere-triangulations.md)

To invert, use the a,b orbits and the c,d orbits for the two vertex sets, with incidence given by their common edge sites. Choosing one edge colour now determines every other colour by the prescribed two exchanges, since the graph is connected. There are at most four choices. Splitting into flags recovers the original triangulation. The other inequality follows from the nine-square transfer. In particular the high-period square need not have generic monodromy: on half the flag-derived sites it has period three.

## The change from seven to eight

The seventh square adds [a,c]=1 to the two Klein factors. This is the four-involution group with commuting pairs (b,a),(a,c),(c,d). Bounding the eighth square by (bd)⁶=1 gives the Coxeter presentation of the quadrilateral with successive parameters 2,2,2,6. The actual shorter returns of bd still have to be filled in a coset action; imposing its sixth power only in the ambient group would omit them.

When eight square permutations have order dividing two instead, the normalized ambient group becomes D∞×D∞, and its index-n subgroups have polynomial inventory. With the eight actions fixed-point-free, passing gives exactly the diagonal translation lattices at n=8st. The [lattice proof and the four-sheet fibre](one-and-two-exceptional-rectangles-in-the-cubic-mother.md) give the exact classification. Thus seven such squares retain the full growth question and eight give a polynomial upper bound.

## Bounding the period of the last square as well

Let U₆₀(n) impose one additional condition on U(n): the last square has order dividing 60. For k=1152N the previous recodings give

    S(N) ≤ 192k U₆₀(48k),          U₆₀(n) ≤ 5184 S(216n).

Indeed the [simultaneous fourth-power transfer](two-fourth-powers-suffice-in-the-native-mother.md) with h=0 bounds S(N) by twice its indicated index-k subgroup count. Each of those subgroups produces a k-tetrahedron sphere over a fixed one-tetrahedron chart. That chart has two physical edge widths, one and five. A lifted edge degree is the old width times its first-return cycle length, and both monodromies have order dividing four. Thus each lifted degree belongs to {1,2,4,5,10,20}. Forgetting the native reading loses at most 24k. The four-colour flag reduction here then loses at most four further readings. All the periods on the last square are either three or one of these old edge degrees, so divide 60. This proves the displayed inequalities. In particular, even the entire unrestricted sphere growth question transfers to torsion-free-on-the-two-factors coset actions of the fixed one-relator product ⟨P,Q | P³=Q³=[P,Q]⁶⁰=1⟩ with the full first-return test retained. The smaller exact periods of its commutator cycles matter in this test.

The [flag verifier](verify_seven_involutive_squares.py) computes the nine square permutations directly on the edge sites for a sphere, lens space, sphere bundle and three-torus, propagates the four edge colours, and recovers each original isomorphism signature.
