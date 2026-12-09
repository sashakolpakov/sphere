# First-return subgroup actions in one fixed sphere

For each n>=1 there is one fixed, generator-labelled action (X,Y) of
F = Z*C4 on 4M flags, where M=O(n^2), with the following properties.

* Its undirected Schreier multigraph is the entire tetrahedral dual of
  one actual triangulated S3 on 4M tetrahedra.
* Its monodromy is the full symmetric group S_(4M).
* Every signed matching action on 4n flags occurs by selecting n complete
  Y-orbits, taking the first return of X to their union, and restricting Y
  to that union. The cyclic origin and direction can be respected.

The quadratic order is necessary for a fixed pair (X,Y): any such
universal pair with M Y-squares satisfies

    M >= (4/e^2 - o(1)) n^2.

If the unlabelled sphere is fixed but its generators may vary, one
uniformly expanding sphere on O(n log(n+1)) tetrahedra suffices instead.
In each chosen generator labelling the image can again be full symmetric.
These statements concern actual actions and their point-stabilizer
conjugacy classes. First return is not restriction to an F-invariant
subset, and the theorem does not assert an embedding of the smaller
Schreier graph as a subgraph.

## The action convention and the sign extension

For a sphere with M tetrahedra and a chosen rooted directed Euler tour
of its dual, stellar-subdivide every parameter tetrahedron once. Number
the resulting 4M flags in the induced Hamiltonian order. On the 2M
station pairs put

    X(j)=j+1 mod 4M,
    U(2i+e)=2i+(1-e).

The two visits to each old tetrahedron pair stations by a matching tau.
Orient its remaining internal square in either direction to obtain

    Y(2i+e)=2 tau(i)+(e xor f_i),
    f_i xor f_tau(i)=1,       Y^2=U.

These are the literal starred-dual actions of
[the square-root dictionary](square-roots-of-the-station-involution-and-sphere-duals.md).
There is one independent sign choice per old tetrahedron. Altering these
signs does not alter the underlying triangulated sphere or its dual.

For a fixed matching, an imprimitive signing must descend modulo some
even proper divisor b of 2M. There are at most 2^(b/2) such signings for
that divisor. Since b<=M, the total number of imprimitive signings is
strictly less than

    sum_(j=0)^floor(M/2) 2^j < 2^(M/2+1).

Consequently any prescribed signs on t distinct squares extend to a
primitive signing if M>2t+2; the convenient margin M>2t+6 will be used
below. Indeed there are 2^(M-t) extensions, more than the total number
of imprimitive signings even before imposing the prescribed signs.
The primitive image is S_(4M): XU is a single 2M-cycle fixing 2M flags,
so the primitive-cycle theorem gives the alternating group, and X is
odd. The degree-four case follows from the conjugates of the
transposition XU. The cited dictionary includes the block-system proof
and the reference to Jones's primitive-cycle theorem.

## One planar Euler word contains all signed matchings

Take 2n directed straight segments L_0,...,L_(2n-1) in general position,
with each pair meeting once in the segment interiors and with no triple
intersection. Such a choice is obtained from generic lines, cutting them
off beyond all their pair intersections. Join the end of L_i to the
start of L_(i+1), cyclically, using O(n) generic polygonal connector
segments. The connectors and designated segments can be made transverse
with no triple points and no overlapping intervals. There are O(n^2)
crossings in total. Choose an origin immediately before L_0, away from
all crossings.

In pairwise disjoint small disks around the binom(2n,2) designated
crossings, replace the one crossing by three transverse crossings of
the same two arcs, leaving their four boundary ports unchanged. For
example, introduce a Reidemeister-II pair next to the original crossing
and then forget over/under information. The oriented immersed curve is
still one circle, and every designated segment remains one contiguous
directed arc of that circle. The two visits to any of these three
crossings belong to its two designated arcs.

Reserve two of the three crossings in each disk. Prescribe opposite
square signs at those two crossings, measured at the visit on the
earlier designated arc L_i, i<j. Here a square sign means the freely
chosen orientation of Y in the dictionary, not a planar intersection
sign. There are exactly

    t = 2 binom(2n,2)

prescribed squares. The other crossings, including connector crossings,
are unprescribed.

