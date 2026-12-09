# A two-permutation sphere presentation on disconnected initial components

Take h=2m independent standard genus-one diagonal alpha/beta drawings. In each torus take two parallel copies of each oriented curve. Each component now has four old squares, two old row generators X_j,Y_j and two parallel columns with the same local word X_j Y_j. Call the two alternating module sets E and O, each of size m.

Choose a cyclic permutation U of length 2m taking E_i to O_i and O_i to E_(i+1). Choose V, the identity on O and any permutation v of E. Insert a positive crossing from row X_i to first column U(i) and a negative crossing from row Y_i to second column V(i). Base each old column at the same selected old segment just after X_j Y_j. This specifies the new signed ribbon graph; cap all its faces. Its connectivity follows from U. The h old components are distinguished as the original four-square diagonal grids. Their U-cycle is readable from the positive insertions and V from the negative insertions. Up to a cyclic origin there are m! recoverable candidate records. The drawing has 6h crossings.

Writing rho=U^{-1}, eta=V^{-1}, the completed presentation has relations

    X_j Y_j X_(rho j),       X_j Y_j Y_(eta j)^(-1).

For j in O, the second relation kills X_j because eta fixes j. For j in E, the first relation kills X_j Y_j because rho j belongs to O. The second E relations then kill every Y in E, hence every X in E. The remaining first O relations kill all Y in O. Thus the group is trivial for every choice of v. As in the twin construction, its square abelianization is unimodular. If the connected capped surface has genus exactly 2h, these rows and columns are complete disk systems specifying S³ and the actual record has a linear filling.

## A natural fixed side convention

On each doubled torus the large old face visits the four exterior slot flags in the alternating order p_j=(a_j c_j b_j d_j). Choose the local signs in the side convention of opposite-signed-twin-insertions-on-a-one-face-seed.md. The two private slot strips pair A_j with B_j and C_j with D_j. The local rotations for the positive and negative insertions at source i are

    (a_i c_(Ui) A_i C_(Ui)),       (b_i D_(Vi) B_i d_(Vi)).

This is a natural fixed ordering of the original positive diagonal square. Reversing the first-lane naming changes the displayed rotations, so the statement below concerns this table.

After following the two private strip continuations there are c(V^{-1}U) closed private cycles: A_i goes to D_(Ui), then to A_(V^{-1}Ui). The induced first-return permutation on the exterior flags is

    a_i -> c_(Ui),                 c_i -> d_(VU^{-1}i),
    d_i -> b_(V^{-1}i),            b_i -> a_(U^{-1}Vi).

Composing this with the individual cyclic p_j, the d flags alone give c(V) cycles. The a,b,c flags follow a_i to b_(Ui), then to c_(U^{-1}VU i), then to a_(V U^{-2} V U i). Thus they give c(V U^{-2} V U) cycles. Each old torus has one untouched small central square face beyond these return cycles. The total number of faces is

    h + c(V^{-1}U) + c(V) + c(V U^{-2} V U).

The connected drawing has 6h crossings; its required genus 2h is equivalent to 2h+2 faces. Write R=(1 2 ... m) for the square of U on E. Then

    c(V^{-1}U)        = c(v^{-1} R),
    c(V)              = m+c(v),
    c(V U^{-2} V U)   = c(R^{-1} v²).

For the last identity the permutation exchanges E and O. It takes E_i to O_(i−1) and O_i to E_(v(v(i+1)−1)); its square on E is v R^{-1} v. The required genus criterion is exactly

    c(v^{-1}R) + c(v) + c(R^{-1}v²) = m+2.

Put x=v^{-1}R and z=x^{-1}v. Then x z v^{-1}=1. These three permutations generate a transitive group since R=vx is a long cycle. Their cycle counts in this equation are precisely those on the left, so equality is the Euler condition for a connected planar hypermap. Conversely every v satisfying the equation gives one of the sphere diagrams above.

For a FIXED R, at most exp(O(m)) v pass this particular test. The unlabelled bounded-flag planar hypermap has an exponential encoding by marking a spanning tree and pairing the non-tree stubs in the complementary disk without crossings. From the map a flag fixes all fibre labels by following the actual m-cycle R=vx; the m choices cost only log m additional bits. In particular if v is an involution the equation reduces to the usual geodesic/noncrossing condition for v relative to R.

This fills the cases passing the stated side order. It leaves the one-face alternating-path crossed-row family in crossed-row-twin-enrichment-candidate.md separate: its exterior permutation has a single path-seed face, whereas this computation uses one alternating p_j per initial component. Neither its genus equation nor an arbitrary different local sign/slot table is identified here with this three-permutation hypermap.

Root independently checked the group elimination and the displayed
permutation arithmetic. In particular (V^{-1}U)^2 on E is v^{-1}R,
and (V U^{-2}V U)^2 on E is v R^{-1}v, conjugate to R^{-1}v^2.
The untouched h square faces and 6h crossings give the stated
2h+2-face target. With x=v^{-1}R and z=x^{-1}v, the identity
x z v^{-1}=1 and transitivity from the long cycle R are exact.
The planar-map encoding loses only the choice of one flag, since
following R recovers every index. This audit applies to the displayed
natural side convention and does not close the different one-face
crossed-row construction.
