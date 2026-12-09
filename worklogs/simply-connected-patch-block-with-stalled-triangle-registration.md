# A sphere patch block where bad-bundle registration does not start closure

The [nonabelian bad-bundle support theorem](nonabelian-support-of-bad-patch-bundles.md)
does not by itself make all other bundles recoverable by two-known-side
triangle propagation. The following example is an actual complete
Heegaard diagram of S^3 in that theorem's setting. It has

    W=5, C=1, b=4=W-C, e=10, genus=10, crossings=22.

The good triangle complex is simply connected (indeed collapsible).
Nevertheless, after every bad bundle is registered, no good triangle
has two registered sides, and no unregistered edge is a triangular
free edge. This example costs only a constant amount to describe. It
does not give large registration entropy or obstruct other decoders.

## The actual patch data

Let G be K5 on patch vertices 0,1,2,3,4. Orient e_ij from i to j for
i<j. Use one red generator for each of these ten edges. The good
triangles are

    013, 023, 024, 034, 124, 134.

There is one bad singleton blue curve for each edge of the path

    D = {01,12,23,34}.

Number the ten blue curves by these actual cyclic words:

    1: e01 e13 e03^-1       2: e02 e23 e03^-1
    3: e02 e24 e04^-1       4: e03 e34 e04^-1
    5: e12 e24 e14^-1       6: e13 e34 e14^-1
    7: e01                 8: e12
    9: e23                10: e34.

Here is a full planar spot-map specification. On each positive red spot,
put its incident return numbers in increasing circular order. On its
negative spot put them in reverse order. Match equal return numbers
across the two spots. For a positive letter e, the crossing enters e-
and leaves e+; for e^-1 it enters e+ and leaves e-. Join each outgoing
spot occurrence to the incoming occurrence of the next letter of its
own word. This specifies all turns, all spot rotations and all mates.

The turn map is connected and has twenty vertices, twenty-two edges,
and four faces of lengths 34,4,3,3. It is therefore a connected plane
map. Every mating reverses its two circular orders by construction.
Gluing the ten spot pairs makes a genus-ten oriented surface carrying
the ten specified disjoint simple blue circles. Every red and blue
curve has degree at most three.

Assign e_ij- to patch i and e_ij+ to patch j. Every good turn stays in
its patch; a singleton curve on e_ij has its one turn from patch j to
patch i and is bad. Each patch has four spots. Its graph of good turns
is connected (the verifier checks all five), so the split-patch
construction makes exactly these five vertices. Bundle multiplicity
is one. Thus these are literal inputs to the patch definition, not a
hypothetical abstract triangle presentation.

## The diagram is a sphere and the good complex is simply connected

Set the four bad generators equal to the identity. Name the other six

    x=e02, y=e03, z=e04, u=e13, v=e14, w=e24.

The good relations become

    u=y, x=y, xw=z, y=z, w=v, u=v.

The five two-letter equalities form a tree on these six names, so all
names equal one a. The remaining relation gives a^2=a, hence a=1.
The full Heegaard presentation is trivial. Its square exponent matrix
has determinant +1 with lexicographic edge rows and the displayed return
columns. Thus the
blue homology classes are independent and their simultaneous cut is
connected and planar: they are a complete meridian system. The
resulting closed orientable manifold is simply connected, hence is
S^3 by the three-dimensional Poincare theorem.

Contracting the spanning tree D in the good complex gives precisely
the same six-generator presentation, so pi_1(Y)=1 too. There is even
an explicit elementary collapse of Y to a tree: remove successively
the face/free-edge pairs

    (013,01), (124,12), (023,23),
    (134,13), (024,24), (034,03).

The remaining graph has edges 02,04,14,34 and is a tree. Notice that
the first three free edges belong to D. This collapse does not provide
ordinary triangle registration: its first face has two unknown sides.

## What the current inference cannot do

The numbers of D edges on the six good faces are respectively

    1, 1, 0, 1, 1, 1.

Thus closure from the fully registered D has no first step. The
unregistered edges have good-face degrees

    deg(02)=2, deg(03)=3, deg(04)=2,
    deg(13)=2, deg(14)=2, deg(24)=2.

