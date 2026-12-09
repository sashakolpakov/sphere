# Shared-tree batches with private chord balls

The [full-link path construction](disjoint-chord-balls-from-arbitrary-link-paths.md)
can share a whole route tree between several chord insertions. The cost
is the number of distinct tree edges, not the sum of the individual
tree-path lengths. The retained chord balls can still be pairwise
vertex-disjoint.

Precisely, let F be an admissible embedded s-edge tree in the current
full link of U, with s >= 2 and with the physical-face hypotheses of
the native tree-write theorem. Choose 2k occurrences on its 2s-sided
boundary walk, representing 2k distinct unused true source vertices.
Suppose their prescribed matching is noncrossing in that contour
order. There is a simultaneous insertion with exact net cost

    4s + 13k - 4

tetrahedra. It retains the old V-star and all old cells, and gives one
new embedded three-tetrahedron ball for each matched pair. No two of
these balls share a true vertex.

The condition concerns the actual bank contour of F. A matching drawn
abstractly on the tree's vertex set is not automatically noncrossing
in this contour. Repeated occurrences of a true source vertex are
allowed in the unused contour, but only one occurrence of each of the
2k chosen true source vertices is used as a new chord endpoint.

## A polygon containing all the private chord collars

Perform the s-edge tree write, with fresh receipt w. Its 2s new caps
form the parameter edge-star (Uw)*C_(2s). Choose a disk with that exact
boundary occurrence chart. Draw the k prescribed noncrossing proper
arcs in its interior. Their endpoints are distinct, so they admit
pairwise disjoint closed narrow diamond neighbourhoods, each meeting
the outer boundary only at its two endpoints x_i,y_i.

Give diamond i the boundary

    x_i, a_i, y_i, b_i,

with a_i,b_i private interior vertices. Divide it by the new diagonal
x_i y_i into the two triangles x_i y_i a_i and x_i y_i b_i. The
complementary regions are disks. Even when x_i,y_i are adjacent on
the outer rim, the corresponding complementary region has the three
corners x_i,y_i,a_i (or b_i); the new interior chord is a different
physical edge from the old boundary edge with those endpoint names.
Triangulate all complementary regions without additional vertices.

Thus the disk D has boundary length 2s and exactly 2k interior
vertices. Its triangle count is

    f_2(D) = 2s + 4k - 2.

Replace the fresh cap star by U*D union_D w*D, retaining every old
parameter-boundary map. This is the native relative archive. At this
stage each new chord x_i y_i has the four incident tetrahedra with
opposite tips U,w and a_i,b_i. The archive pole w is shared, so a final
local change is needed to make the chord balls disjoint.

## Removing the common archive pole from every chord ball

For each i stellar-subdivide the actual BACKING face w x_i y_i at a
private vertex z_i. That face has two distinct incident tetrahedra,
w x_i y_i a_i and w x_i y_i b_i. Their four corners are distinct.
The subdivision replaces two tetrahedra by six, adding exactly four.
In particular the tetrahedra incident to the chord on this side are
now x_i y_i z_i a_i and x_i y_i z_i b_i.

Next apply the 2-to-3 move on U x_i y_i. The two relevant U-side
tetrahedra are U x_i y_i a_i and U x_i y_i b_i. Their new opposite
edge a_i b_i was absent. This move adds one tetrahedron and moves the
chord entirely outside U. Its exact star is now

    [x_i,y_i,z_i,a_i],
    [x_i,y_i,z_i,b_i],
    [x_i,y_i,a_i,b_i].

It is the embedded ball (x_i y_i)*cycle(a_i,z_i,b_i). All five of its
true vertices are distinct. Its six exterior triangles have different
true vertex triples, so none can be identified to another within that
ball. All three auxiliary vertices are private to pair i; the common
archive vertex w has disappeared from the chord star.

The diamond interiors are disjoint, and a triangle cannot contain two
of these matching edges. Therefore the backing face subdivisions and
the final flips have disjoint tetrahedron supports for different i.
They may be performed in any order. The selected source vertices are
also distinct, so the resulting chord balls are vertex-disjoint, not
merely disjoint in their interiors.

## Exact cost, inverse and iteration

The tree write followed by its archive leaves 2f_2(D) new tetrahedra
above the old triangulation. The private backing subdivisions add 4k,
and the U-side flips add k. Therefore the total net addition is

    2(2s+4k-2) + 4k + k = 4s+13k-4.

Only cells created in this batch are deleted or replaced. All old
cells and the V source chart retain their old face maps. Each new
chord's true endpoints give its material pair in the unchanged cyclic
source order. Its equator a_i-z_i-b_i-a_i is a local meridian. Against
the chord closed by its old two-edge V path it has mod-two linking
one, and against every other such matching cycle it has linking zero.
The proof is exactly the private-ball intersection calculation in the
single-path theorem.

Consequently several batches can be performed using trees in the
current full U link. Previously created chord balls have no U corners
and are never modified. Every batch uses unused source endpoints;
its helper tree may pass through old helper edges. The bound for an
adaptive collection of batches is

    8m + sum_j (4s_j+13k_j-4),

starting from C4*C_(2m), before a fixed-factor encoding of the finite
roles. In particular the shared-route charge is sum_j s_j, not the
sum of the k_j individual path lengths in F_j.

## Quantitative scope

This is an actual sharing improvement when many routed pairs use the
same tree edges and are noncrossing in its bank contour. It does not
assert that an arbitrary matching has such a cheap batch tree.

For one fixed supplied contour with 2s positions, the number of ways
to choose 2k endpoints and a noncrossing matching is at most
binomial(2s,2k) times the k-th Catalan number, hence exp(O(s)). Thus
varying only the matching inside one fixed batch does not give an
entropy gain. The remaining constructive target is an adaptive family
of actual shared trees whose distinct contour registrations carry
superexponential source data while their total s_j is below that
information scale. No such family is proved here.

## Independent audit

The receipts agent independently checked the disk Euler count, the
disjoint stellar and flip supports, the three surviving tetrahedra at
each chord, and the exact 4s+13k-4 cost. The private backing subdivision
is essential: without it every chord ball would still contain the
common archive vertex w. No additional native run is claimed for this
simultaneous version.

The words agent separately checked the complementary polygon
triangulation, including adjacent matched endpoints, and the same
cost and persistence calculations. That audit also confirms that
matching endpoints and the private diamond vertices make the final
ball vertex sets disjoint.
