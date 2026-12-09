# Large fibre stabilizers obstruct small nilpotent-residual quotients

A deterministic quotient of a fixed-generator flag automaton is an equivariant quotient of its transitive permutation action. Its fibres are a block system. Adding two-cells along words that close at every lift does not alter that permutation action. This puts a restriction on sphere encodings that try to reconstruct the flag graph from a small quotient with nilpotent lifted fundamental group.

## The abstract obstruction

Let X be a finite connected involution-labelled graph, let X→Q be a deterministic quotient, and attach any specified two-cells to Q for which the attaching words close at every lift in X. The resulting complex has a cover with one-skeleton X. Let P be the fundamental group of the based Q complex and H its subgroup associated to a chosen lifted vertex x. The monodromy action of P on the fibre F over the basepoint is transitive, and the image of H is exactly the stabilizer of x in that finite action.

More generally suppose a subgroup L of P preserves a subset Y of F containing x and induces a permutation group G on Y. Then H∩L maps onto G_x: every element of G_x has a preimage in L, and that preimage fixes the actual point x. Thus if G_x is not nilpotent, H cannot be nilpotent. Subgroups and quotients of a nilpotent group are nilpotent.

Any further uniformly valid relators leave this obstruction intact. They lie in the kernel of the actual monodromy action, so the surviving subgroup still has the same nonnilpotent subquotient.

There is a simpler obstruction when H is trivial. The connected cover is then universal and regular. Its deck group has order |X|/|Q| and acts freely by generator-preserving automorphisms of X. For an asymmetric coloured flag graph, this forces |Q|=|X|. A forest-residual universal-cover argument therefore cannot supply a small quotient uniformly on asymmetric spheres.

## Transfer from a balanced sphere to its barycentric flags

Start with a balanced bipartite tetrahedral table T with 2m tetrahedra, m on each shore. Write r_0,...,r_3 for its four original face-colour crossings. Assume their even words act on the positive shore as a group containing the natural A_m, with m>=6.

A barycentric flag is specified by an original tetrahedron t and a permutation π of its four vertex colours. There are 48m flags. Its four rank crossings s_0,...,s_3 have a natural 48-state quotient

    (t,π) -> (π, shore(t)).

For i<3, the crossing s_i swaps the adjacent colour positions i,i+1 of π and keeps t. The crossing s_3 changes t across the face opposite π's last colour, keeps π, and reverses the shore. These rules follow directly from a flag's nested vertex, edge, face and tetrahedron.

Fix a state (π,+) of this natural quotient. Its fibre Y has m flags. For any original colour c, use the first three rank crossings to move c into the last position, cross s_3 once, and undo those rank crossings. The resulting word acts on original tetrahedra by r_c and restores π. Consequently natural-quotient loops at (π,+) realize every even word in the r_c and induce a group containing A_m on Y.

Now let X→Q be ANY deterministic quotient of this barycentric flag graph, with q states. It need not factor through the natural 48-state quotient. Equality of Q images restricts to an invariant equivalence relation on Y under all the natural-quotient loops. Their action is primitive. The restricted equivalence is therefore either equality or the universal relation. If q<m, equality is impossible; all of Y maps to a single state of Q.

Every natural-quotient loop at (π,+) is then also a loop at that state of Q. Its image in P gives a subgroup L preserving Y and inducing the original even monodromy. The lifted subgroup H therefore has a subquotient containing A_(m-1). Since m>=6, this is not nilpotent. It follows that

    nilpotent lifted fundamental group  ==>  q >= m = |X|/48.

The conclusion holds after arbitrary additional uniformly valid relations, by the abstract obstruction. It is stronger than an argument based only on trivial deck symmetry.

## Existing sphere inputs

The repository's [alternating sphere quotient construction](alternating-sphere-quotients-at-every-degree.md) supplies balanced bipartite S³ tables at arbitrarily large m with even face-crossing monodromy A_m or S_m. Its named rows 1,J,a,d encode precisely the even crossings after identifying the two shores by colour zero. The all-size group argument and its [sphere/action verifier](verify_uniform_simple_sphere_actions.py) are the inputs here; no assumption about a new random flag action is required.

Therefore a proposed upper encoding with cost O(N+q log N) cannot be made universally linear merely by demanding a small deterministic barycentric quotient with nilpotent residual group. On these sphere tables the quotient must already have a linear number of states. This does not disprove an exponential sphere count, and it does not obstruct a different compression of a large quotient or of a nonnilpotent residual subgroup. It rules out one uniform sufficient hypothesis for that encoding.

The upper-counting agent independently checked the rank-word transfer, primitivity argument for arbitrary quotients, stabilizer surjection and persistence after all uniformly valid added relators. The obstruction uses the existing all-size sphere family, not a guessed generic monodromy distribution.