The planar quartic graph of the immersion has O(n^2) vertices and comes
with its specified Euler circuit: traverse the immersed circle. Apply
the genus-zero case of
[the routed-word sphere construction](every-matching-is-a-pattern-of-a-sphere-euler-tour.md).
It produces a sphere on M_0=O(n^2) tetrahedra, an Euler tour of its full
dual, and one marked tetrahedron for every plane crossing, preserving
the order of all their visits. Extra tour excursions are at unmarked
tetrahedra. Thus both reserved crossings of every designated pair become
distinct marked squares after starring. Transport the t prescribed
orientations to these squares.

If necessary, pad the sphere until M>2t+6 by proper two-tetrahedron
pillow insertions along dual edges. This adds only O(n^2) tetrahedra.
The old Euler traversal of the selected edge is replaced by a traversal
through the new two vertices, using the three parallel internal edges
in succession. It preserves the complete ordered word of old marked
visits. The permitted size increments are two, which cause only a
bounded overshoot of the threshold. Now choose once and for all a
full-symmetric extension of the prescribed signs. This fixes the sphere,
X, Y, origin and direction. This choice is constructive, without an
efficiency claim: enumerate extensions lexicographically and reject the
finite list of residue-block obstructions until the first surviving one.

Given any target station matching tau on {0,...,2n-1}, consider its pair
{i,j}, i<j. Select the one reserved crossing in the L_i/L_j disk with
the required target sign at i. Do this for all n target pairs. Exactly
one selected crossing visit lies on each designated arc. No selected
visit lies on a connector. The restricted Euler word therefore reads
the selected visits in the order 0,1,...,2n-1, and the selected crossing
pairs are exactly tau. Their transported square orientations give all
the prescribed target signs.

Let S be the union of the n selected Y-squares. It contains both flags
of every selected station pair. Therefore the first return X_S reads
those flag pairs consecutively in precisely the target order, and
Y|_S has the target signed-matching formula. In particular

    (Y|_S)^2 = U|_S,

where U|_S is the adjacent-pair involution for X_S. Root the induced
action at the incoming flag of its visit on L_0. This is the first
selected flag after the fixed host origin, so no source-dependent
rotation is needed in the rooted construction.

## The quadratic lower bound for one fixed pair

A subset of n Y-squares of one fixed pair (X,Y) determines one induced
unrooted action. Let U_n count full-symmetric signed-matching actions
up to simultaneous conjugation. The fixed-root count and the free
action of the 2n station rotations give

    U_n = (1-o(1)) (2n)! / (2n n!).

This is the all-source count in the square-root dictionary; the
exceptional relative proportion is O(2^(-n/2)). Universality of a single
pair consequently forces

    binom(M,n) >= U_n.

Stirling's formula gives

    log U_n = n log n + n log 4 - n + o(n).

Combining this with binom(M,n)<=(eM/n)^n proves

    log M >= 2 log n + log 4 - 2 + o(1),

and hence the stated constant 4/e^2. Allowing additional choices of
root or direction changes only polynomial factors and leaves this
constant unchanged. The bound already uses only full-symmetric target
actions, though the construction contains all target signings.

## One smaller unlabelled sphere with variable generators

The common expanding Euler host in
[the routed-word theorem](every-matching-is-a-pattern-of-a-sphere-euler-tour.md#one-expanding-sphere-can-carry-all-the-patterns-at-the-logarithmic-cost)
is a single sphere with M=O(n log(n+1)) tetrahedra whose Euler tours and
selected n chambers realize every matching. Choose its initial constant
large enough that M>2n+6. This is done in choosing the expanding seed,
without appending a long narrow padding chain to an expander.

Star this one sphere once. Given a signed matching, choose its Euler
tour and n selected chambers as in that theorem, and prescribe the n
target signs. The sign-extension estimate supplies a full-symmetric
orientation of the remaining squares. The induced first-return action
is the desired one. Starring changes size and expansion by constant
factors, because it replaces every dual vertex by one connected K4
cluster of bounded size while retaining the old adjacencies.

The mesh is fixed in this last construction, but X and Y depend on the
target. In the quadratic construction the mesh and both generators
are fixed. This difference is exactly why the binomial lower bound for
one fixed pair does not apply to the logarithmic-size common mesh.

Neither construction gives superexponentially many unlabelled spheres:
one sphere carries all the stated first-return actions. They give an
all-size positive realization theorem and an exact price for fixing
the ambient generators as well as the ambient sphere.
