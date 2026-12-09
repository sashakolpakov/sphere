# Forgetting the projection of a Borromean link cover costs at most a quadratic factor

Let B be the Borromean rings complement. Among connected degree-d covers of B up to equivalence over the fixed base, at most O(d²) have a given unoriented homeomorphism type. The constant is independent of the manifold and its cusp count.

Realize Γ = π₁B inside Λ = PGL₂(ℤ[i]) with fixed finite index k. Its index in the Picard group PSL₂(ℤ[i]) is 24. The parabolic fixed points of Λ are exactly ℙ¹(ℚ(i)). Each primitive pair of Gaussian integers is the first column of a unimodular matrix, while a parabolic matrix over ℚ(i) has its unique eigenline over that field. Commensurable groups have the same parabolic fixed points by taking powers. Consequently an orientation-preserving commensurator is projectively defined over ℚ(i). The images of 0, 1 and ∞ are three points of that field and determine a unique projective transformation over it. Complex conjugation handles the other orientation. [Jung and Reid on the Borromean lattice](https://math.rice.edu/~ar99/MRL-final.pdf#page=24)

Fix one index-d subgroup H of Γ. By Mostow–Prasad rigidity, orientation-preservingly homeomorphic covers correspond to subgroups of the form gHg⁻¹ ≤ Γ, where g ∈ PGL₂(ℚ(i)). Then H lies in Λ ∩ g⁻¹Λg, whose index in Λ is at most kd. The same argument with the complex conjugate of H, which still has index kd in Λ, adds at most a factor two.

Put R = ℤ[i]. For each left coset Λg normalize the lattice g⁻¹R² by a scalar to a primitive integral lattice L ⊆ R². Primitive here means that its coordinates generate the unit ideal. This lattice is unique since two such normalizations differ by a unit. Its stabilizer in Λ is Λ ∩ g⁻¹Λg. Its orbit therefore has at most kd elements. In a Smith basis L = Re₁ + uRe₂. Integral shears taking e₁ to e₁ + ze₂ give distinct orbit elements for z mod u. Hence Norm(u) ≤ kd.

Count even the nonprimitive sublattices with determinant ideal of norm at most X = kd. Gaussian Hermite normal form gives one basis (a,0),(z,b), where a,b range over nonzero Gaussian integers up to units, z ranges modulo a, and Norm(ab) ≤ X. For each a there are O(X/Norm(a)) choices for b by the planar lattice-point bound. The Norm(a) choices for z cancel that denominator. There are O(X) choices for a. This gives O(X²) lattices altogether. Each normalized lattice determines the left coset Λg, which splits into at most k left Γ-cosets. Left multiplication by Γ only conjugates the resulting subgroup over the base.

## Unmarked link exteriors and uncoloured spheres

Apply this to the degree-16s [sphere-fillable plane-tree covers](rectangle-peeling-sphere-fillings-in-the-borromean-commutator-cover.md). For every s there are at least exp(s log 4 − o(s)) pairwise nonhomeomorphic unmarked hyperbolic link exteriors in the sphere, even with a common full cusp-covering profile, exactly 20s+4 cusps, and identical volume 16s·vol(B). The original subgroup count on that profile is at least Cat(s)/(32s p(s)²), where p(s) is the partition number. Pullback along the fixed exterior-group epimorphism preserves index and distinctions up to conjugacy. Forgetting the projection divides that lower bound by at most O(s²). The sphere fillings have total linear mesh cost.

There is also an injection into unmarked simplicial sphere triangulations at linear cost. Retain the lifted exterior subcomplex and its finite base-cell labels inside the filled triangulation. Relative fillings keep its interface marked, and fixed subdivisions identify the old simplices and their face maps. The marked complex recovers the original cover over the base. The [uniform finite-palette stellar decoration](equal-size-uncoloured-spheres-from-certified-dipoles.md) makes these local labels intrinsic at constant cost factor. Distinct source covers then give distinct uncoloured sphere witnesses. For exactly equal tetrahedron counts, pigeonholing among the O(s) possible sizes costs a further O(s) factor. The proved lower count is exponential in the linear size budget.

## Independent arithmetic and decoration audit

The quadratic bound passes without an uncounted determinant or unit choice.
Using the image of GL₂(R) as Λ makes its left cosets exactly homothety
classes of the lattices g⁻¹R². The coordinate ideal has a generator, so
primitive normalization is unique as a lattice: multiplying it by a unit
does not change it. If an element of Λ preserves its homothety class,
the coordinate ideal forces the homothety scalar to be a unit. Thus the
stabilizer used above is precisely Λ ∩ g⁻¹Λg. Smith form gives the
Norm(u) distinct shear images, and Hermite form counts all eligible left
cosets, not merely the double cosets. Each left Λ-coset has exactly k
left Γ-cosets, which is the correct side for conjugating the target
subgroup. Orientation reversal adds at most two because complex
conjugation preserves Λ.

For an independent published commensurator statement, see
[Mesland–Şengün, *Hecke operators in KK-theory and the K-homology of
Bianchi groups*, §2.1, printed p. 8](https://eprints.whiterose.ac.uk/id/eprint/106716/1/1610.06808v1.pdf#page=9).
It explicitly identifies the orientation-preserving commensurator of
every torsion-free finite-index Bianchi subgroup as PGL₂(K). The
Jung–Reid passage cited above, §7.2 on printed p. 24, explicitly states
the Borromean subgroup's index 24 in PSL₂(ℤ[i]).

The finite-palette decoration also passes independently. Every original
vertex keeps its at least five original neighbours throughout peeling.
Every surviving new non-tip has its four birth neighbours and its
immediate successor, so only branch tips, followed by the first centre,
can be peeled. The resulting original core is independent of the peel
order. In each restored tetrahedron region the first centre is the only
new vertex adjacent to all four original corners; its retained cone
triangles separate the two branch interiors. Their positive vertex
counts are i and 2P+1−i, recovering i without a corner ordering or a
supplied history. The base-cover map uses a fixed finite palette, so
this applies uniformly to the present covers. This audit introduces no
claim of superexponential growth.
