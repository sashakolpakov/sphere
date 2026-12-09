# One linear-size ball for the static interval hierarchy

For a path P with K edges there is a triangulated three-ball with
O(K) tetrahedra containing P on its boundary and a system of oriented
shortcut edges with the following properties.

* Every shortcut joins two original path vertices in increasing order.
* Every interval of P has a path of O(log log(K+4)) shortcut edges.
* Each individual shortcut has an embedded disk comparing it with
  its full interval of P, except when it is already a literal P edge.
* Shortcuts used on disjoint path intervals have comparison disks
  with disjoint interiors; they can meet only at shared interval ends.

Thus the separate local libraries can be attached recursively inside
one genuine ball at their linear total stock cost. This does not
install query lanes with prescribed bank orders. The construction is
static, and many overlapping intervals can still require incompatible
uses of the same shortcut or junction.

## A local ball with an unused root port

For d >= 3 use the lower moment-curve ball on vertices 0,...,d.
For d=3 this is one tetrahedron. For d>=4 its tetrahedra are

    {i,i+1,j,j+1},          i+1<j,

as in the direct cyclic-ball construction. It has O(d^2) tetrahedra
and O(d) boundary triangles. All consecutive edges and the root
edge f=(0,d) are boundary edges.

This ball contains every triangle T_(i,j)=(i,j-1,j) for j>=i+2.
If j>=i+3, use the tetrahedron {i,i+1,j-1,j}. If j=i+2<d, use
{i,i+1,j,j+1}; if j=i+2=d, use {i-1,i,j-1,j}, with i>=1. These
cover every case for d>=3. Let L_d be the complex consisting of
these triangles and the consecutive path edges. It contains every
shortcut (i,j). Its usual fan based at i compares (i,j) with the
path i,i+1,...,j.

The boundary triangle (0,1,d) is not a triangle of L_d. Star this
boundary triangle at a fresh interior point w. The subtriangle
(0,d,w) meets L_d exactly in the root edge f. This is the ROOT
ATTACHMENT TRIANGLE. It supplies an actual boundary port whose
other two sides carry no part of the interval complex.

For d=2 use the tetrahedron on 0,1,2,3, with interval complex the
triangle (0,1,2). Its root edge is (0,2), and use the unused boundary
face (0,2,3) for the same starred root port. For d=1 a tetrahedron
with a selected edge suffices; there are no proper shortcut fans.

Also star the other original boundary triangles once. At each
consecutive base edge choose one of its two incident boundary faces
and take the subtriangle coning that edge to the face's new centre.
These are the CHILD ATTACHMENT TRIANGLES. Distinct such triangles
have disjoint relative interiors. They may share rim edges or
vertices, which will not prevent successive ball attachments. The
root port is a different subtriangle from every child port when
d>=2. A terminal one-edge block has no child port to use.

Starring a boundary face replaces its single incident tetrahedron by
three, retaining all other faces and every old edge. Thus this costs
O(d) extra tetrahedra. If the face belongs to L_d, include its three
subtriangles in the refined interval complex. The root port still
meets that complex only in f, since its original face was unused.

## Gluing the hierarchy

Use the cube-root hierarchy on K literal path edges from the
[static grammar](high-arity-grammars-for-static-contour-intervals.md#linear-stock-with-doubly-logarithmic-query-length).
A node containing s>=8 edges has d=floor(s^(1/3)) balanced children;
blocks with at most seven edges are terminal. Give an internal node
the local d-edge ball above, and a terminal block of size s the
local s-edge ball. Initially all vertices of distinct balls are
separate occurrences.

For each child, identify its root attachment triangle with its
parent's selected child attachment triangle. Match the root edge
to the corresponding parent base edge in increasing endpoint order;
match the two fresh port centres to one another. Use the orientation
on the child ball that makes this boundary gluing orientation
reversing. Orientation choices of local balls do not alter the
incidence statements about their interval complexes.

Attach balls in parent-before-child order. Gluing a fresh ball to
a ball along one boundary triangle yields a ball. All unused port
triangles remain on its boundary: only the interior of the used
triangle has ceased to be an exterior face. Their shared rims are
ordinary boundary rims of successive ball attachments, not extra
identifications of triangle interiors. This proves by induction
that the entire assembly is one triangulated ball.

The child's interval complex meets its attaching triangle ONLY in
its root edge. Hence its intersection with the older interval
complex is exactly the intended parent base edge. The other two
glued triangle sides contain its fresh port centre and are not
interval-complex edges of the child. In particular they cannot
identify a different child shortcut with an unrelated parent edge.
Original path vertices identify only at the prescribed consecutive
interval endpoints. Expanding all nodes therefore gives a genuine
simple K-edge path, with K+1 distinct vertices, on the boundary of
the assembled ball. A triangle attachment preserves the boundary
status of its rim vertices and edges, so the terminal path edges
remain boundary edges.

The number of tetrahedra is O(sum d^2) over internal nodes plus
O(sum s^2) over the terminal blocks. The first sum is O(K) by the
cube-root potential proof. The terminal sizes are at most seven
and sum to K, so their contribution is O(K) as well.

## Actual interval paths and comparison disks

Each local shortcut edge (i,j) corresponds to the consecutive range
of leaf edges below children i+1,...,j. This orients every physical
shortcut from a smaller to a larger position on the final P. The
hierarchy's suffix/middle/prefix construction gives any interval a
path of O(log log(K+4)) such edges. This is a path in the assembled
ball, not a pointer to a disconnected local library. Its strictly
increasing endpoint positions prevent self-intersections.

For one local shortcut, start with its fan disk on the local base
path. On each base edge covered by that fan attach the child's
root-to-expanded-path disk, inductively. Each is glued along one
boundary edge of the disk constructed so far. Their interiors lie
in the distinct fresh child balls, and each meets the older ball
only at that gluing edge. The resulting surface is an embedded disk
with boundary the original shortcut and its expanded interval of P.
A shortcut which is itself a parent base edge uses just the child's
disk; a terminal literal edge needs no disk.

Disjoint leaf intervals use disjoint child subtrees except at shared
ends. At a local node their fan triangles use disjoint ranges of
original vertex indices, also except at a possible shared end.
Boundary-face subdivisions do not create intersections between
these disjoint fans. The assembled comparison disks consequently
have disjoint interiors for disjoint intervals. A canonical query
path may consist of several such disks meeting at its intermediate
path vertices, together with literal edges; this is a disk chain,
not an assertion that its unperturbed boundary is one simple bigon.

Several overlapping queries are different. The proof supplies no
disjoint normal banks for their disks and no fine-port permutation
inside a shared junction. Those are precisely the remaining
conditions needed to use this ball as a compression of the native
framed tangle.

Root constructed and checked the local ports, inductive ball
attachment, linear stock bound and embedded comparison disks.
The routing agent independently audited these arguments, including
the d=2 exception, the unused root face, preservation of the other
boundary faces under successive subdivisions, and the disjointness
of the expanded interval disks. The review did not assume that
overlapping query lanes can be attached with their required orders.
