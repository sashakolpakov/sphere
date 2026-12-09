# Linear class disks in the marked point-push exterior

The stationary registration has an explicit linear part: g disjoint
disk neighbourhoods retain all stationary segments and their class
identities. A genus-b relative handlebody remains unfilled, where
b is the number of request runs. This does not price that filling.

## Fixed outward arcs

Use the planar-tree and idle-end conventions of the support-exterior
note. Write b_j for the number of runs requesting leaf j. Choose
pairwise disjoint arcs delta_j from leaf q_j to boundary(D), avoiding
the tree except at q_j, and avoiding the rear root arc delta_0.
To construct them, continue each leaf through its outward pad side
to the boundary of a regular neighbourhood of the tree, then use
disjoint ordered radial arcs across the complementary annulus.
Their outside endpoints are chosen in the induced cyclic order.

The tree, outward arcs and pad rims have an O(g)-size planar coarse
chart. Each delta_j has only one marked pad-rim crossing; a long
geometric arc is not subdivided afresh per visit. Every selected
support removes the same short initial segment of delta_j, and
every other support misses that arc.

## One disk with a notch for each run

In W, the exterior of the support union V, put

    A_j = (delta_j x I) minus int(V).

V removes b_j disjoint notches from the leaf-side boundary of this
rectangle. Their depth is fixed by the leaf pad. Therefore A_j is
an embedded disk with O(b_j+1) boundary edges. These disks are
disjoint from one another and from delta_0 x I.

The boundary alternates between the b_j+1 remaining stationary
segments and b_j+1 arcs on boundary(W). One of the latter follows
the outside edge and the two idle end faces. The others follow
the exposed leaf-pad notches on boundary(V). The end-pad charts
include the two short radial spokes at each notch. Thus all these
are actual boundary incidences, not anonymous endpoints.

Fan A_j from a fresh face centre. Its boundary-relative regular
neighbourhood C_j is a ball with b_j+1 disk feet on boundary(W),
one at each alternating boundary arc. The stationary pieces have
their actual successive-foot incidences in this ball. Extend a
small strip past their free boundary edges before thickening if
necessary, so each stationary arc is interior except at its feet.

This ordinary disk-product neighbourhood, its feet and its retained
arc pieces have a mesh of O(b_j+1), with an absolute constant.
Relative collars absorb the new outer-frame and leaf-pad flags
at the same cost. Summing gives O(b+g), plus fixed-g setup. The
C_j are disjoint, and their one outside foot preserves the fixed
identity of each leaf j.

## A genus-b remainder

Cut W along delta_0 x I. Its unmarked version is a ball B. The
exterior of all stationary segments in B is a handlebody of genus
g+b: cut the genus-g+1+b handlebody from the support-exterior
theorem along the same nonseparating meridian disk.

After removing small stationary tubes, A_j becomes a proper disk:
removing collars of its alternating free boundary intervals leaves
a disk. Cutting along these disjoint disks is, up to collars,
the same as removing the relative neighbourhoods C_j.

The remainder is connected. Each C_j is a ball whose frontier
after its disk feet are removed is a connected punctured sphere.
Removing it cannot place different complementary components on
different parts of that connected frontier. Boundary components
not meeting the frontier cannot be created by the removal. This
argument also applies successively to the disjoint C_j.

Replacing b_j+1 disk feet by that punctured sphere increases the
boundary genus by b_j. Starting from B, the final boundary genus
is sum b_j=b. Cutting a handlebody along proper disks gives
handlebodies; hence the connected remainder is a genus-b
handlebody. This retains the actual stationary registration.

## What remains unpriced

All class balls, stationary segments and their actual feet now
have a proved O(b+g) mesh. The support union already has O(m)
exposed polygon fans. The remaining genus-b handlebody carries
the attachment of those class feet to that support boundary.
Its simultaneous meridians and relative filling cost are open.
Coning it, or choosing an arbitrary new boundary map, would
discard the registration that distinguishes the words.
