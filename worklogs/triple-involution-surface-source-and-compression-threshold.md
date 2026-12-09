# The triple-involution surface source and its compression threshold

Let indices lie in Z/n and write R(i)=i+1. On the 2n slots
O_i,E_i set

    A(O_i)=E_i,       A(E_i)=O_i,
    B(E_i)=O_(i+1),   B(O_i)=E_(i-1),
    D(O_i)=E_(pi(i)), D(E_i)=O_(pi^(-1)(i)).

The fourth table is (1,A,B,D). It has 4n tetrahedra. These
permutations are all involutions, but the n! different D's are
not asserted to form one group coset.

## The actual source is a suspension

The anchor (1,A,B) is connected and planar. A and B each have n
cycles, AB has two n-cycles, and the anchor Euler count is two.
Every (1,A,D) and (1,B,D) component is planar as well: two
fixed-point-free involutions give an alternating cycle on each
orbit, and the associated three-colour residue has Euler count
two on that component.

Deleting the identity colour leaves two components. One consists
of black O slots and white E slots; the other consists of black
E slots and white O slots. The involution property identifies
these as opposite copies of the same oriented triangulated
surface Sigma_pi. The identity-colour edges pair corresponding
triangles in the two copies. Consequently the entire tetrahedral
space is literally the suspension of Sigma_pi: two cone tips,
one tetrahedron above each triangle on each side, glued along
the common equator. Truncating the two tips gives Sigma_pi x I.
Truncating further ordinary vertices merely removes balls.

Normalize the first of the surface components by its A edges.
The two other permutations on its n black O sites are R^(-1)
and pi. Thus, with c denoting cycle count,

    chi(Sigma_pi)=1+c(pi)+c(R pi)-n,
    h(pi)=(n+1-c(pi)-c(R pi))/2.                            (1)

In particular the full positive return group is pi_1(Sigma_pi),
not just a group with the same abelianization. Its first homology
has rank 2h(pi). Planar pi give the familiar Catalan sphere
sector, while the whole source has factorial size.

For uniform pi, both pi and R pi are uniform permutations, so
E[c(pi)+c(R pi)]=2H_n. At least half the inputs have
c(pi)+c(R pi)<=4H_n. Hence a subfamily of size at least n!/2 has
h(pi)>=n/2-O(log n). This supplies a full-entropy high-genus
source; it does not already supply a spherical family.

## What the one-slot compression does here

Use the exact operation from
[one-slot-insertion-as-a-boundary-compression.md](one-slot-insertion-as-a-boundary-compression.md).
For delta=B^(-1)A, u=A^(-1)D and v=B^(-1)D, insertion after
a,b,d changes the full group by the single relation U V^(-1)
under the three same-cycle conditions stated there.

Initially delta has exactly the O and E cycles:

    delta|O=R,   delta|E=R^(-1),
    u|O=pi,      v|O=R pi.

The analogous E restrictions also preserve E. Therefore every
initial source slot d passes the one-generator-kill corner test
p(d)=p(v(d)): choose a=d and b=v(d). This gives an initially
available compression killing the old positive generator y_d.
After a compression delta splits; continued eligibility of all
other generators does not follow from this initial observation.

There is a precise geometric check on the local operation. The
selected A_a,B_b,D_d edges of the fourth link meet at their u-,
v- and delta-vertices. The three vertex colours are distinct, so
these edges form an embedded triangular circle. Orient it in
cyclic vertex-colour order. On all three edges, black incident
triangles lie on one side and white triangles on the other.
Thus the new black and white triangles cap the two ACTUAL banks
consistently. After truncation this is the surface-framed boundary
two-handle, with no extra twist parameter; the two new tetrahedra
meet along their identity-colour face.

For a sequence governed by the exact one-relator formula, at
least 2h(pi) insertions are necessary to kill the source group:
one new relator lowers first-homology rank by at most one. On
the full-entropy subfamily above this lower requirement is
n-O(log n), still compatible with the target o(n log n).
Compressing all positive-genus boundary links is insufficient
by itself: the resulting closed manifold can retain a nontrivial
group. The added relations must kill the FULL surface group.

