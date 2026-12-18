# Five involutive tip returns and a single matching between abelian orbits

Use rows 1,a,b,c,d and compare all pairs except c,d. The common triangle has rows 1,a,b and the tips are c,d. Take words modulo cyclic conjugation and inversion, which preserve every family of transported first returns. The following construction gives a sufficient lower-bound problem inside the nine comparisons. It counts actions up to simultaneous conjugacy.

Assume the three comparisons at c and the comparisons from d to 1 and a have orders dividing two. First pass from F(a,b,c,d) to the group defined by the five squares c²,(ac⁻¹)²,(bc⁻¹)²,d²,(ad⁻¹)². These power relations and their conjugates already belong to the lifted return subgroup whenever the permutations have the prescribed orders, including at fixed sheets. Passing to the quotient therefore preserves the filled point stabilizer.

Put r=c, s=ac, t=bc, z=dc, and v=a=sr. The intermediate group is

    G = ( (Z(v) × Z(z)) ⋊ C₂(r) ) * C₂(t),

where r inverts both translations. Indeed r,s,t are involutions, d=zr, and the condition (ad)²=1 says s inverts z as well. Together with r inverting z this is exactly [v,z]=1. These changes of generators are reversible. The remaining return test in G kills the conjugates of r,s,t,zr,zs fixing sheets, and the first returns of v,tr,st,tz⁻¹. For the latter list b=tr, ab⁻¹=st and bd⁻¹=t z⁻¹. Thus there is just one independent matching t. All its other comparison words involve permutations of the virtually abelian factor.

## Positive pieces with two independent translations

Use a set of tiles indexed separately, each with sheet set Z/m × Z/n for odd positive m,n. On each take v and z to add the two unit vectors, r to negate both, and s=vr. In the virtually abelian factor the point stabilizer of the origin is (mZ × nZ)⋊⟨r⟩. The fixed returns of r,s,zr,zs already kill that entire stabilizer. Indeed reflections of a given type, conjugated by the integral translations, are the reflections whose translation vectors have the same two parities as the named one. Since m,n are odd the four types include the origin stabilizer reflections with vectors (0,0),(m,0),(0,n). Their products give both lattice generators. This applies to their actual transported returns, since a conjugate lying in the stabilizer is exactly a fixed return at its accessed sheet.

Choose t to be any involution, allowing fixed points. Make a multigraph with one vertex per tile and one edge per transposition of t, between the containing tiles, allowing loops. For a transitive output this graph is connected. Before imposing tr,st,tz⁻¹ the filled group is its free graph group. To see this use the coset graph of the free product of the virtually abelian factor and C₂(t). All tile vertex groups are killed as above, and the t-fixed vertex groups die by their named returns. The t-transpositions are precisely the two-valent vertices that suppress to the displayed edges. A v-return in a tile is already killed. In particular every tree gluing gives a genuinely successful nine-comparison action. Any further cycles in the graph must be removed by precisely the three displayed families.

For two tiles suppose k≥1 transpositions pair a k-element marked subset in one tile with a k-element subset in the other, with all remaining sites fixed. Root the incidence graph at the first tile. Write xᵢ for the edge directed to the second tile at its first-tile mark i. Fix one x to be 1 as a spanning-tree edge. For each of q=r,s,z⁻¹ read p on the first marks and b on the second marks by taking the next mark along the q-cycle (a unique mark yields a fixed point). Transport b back by the chosen matching of marked sets. The quotient has exactly the following extra relations, one for each cycle O of pb:

    product in pb-order over i in O of (xᵢ x_(b i)⁻¹) = 1.

Starting on a marked first-tile sheet, traverse its t-edge forward and follow q to the next second-tile mark, using t-fixed steps of zero surviving label on the way. Traverse that t-edge back and follow q to the next first-tile mark. This gives exactly the indicated factor at i and the next index pb(i). Cycles avoiding marks die inside a tile. The three families compute the full nonabelian group.

For q=r,s the permutations p,b are involutions. An alternating path component of their two-colour diagram contributes a trivial word: traversing from a fixed end inserts, in reverse order, the inverse factors from the outward traversal. More explicitly the involution b reverses the cyclic order of pb. If O is a b-invariant cycle then the factor at bi is the inverse of the factor at i. Pair the factors by this reversal, beginning just at a fixed site or a fixed gap. Any fixed site has trivial factor. The product freely cancels. A closed alternating component gives two opposite traversals of one relator, since b interchanges its two pb-cycles and reverses their order. Parallel transpositions are included. Let C_r,C_s count these closed components. For z⁻¹ let C_z be the cycle count of its pb. A necessary condition for finite filled group is

    C_r + C_s + C_z ≥ k.

