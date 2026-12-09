# Cyclic order survives without common loop basings

This gives an exact algebraic decoder for the point-push proposal. It does
not price the prescribed moving strands or prove their branched-cover
sphere certificate. Its geometric requirement is an actual marked tangle
region with individually identified oriented stationary strands, not merely
the closed stationary unknot. The extension below removes interior
triviality from this requirement.

Let F_g have oriented meridians x_1,...,x_g. Fix a nonzero integer q and
write

    v=x_1^q ... x_g^q,
    w_pi=x_pi(1)^q ... x_pi(g)^q.

Both have abelianization a=q(e_1+...+e_g). Hence

    delta_pi=w_pi v^{-1}

lies in gamma_2(F_g). Identify

    gamma_2(F_g)/gamma_3(F_g) = exterior_square(Z^g).

We allow a simultaneous automorphism of F_g acting identically on H_1,
and allow v and each w_pi to be conjugated independently. The latter is
precisely the ambiguity of unbased closed loops; common basepoint paths
are not required.

## The invariant and its exact multiplicity

For distinct i,j, write K_ij=-K_ji for the antisymmetric commutator
coordinates of delta_pi. Choose the convention in which

    K_ij=q^2( [i precedes j in pi] - [i precedes j in 1,...,g] ).

This follows by commuting the q-fold letter blocks: each reversed pair
contributes one commutator with exponent plus or minus q^2. Equivalently,
degree-two Magnus coefficients of w_pi and v differ by this expression;
their identical degree-one terms cancel in w_pi v^{-1}.

For i<j<k form

    J_ijk = K_ij+K_jk+K_ki.

Then J_ijk is 0 when the cyclic order of i,j,k in pi agrees with that in
the reference order, and is -q^2 otherwise. Indeed, the three indicators
around i->j->k->i sum to two in the first case and one in the second.
Thus all J_ijk recover the cyclic order of pi, and therefore pi up to
cyclic rotation.

An IA automorphism acts as the identity on gamma_2/gamma_3: modulo
gamma_3 the commutator [x_i,x_j] depends only on the two H_1 classes.
It consequently fixes the class of delta_pi.

If w_pi is conjugated by h and v by k, the class changes by

    (h_ab-k_ab) wedge a.

Its ij-coordinate is q((h_ab-k_ab)_i-(h_ab-k_ab)_j). Every J_ijk
annihilates this change. Independent conjugacy therefore does not change
the cyclic-order decoder.

Conversely, rotating the blocks of w_pi is conjugation of that word.
Hence the pairs (v,w_pi), modulo simultaneous IA automorphisms and
independent loop conjugation, have EXACTLY

    (g-1)!

classes. With r ordered variable loops and one common reference v, the
same argument gives exactly ((g-1)!)^r classes for independently chosen
cyclic orders. This is an intrinsic multiplicity statement, not a count
of labelled presentations.

For the cubed point-push proposal q=3, the nonzero triple value is -9.

## What the geometry must retain

Let B be a ball containing g disjoint trivial stationary arcs. Their
ordered oriented boundary ports fix the individual oriented meridian
classes e_i. An orientation-preserving homeomorphism of this marked
tangle induces an IA automorphism of its free fundamental group. Thus
the algebra above applies to any additional marked unbased loops in
B minus the stationary arcs.

If the moving objects are proper arcs rather than closed loops, supply
actual boundary closing arcs avoiding the stationary endpoints. Keeping
those closing arcs makes each mobile object an unbased loop; no paths
from their individual bases to a common basepoint need be retained.
When the two mobile endpoint lists already occupy paired ordered sites
of one empty boundary strip, the closing arcs can be drawn in parallel
and their relative strip mesh costs O(g+r). This is conditional on that
actual endpoint chart. Arbitrary independently chosen endpoint paths
are not automatically conjugacy changes and are not covered by the
lemma.

No complete interior spanning disks for the stationary arcs are part of
this decoder. In fact, interior triviality can also be removed: the
[arbitrary-tangle extension](class-two-permutation-readout-for-arbitrary-stationary-tangles.md)
proves that every proper g-arc exterior has H_1=Z^g on its meridians,
H_2=0, and canonically gamma_2/gamma_3=exterior_square(Z^g).
The Mayer--Vietoris calculation and the group-homology five-term sequence
give exactly the same class-two readout. Individually identified oriented
meridian classes suffice; arbitrary stationary knotting is allowed.

The actual marked ball remains essential to this version: after forgetting
the cut region and closing all g
stationary strands as one (g,1) unknot, the complement of that closed
unknot has group Z. It then loses precisely the free-group information
used here.

Finally, this lemma does not make a braid word cheap. It says that if a
sphere construction preserves the charged tangle region, ordered
stationary ports, reference loop and ordered variable loops, then the
source cyclic permutations are recoverable with the stated factorial
multiplicity. The remaining cost question is the actual simultaneous
geometric realization of those loops.

Routing independently checked the all-size Magnus/triple calculation and
the exact multiplicity, including independent loop conjugation. The
arbitrary-tangle extension was also independently checked via the same
Mayer--Vietoris and group-homology argument.