## The inverse needs only the old-slot subset

Each insertion has

    A'=A(a z), B'=B(b z), D'=D(d z),

with old permutations fixing z before the operation. Taking first
return to the old slot set recovers A,B,D individually. First
returns compose under nested restrictions, so after any number
r of insertions the original three permutations are recovered
by one first-return operation to the marked set of 2n old slots.
No insertion order, old pointers, or word of r operations is
needed for this inverse.

The final identity matching still identifies its two shores.
Marking which identity edges represent old slots takes at most
one bit per final slot. Keep the four colour names, a shore and
one old root slot. The recovered A,B cycle then gives the original
O_i,E_i numbering, and the recovered D gives pi. Without a root,
there are at most 2n possible original cyclic starts and shores;
all other colour choices are bounded. A finite simplex palette
and the old-slot subset therefore give only exp(O(n+r)) inverse
ambiguity after forgetting the marks.

Crucially, these operations preserve first returns of A,B,D
INDIVIDUALLY. They do not preserve first returns of A^(-1)D and
B^(-1)D. Preserving all three old return families would leave
the old surface group as a quotient after killing new letters,
and could not produce a sphere when h(pi)>0. The insertion's
new relations exploit exactly this distinction.

## The exact insertion threshold

Suppose a subfamily F_n of the source admits successful insertion
chains of length at most r_n. The output has at most 4n+2r_n
tetrahedra and retains the marked inverse just proved. Therefore
the number of uncoloured sphere outputs, summed over these sizes,
is at least

    |F_n| / exp(O(n+r_n)).                                 (2)

It is enough that

    log |F_n|/(n+r_n) -> infinity.

In particular, for |F_n|=exp(Omega(n log n)), it suffices to
achieve r_n=o(n log n). A saving by ANY diverging factor over
n log n would give the desired superexponential lower bound.
Passing from the cumulative count to a single size costs only
the number of allowed sizes, by pigeonhole. The inverse does not
consume an additional r_n log n history tariff.

## A general two-sided geometric filling criterion

There is also a direct marked filling, without asserting that it
is already a short sequence of these special insertions. Choose
two disjoint-within-family systems alpha_1,...,alpha_h and
beta_1,...,beta_h on Sigma_pi, with geometric intersections
|alpha_i intersect beta_j|=delta_ij. Require them to be standard
dual cut systems, so compressing along either family gives a
sphere. Their union gives the usual geometric symplectic basis.

Let W be the TOTAL overlay complexity of these curves with the
given 2n-triangle equator, including curve-edge crossings and
subdivision arcs, not the bit length of normal coordinates.
The mutual alpha-beta crossings add only h. A common refinement
of the surface has O(n+W+h) triangles. Mesh its product with one
interval, attach the alpha two-handles at one end and the beta
two-handles at the other, and cap the two resulting spheres.
Each handle uses a disk product with its prescribed boundary
annulus, whose cost is linear in its boundary length. All those
lengths and cap boundaries total O(n+W+h). Thus this constructs
a sphere with O(n+W+h) tetrahedra.

The sphere certificate is explicit: the two systems normally
generate pi_1(Sigma_pi), and both ends compress to spheres.
Alternatively the geometric dual pairs cancel the standard
Heegaard handles. Retain the original equatorial edges, vertices,
colours and triangle roles as finite markings in the common
refinement. Erasing the added curves and subdivisions recovers
the original coloured Sigma_pi and hence pi up to O(n) choices.
The uncoloured inverse again has only exp(O(n+W+h)) ambiguity.

Consequently a full-entropy subfamily with W=o(n log n) would
also suffice. This is an actual cost criterion for a two-sided
cap, not a proof that such a cheap dual system always exists.
Neither abstract normal generation nor a small binary description
of long normal curves supplies the required overlay bound.