Indeed the two involution families give at most C_r+C_s abelian rows and the z⁻¹ rows sum to zero in abelianization. The original graph has free rank k−1. A matched pair that gives the same two-end transposition on both sides imposes x_i=x_j. If such direct equalities connect every edge index to the root, the actual nonabelian group is trivial. Longer alternating rows are retained by the formula and can impose additional relations.

## What remains when a matching reverses all translation cycles

Take two identical odd m by n tiles and match every site. Write the matching from the first tile to the second as

    (i,h) ↦ (π(i), θᵢ − h).

Here π permutes the m columns and the θᵢ are independently chosen modulo n. There are m! n^m candidate matchings with the tile coordinates fixed. Only n have trivial filled stabilizer. More precisely, a finite filled stabilizer forces π to be the identity. In that case its full group is

    free product over {i,j} in E of C_ord(θᵢ + θⱼ).

Here E comprises the nonloop edges of the two involutions R(i)=−i and S(i)=1−i. These edges form a path on the m columns. The order is taken in Z/n and a cyclic factor of order one is trivial.

Indeed the restricted second-tile permutation b for z⁻¹ is z on the first tile, and p is z⁻¹. The singleton pb-cycles therefore identify the n edge variables in each column. Write the collapsed variable as Xᵢ. One chosen Xᵢ is one. For either F=R or S the other return families project from the tiles to the overlay of F and π⁻¹Fπ on columns. Every upstairs relator becomes a power of the word on its projected cycle. By the path and cycle calculation above a closed alternating component contributes at most one independent abelian row, and a path contributes zero. Each involution on the m columns has only (m−1)/2 transpositions, so its overlay has at most (m−1)/2 closed components, with equality only if the two involutions coincide. To span the m−1 columns of the abelian presentation both overlays must attain equality. Thus π commutes with R and S. It commutes with the full cycle SR, so is a translation. Commuting with R forces twice this translation to vanish, hence π is the identity because m is odd.

Now set π to the identity. For F=R,S put j=F(i). On site (i,h) the mixed two-step pb stays in column i and sends h to h−θᵢ−θⱼ. Each letter pair on that cycle is XᵢXⱼ⁻¹. At a column fixed by F the word cancels. For other columns the relators are exactly the powers in the formula, with redundant copies and inverses. The connected column diagram has m−1 edges since R and S have one fixed column apiece, and their product generates all translations. Pass to the basis of successive differences along this path to obtain the asserted free product.

In particular there are n successful labelled phase rows, one arbitrary value at one end and the uniquely forced negative at every step. Exactly one nonzero edge sum gives a finite cyclic quotient of the displayed order. Two or more such sums give an infinite group by the reduced-word theorem for free products. The conclusion uses normal generation of the original point stabilizer and distinguishes finite torsion from rational rank zero.

## The sector with six involutive tip comparisons

If bd⁻¹ also has order dividing two, the extra square makes t invert z. The resulting group is

    ( F(a,b) × Z(z) ) ⋊ C₂(c),

where c inverts each of a,b,z. This follows since r,s,t all invert z, and the even subgroup of the free product of their three involution groups is free on a=sr,b=tr. Thus ⟨z⟩ is cyclic normal. The subgroup projected from a successful point stabilizer onto the quotient by ⟨z⟩ is generated by the images of its peripheral returns. The quotient is C₂(r)∗C₂(s)∗C₂(t). There the peripheral classes are the three individual involutions and all three pair products, with duplicates allowed. Projecting a return gives a power of a base return at its projected sheet. Therefore the full collection of base returns generates the base point stabilizer.

Its three-colour coset graph describes triangles, one per sheet, with sides of each named colour either paired by the corresponding involution or left free at a fixed site. Killing fixed involutions and the circuits of each two-colour pair gives precisely the group of the associated compact surface: a path in the dual graph records the successive colour steps, and the two-colour cycles give its vertex disks. A boundary vertex gives a path of triangles whose return backtracks after the fixed reflections are killed. Every link is a circle or an interval by the two-colour graph. Triviality of this group forces the connected surface to be a disk or sphere. The base inventory is exponential in its sheet degree b by rooted planar map encoding, including the three colours and boundary marks.

The z-orbits all have the same size m, with bm the original degree. Choose a phase origin in each. Each of the named generators a,b,c acts by a translation or a reversing translation between the prescribed orbit coordinates and has at most m choices over each base sheet. Taking z itself as the unit shift, the lift inventory is at most m^(3b) times the base inventory. This is exponential in bm uniformly in m and b, also after summing over factorizations. Hence six involutive tip comparisons cannot give a superexponential lower via off-diagonal matching. The fifth-involution model above retains the unrestricted mixed translation return tz⁻¹.
