# Choosing the parallel-transition orders before meshing a word

The [shared grid disk](shared-grid-disk-for-anchored-positive-words.md)
allows another freedom in the positive construction. The chronological
order of the points within each grid cell is a convenient representative,
not part of the free-group word which must be recovered. One may choose
these orders jointly to simplify the handle pairings. This is a choice
of the construction, not a free geometric permutation of a disk already
carrying a tangle.

## The exact permutation quotient

Fix a finite balanced directed multigraph Q on the alphabet vertices.
Let E_(i,j) be its set of n_(i,j) distinct arc copies from i to j, and
put E equal to their disjoint union. Include an anchor vertex z with
one incoming and one outgoing arc. For the uniform family in the grid
note, n_(i,j)=r for ordinary pairs except n_(1,1)=r-1, and there is
one arc each from z to 1 and from 1 to z.

At every vertex v choose a bijection

    P_v : E_in(v) -> E_out(v).

Together these maps form a permutation sigma of E: after traversing
e, continue along P_head(e)(e). Its cycles are the directed circuits
of the resulting pairing system. Restrict to the systems for which
sigma is one cycle. They give one knot in the fixed handlebody, with
each arc of Q represented by its central-ball event edge and P_v
represented by the proper tangle in handle v. The cyclic vertex word
is read in the marked free basis.

The group

    A = product_(i,j) Sym(E_(i,j))

acts on these systems by sigma -> alpha sigma alpha^(-1). It preserves
all local domains and codomains, since alpha preserves both endpoints
of each directed arc. Its orbits on one-cycle systems are exactly the
anchored vertex words with the prescribed transition multiplicities.

To prove the forward direction, follow the cycle from the unique
outgoing anchor arc. Conjugation only renames copies of the same
transition, so the successive alphabet vertices are unchanged. For
the converse, follow two systems giving the same anchored word and
match their kth traversed arcs. This is a bijection preserving every
E_(i,j), and it conjugates the first successor permutation to the
second. It is the unique such conjugation: an element of A commuting
with a one-cycle sigma fixes the unique anchor arc, hence fixes all
its successors and is the identity. Thus the action is free and every
orbit has exactly

    |A| = product_(i,j) n_(i,j)!

members. This is an actual simultaneous-conjugacy quotient; no
independent relabelling at the two ends of a central event edge is
allowed.

For the uniform anchored family the outgoing-stack construction in
the grid note supplies at least

    [(gr-1)! / ((r-1)! (r!)^(g-1))]^g

different orbits. In particular the full word entropy survives the
quotient. The quotient does not supply additional distinguishable
spheres from different representatives of one word.

## What this permits geometrically

Fix once and for all the common central disk mesh, numbering the
points in each cell by their order along its diagonal. A pairing
system specifies which of these actual points are joined inside
each handle. Replacing sigma by a conjugate under A changes those
pairings at BOTH occurrences of each relabelled cell, and leaves
the central disk, its vertical event edges, and its port charts
unchanged. The resulting knot has the same anchored free word.

For each word we may therefore select whichever representative
admits the cheapest proved relative tangle construction. The strand
matching may differ from the chronological straight-segment model.
Any proper disjoint tangle with the selected pairing is allowed;
the fixed-scaffold certificate does not constrain its knotting.

This does not assert that two representatives have isotopic tangles,
that a cell permutation extends with constant mesh cost, or that a
pre-existing sphere can be changed for free. The selected representative
must be meshed from the start, with its actual end charts. Separate
choices at the two ends of one transition copy would generally change
the word and are not this group action.

Consequently a sufficient positive target is to find a subfamily of
exp(c m log g) of these orbits, for an absolute c>0, each having at
least one representative with total relative handle cost

    a_g m + B_g,             a_g=o(log g).

Here m=g^2 r, the central ball adds only O(m+g^2), the mark palette
is uniform, and B_g may be any finite fixed-g setup. No common
chronological lane order need be maintained in a proof of this
target. The group action identifies this extra construction freedom;
it does not yet establish the required cost estimate.

Root derived the orbit classification and its geometric scope.

## The one-hub specialization has an exact orbit count

In the hub construction at the end of the grid note, all the outside
pieces are fixed parallel packets. Label their connections by

    E = {anchor} disjoint-union ({1,...,g} x {1,...,r}),
    k = gr.

Identify the hub's two endpoint sets by these fixed outside
connections. Its variable matching is then a permutation P of E.
The union is one knot precisely when P is a single (k+1)-cycle.
There are k! such permutations. The group A=product_(j=1)^g S_r
acts by conjugation, fixing the anchor. As above, this action is
free, and its orbits are exactly the balanced anchored leaf words.
Thus the number of orbits is EXACTLY

    k! / (r!)^g >= g^k / (k+1)^(g-1).

The simultaneous relabelling keeps each outside packet's identity
pairing unchanged. It only changes the hub matching to be constructed.
This gives the most economical form of the target: one relative ball
with fixed end charts and fixed lateral boundary, one representative
chosen from each of sufficiently many conjugation orbits, and
O(k)+B_g cost for the entire rest of the sphere. The large number of
labelled cycles inside one orbit is not additional word entropy.
The routing agent independently checked the local domains under
conjugation, the anchored traversal bijection proving the converse,
and freeness: commuting with a single cycle while fixing its unique
anchor arc fixes every arc. The geometric statement correctly changes
both incidences of each transition copy before meshing; it charges no
free permutation of an already marked disk.
