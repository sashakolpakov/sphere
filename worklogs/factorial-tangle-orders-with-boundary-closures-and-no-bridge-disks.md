# Factorial word orders with boundary closures and no interior bridge disks

The [class-two decoder](cyclic-order-from-class-two-tangle-words.md) replaces
the full interior bridge-disk system in the degree-three word source by
actual boundary closures. Here is its relative geometry, its spherical
source, and a weaker positive realization target. No sublogarithmic mesh
bound is claimed.

## 1. One fixed linear boundary chart

Take a rectangular disk D, with a left subdisk containing r+1 mobile sites
p_0,...,p_r in a vertical ordered row, and a disjoint right subdisk
containing g stationary sites q_1,...,q_g. Use B=D x [0,1]. The stationary
arcs are q_j x [0,1]. The mobile arcs have the paired endpoints
(p_i,0),(p_i,1), and otherwise lie in the interior of B.

Reserve a strip from the left row to the left side of D. For each i the
boundary closing arc C_i runs from (p_i,1) straight left in the top face,
down the left side face at the same row coordinate, then straight right
to (p_i,0) in the bottom face. These are pairwise disjoint parallel arcs.
They avoid all stationary endpoints. The three folded rectangles making
this boundary strip have O(r+1) triangles after inserting these tracks.
The two end charts, with both site lists and their rooted oriented order
arcs, have O(g+r) triangles: the region between two subdivided interval
chains has a usual linear zipper triangulation.

Thus all mobile closures and endpoint orders have one actual common
boundary chart of O(g+r) cells. No independent endpoint permutation or
choice of a path through a punctured end disk is supplied for free. If a
collar is needed, use the same ordered strip at its two ends and the
linear product mesh. There is no competing port registration to overlay.

Let gamma_i be mobile arc i followed by C_i. The g stationary arcs form
a literal trivial tangle, so pi_1(B minus those arcs)=F_g. The ordered,
oriented stationary ends distinguish its meridian homology classes e_j.
The marked ball, its stationary arcs, the mobile arcs and the boundary
closure strip require only a fixed palette of cell roles. No interior
spanning disk is marked.

## 2. A degree-three spherical source with factorial choices

Colour all mobile sites by a=(12), and all stationary sites by b=(23).
In a time layer activate one mobile point while all other points remain
fixed. Its point-push P_(i,j) around stationary point j is defined using
the standard access arcs from the left cluster. After forgetting the other
mobile points, the access meridians for every active i agree with the same
free basis x_1,...,x_g, under the displayed boundary closure chart.

Each P_(i,j)^3 lifts to an isotopy-trivial homeomorphism, just as in
[the one-mobile disk calculation](free-point-push-words-in-a-degree-three-sphere-cover-kernel.md).
The additional mobile points cause no colouring exception. To check this
directly, express its supporting half twist by moving the chosen b-site
left past intervening sites, performing an adjacent half twist, and
undoing that transport. Passing another b leaves its colour b; passing
an a toggles its colour between b and aba. Hence the two local colours
are a and either b or aba, always distinct. The cube of that half twist
restores the transported tuple and lifts on its three-sheet two-point
disk. Its square is the required cubed pure point-push. Each complete
letter restores the entire ordered tuple, so this check applies at every
stage without a history assumption.

First give mobile arc 0 the reference word

    v=x_1^3 ... x_g^3.

Independently give mobile arc i, 1<=i<=r, the word

    w_i=x_pi_i(1)^3 ... x_pi_i(g)^3.

Activate the mobiles sequentially, and their letters sequentially. They
all return to their prescribed sites after each letter. This is a genuine
pure braid, with the actual endpoint chart of section 1. Other mobile
strands may have nontrivial earlier portions, but during a current layer
they are stationary; the local monodromy test is therefore unchanged.

Outside B close the mobile packet by a standard (r+1,1) torus-unknot
braid in its left cylinder, and the stationary packet by a (g,1) torus
unknot in its disjoint right cylinder. Initially the result is a split
two-component unlink with colours a,b. Both closing pieces have O(g+r)
fixed charts. Its connected three-sheet cover is S^3. Every inserted
cubed point-push lifts isotopically trivially, so every varied cover is
still S^3. The reference and mobile order are retained by their actual
boundary ports, not by numerical labels.

The class-two lemma now gives exactly ((g-1)!)^r distinct intrinsic
cyclic-order records. In particular it retains factorial entropy per
variable arc without full stationary bridge disks or common loop basings.

## 3. A weaker realization suffices, without a covering at all

There is an additional useful relaxation. Suppose any actual triangulated
ball B carries the chart of section 1, a stationary tangle, a
reference mobile arc and r variable mobile arcs. It need not be the
specified braid. Require only that all gamma_i have abelianization

    3(e_1+...+e_g),

and that the class of gamma_i gamma_0^{-1} in gamma_2(G)/gamma_3(G),
where G is the stationary-tangle exterior group,
has the triple-coordinate values 0 or -9 prescribed by the desired
cyclic order pi_i. The class-two lemma recovers all these cyclic orders.

The stationary tangle need not even be trivial: the
[canonical class-two exterior calculation](class-two-permutation-readout-for-arbitrary-stationary-tangles.md)
identifies gamma_2(G)/gamma_3(G) with exterior_square(Z^g) for arbitrary
proper arc tangles. Actual ordered meridian ports suffice.

Thus the mobile arcs may have arbitrary internal knotting, and their
words may differ from the displayed positive words by terms invisible
to these class-two triple coordinates. Simultaneous meridian
basis-conjugations are also permitted. Reproducing the full nonabelian
word or the old bridge-disk geometry is unnecessary for this decoder.

Double B along its ACTUAL triangulated boundary, keeping one half and
the stated subsets marked. Its double is S^3 and the marked half retains
exactly the same exterior-group and triple-coordinate data. If b counts all
cells of the supplied relative ball, the double and finite-role encoding
cost O(b+g+r) tetrahedra. This argument permits the relaxed tangles;
their degree-three branched covers are not asserted to be spheres.

Consequently a family of these relaxed balls with

    b <= B_g + a_g r g,        a_g=o(log g),             (1)

and independently variable cyclic orders would already give
superexponential sphere growth. Its logarithmic input count is
r log((g-1)!)=Theta(r g log g). All finite-palette losses are exponential
in the realized sphere size. For each fixed g, the finite setup B_g may
be absorbed by taking r large. The same criterion applies to the actual
branched-cover family, using its complete three-sheet pullback and the
[variable-base projection inverse](variable-base-branched-cover-inverse-by-chamber-blocks.md).

## 4. A single-mobile block variant

One may instead concatenate the reference and the r variable blocks on
one moving strand, as in the original point-push source. At block ends it
returns to its base site. A retained empty root collar can carry short
transverse whiskers at these ends and one longitudinal side rail. Each
mobile block, its two whiskers and the intervening rail form its actual
closed loop. The root collar has constant work per visit; the additional
block ladder has O(r) marked cells.

This variant requires that literal root collar and its endpoint pads in
the supplied mesh. An arbitrary already-meshed tangle does not receive
unpriced interior whiskers. The separate-proper-arc model above avoids
this condition by putting every closure endpoint on the fixed boundary
from the outset.

The new conclusion is an inverse and a geometric relaxation, not a proof
of (1). It removes all interior stationary disk markings and replaces
exact free-word retention by a second-order commutator condition, while
keeping factorially many independently repeatable records.
