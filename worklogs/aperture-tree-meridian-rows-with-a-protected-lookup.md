# Exterior aperture trees record sets while leaving a lookup intact

This is a sufficient geometric condition for a set-valued row write.
It uses the existing band-tree principle, not a new general routing
bound. Its difference from a native star reset is that the record is
an exterior link component and the protected lookup is never changed.

Let a triangulated S^3 carry disjoint stationary link components
L_1,...,L_q and a protected lookup subcomplex P. Reserve a short product
segment on each component outside P. Components may be knotted. For a
requested set S of k distinct components suppose the following actual
relative charts are supplied.

* Each selected segment has a small product ball B_i, meeting the
  stationary link in just that segment.
* The B_i are joined by a tree of disjoint 1-handle tubes. Tube interiors
  avoid the stationary link, P, and all older row markers. Attachment
  disks on every B_i are disjoint and avoid the strand ends.
* The entire tree of balls and tubes, including its fixed outer
  frontier, has a paid product/vertex chart of size R. This is a
  material chart bound, not merely the number of edges of an abstract
  connecting tree.

Then one can add an unknotted row component C_S with

    lk(C_S,L_j) mod 2 = 1 exactly when j is in S,

using O(k+R) tetrahedra of relative replacement/refinement. Every cell
outside this support, and in particular P and all its lookup faces,
remains unchanged. Thus one full lookup is returned literally. The
cost contains no q or positional term beyond the stated chart R.

## Relative construction and its sphere certificate

The union N of the balls and tubes is a PL ball: attaching a tube
between two different current components joins two balls to a ball,
and the incidence graph is a tree. Each selected stationary segment
has a bridge disk inside its own B_i. Its boundary arc can avoid the
finitely many tube feet. The disks are mutually disjoint. Consequently
the k source segments form a simultaneously boundary-parallel tangle
in N. In particular their exterior is a genus-k handlebody with an
explicit bridge-disk system; no separate complementary-disk search or
arbitrary endpoint correspondence is being assumed.

Take a little transverse meridian disk D_i around each source segment.
Along each tree tube attach one narrow band joining the corresponding
disks. At a ball of higher tree degree the band ends can be placed in
any inherited order around D_i; no separately prescribed permutation
of these ends is needed. The local disks and bands are disjoint except
at the intended attachment intervals. Their union D is an embedded
disk: k disks joined by k-1 bands along a tree are connected, orientable
and have Euler characteristic one. Orientations can be chosen along
the tree; the mod-two assertion needs no orientation convention.

The interior of D crosses each selected source segment once and misses
every unselected source. Its boundary C_S is disjoint from the whole
stationary link, is an unknot, and has exactly the asserted linking
vector. Knotting of the source outside N is immaterial.

The meridian disk in a vertex ball with d incident tube feet has O(d)
band-end data. Each tube carries just one rectangle. Triangulate these
actual disk and product charts, keep the old outer frontier by a
relative collar, and cone the remaining local ball boundaries. The
total size is O(k+R), with C_S an edge subcomplex. Replacing the old
N by this ball relative to its whole boundary preserves S^3. This
argument uses the supplied native/product charts, not a free change of
the registered outside boundary.

## Iteration and readout

For a sequence of requests S_1,...,S_m, supply each aperture tree in the
then-current complement of the protected lookup, the stationary link
away from its selected segments, and the earlier row markers. With
chart sizes R_i, the total cost is

    N_initial + O(sum_i (|S_i|+R_i)).

The finite distinction between stationary and row components recovers
the unordered family of incidence vectors from pairwise linking
parity. Individual component names can be forgotten: this only
permutes the values and the rows. No chronological order, bridge
disks, connecting bands or source meridian basings are needed for the
inverse. Their material construction costs were nevertheless charged.

The older [unordered commutator-packet construction](unordered-commutator-packets-as-permutation-records.md)
uses the same tree-band topology for a different invariant. Here the
row is already visible in ordinary linking homology, and is an unknot.

A cheap reusable aperture supply is still missing. In particular, an
unmarked path in the dual graph does not by itself supply a narrow
product tube of constant cost or justify passing through a protected
row. A rich set family with subentropy sum R_i would be a positive
solution; the present lemma isolates that measurable condition while
eliminating any need to restore a split native lookup star.