No unregistered triangular free edge is available either. After setting
D to one, every relator still contains two or three DISTINCT unknown
names. Free cancellation and the persistent within-return odd-run
rule have no first target, just as ordinary triangle closure has none.

One additional bundle seed is enough here: the five two-unknown
triangles then propagate its value along the equality tree, registering
all six unknown edges. Consequently the example refutes only a
zero-extra-registration deduction from the support theorem, even at
equality and with H=1. It does not refute an O(b) extra seed bound or a
linear-bit residual-block dictionary. The algebraic elimination of
the equality tree suggests such a block dictionary, but identifying
these residual blocks across the actual unknown mating table is part
of that dictionary's work.

More generally, registering D and closing every available triangle
leaves a native presentation on the unregistered bundle edges whose
nonempty good relators have length two or three and distinct edge
names. Its group is trivial: D normally supports pi_1(Y), and each
propagated edge was already a consequence of the good relations.
This does not force a one-letter relator or a free unregistered edge,
as the displayed actual sphere block proves.

## A connected parameter family requires linearly many additional seeds

Take r copies of this block. Identify the outgoing bad edge 23 of one
copy with the incoming bad edge 01 of the next, matching their endpoints
in the displayed direction. Within an intermediate block these two
gluing edges have disjoint endpoints. Keep only one copy of the shared
bad singleton return. No unknown edge is identified with an edge of
another block.

This has a literal planar-map construction. Amalgamate the two turn
maps along the singleton turn edge and its two spot vertices. Put the
two drawings on opposite banks of this edge. If its good return names
in the two copies are a and c and its shared bad name is d, the new
positive spot order is (a,c,d), and the negative order is its reverse.
These are exactly the spliced old circular orders. All other spot
rotations and all old return words remain unchanged. Iterating gives
one connected plane map; every edge-amalgamation reduces the sum of
the two face counts by one. Equivalently, order the good returns by
block and then by their old number, put all distinct bad returns last,
and use increasing positive and decreasing negative rotations as above.

The parameters are

    W=3r+2, C=1, b=3r+1=W-C,
    e=g=9r+1, I=21r+1, turn-map faces=3r+1.

Every red and blue curve still has degree at most three. The shared
red edge acquires two good incidences and retains just one bad
incidence. Every patch has at most seven spots. Its local good graph
is either an old connected local graph or two such graphs joined at
the common bundle class, hence is connected. Thus these are again
the actual split-patch vertices, with no unseen vertex splitting.

The bad bundles form a spanning tree: two old trees have been joined
along an edge at each step. The good complexes meet only in that edge,
so their union is simply connected by van Kampen. Killing the bad
generators in the full presentation leaves r independent copies of
the six-generator trivial block. Hence the full group is trivial and
the square intersection matrix is unimodular. The complete diagrams
therefore again give S^3.

After D is registered, each block retains its own six unknown edges
and every one of its triangles contains at least two of them. No
triangle uses unknown edges of different blocks. Thus at least one
additional bundle seed is necessary per block, even if all other
blocks have already been completely registered. One per block also
suffices. The exact additional seed count is r=(b-1)/3.

Consequently even a connected, simply connected good complex with a
bad spanning TREE can need Omega(b) additional seeds for this decoder.
Neither the normal-generator count (zero here) nor C (one here) bounds
that cost. An O(b) bound remains possible, and would be useful when b
is small; this construction does not contradict it. The partition is
an explicit allowed partition, not a claim about the output of every
separator algorithm.

The [verifier](verify_stalled_patch_block.py) checks the exact turn and
mate permutations, plane-map face counts, every split-patch component,
the unimodular matrix, triangle closure and the six collapse predicates.
It also checks the parameter family's map, patch and stopping counts
for r=1,...,8; the all-size plane-map gluing is the preceding proof.
It is a complete-Heegaard certificate in the patch theorem's own
setting. It does not assert that these are native alternating 01/23
crystallization words or that this particular partition is selected by
the asymptotic separator algorithm.
