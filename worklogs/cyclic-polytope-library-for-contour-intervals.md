# A quadratic-size ball containing all intervals of a path

For a path with g edges and distinct vertices 0,...,g, there is an
explicit triangulated three-sphere with O(g^2) tetrahedra containing:

* a distinct physical edge (i,j) for every 0 <= i < j <= g;
* a triangle (i,j-1,j) for every j >= i+2;
* the original path as its consecutive edges.

The displayed two-complex L_g collapses to the original path. Its
derived regular neighbourhood is therefore a three-ball with O(g^2)
tetrahedra. After the two fixed subdivisions used for this neighbourhood,
each displayed edge is a path of at most four edges, and each displayed
triangle has a uniformly bounded subdivision. Thus the library has a
constant-length physical representative for every interval shortcut.
This is a simultaneous embedded library; its many interval disks are
not claimed to have disjoint interiors.

## An explicit surrounding sphere

Set n=max(5,g+1). Take the convex hull in R^4 of the n moment-curve
points (t,t^2,t^3,t^4), for t=0,...,n-1. Five of these points are affinely
independent by the Vandermonde determinant, and no five lie in an
affine hyperplane. This is a simplicial convex four-polytope, whose
boundary is a PL three-sphere.

Its facets are precisely the pairs of disjoint edges of the cyclic
order 0,...,n-1,0. This can be checked directly, without a face-enumeration
formula. A hyperplane through four vertices restricts to a polynomial
of degree four with those four parameters as roots. For one sign of
the leading coefficient, its two negative intervals must lie between
consecutive sampled parameters. This gives two ordinary consecutive
pairs. For the other sign, the two outside negative intervals must
contain no sample and the middle negative interval must be a gap.
This gives the pair (n-1,0) together with one ordinary consecutive
pair. Conversely the corresponding signed product polynomial is
nonnegative at every sampled vertex and zero at just the four chosen
ones, so each such set is a facet. There are n(n-3)/2 facets.

Every triple (i,j-1,j) lies in one of these facets. Use the pair
(j-1,j) and a disjoint consecutive pair containing i. Normally one of
i's two cyclic neighbours suffices; the endpoint case (0,1,2) uses
the pair (n-1,0). For n>=5 there is always such a choice. Consecutive
path edges and all other edges (i,j) also occur, since each nonconsecutive
(i,j) is a side of its displayed triangle. This proves the simultaneous
embedding and the quadratic tetrahedron bound.

## Collapse and interval disks

The triangle T_(i,j)=(i,j-1,j) introduces its long edge e_(i,j).
For j-i>=2 this edge occurs in no other displayed triangle except,
when present, T_(i,j+1). Delete triangles in decreasing j, using their
long edges as free faces. The remaining complex is exactly the path
0-1-...-g. Equivalently one may reverse the construction of all
right-extended interval words.

For fixed i<j, the triangles T_(i,i+2),...,T_(i,j) form an actual fan
disk bounded by e_(i,j) and the original path from i to j. Hence the
shortcut has the prescribed relative path class, with an embedded disk
certificate. Fan disks for different intervals can share triangles and
edges; their boundaries may interlace.

Take a closed derived regular neighbourhood of L_g in two barycentric
subdivisions of the surrounding sphere. Its tetrahedron count is at
most that of the subdivided sphere, hence O(g^2). For an embedded
elementary triangle/free-edge collapse the regular neighbourhood
changes by a ball attached along a disk; successively undoing these
tabs identifies this neighbourhood with a regular neighbourhood of
the original embedded path. The latter is a three-ball. This also
explains the ball conclusion directly from the collapse, with the
embedding hypothesis included.

## Scope for the lower-bound construction

This supplies a geometric library for the local child-block intervals
in the [high-arity grammar](high-arity-grammars-for-static-contour-intervals.md):
O(g^2) tetrahedra per hierarchy node and thus O(Kg) in total. It avoids
assuming that an arbitrary grammar complex has a three-dimensional
thickening. The particular interval triangles above have one explicitly.

The later variable-arity refinement uses d=floor(s^(1/3)) children at
a node of size s, stopping at constant-size blocks. Its telescoping
potential proves sum d^2=O(K). Thus the sum of the sizes of all these
separate local balls can be O(K), with hierarchy depth O(log log(K+4))
and O(log log(K+4)) joins per static query. The later
[linear hierarchy ball](linear-ball-for-a-hierarchy-of-contour-intervals.md)
uses lower cyclic balls with unused root ports to perform the actual
recursive child attachments at this same stock cost. It does not
install the query banks in the routing product.

The missing step is a relative way to attach many actual query rows
to these shortcuts with their correct bank order, at constant cost
per grammar use, while retaining the old exterior face maps. The
library is not already attached to the routing product. Its embedded
fan disks cannot all be treated as disjoint replacement supports.
Lifetime filtering remains an obligation for the older master-word
strategy. The newer static framed chord route can bypass that history
when its complete marked root charts are supplied. Neither route yet
has the required inexpensive query registration. The library alone
therefore gives no improved sphere count.

The routing agent independently audited the moment-curve facet signs
and count, the occurrence of every displayed triangle, the reverse
free-edge collapses and the regular-neighbourhood ball. The review
also checked that the two derived subdivisions give constant-length
shortcut paths. No query attachment or disjointness of the overlapping
fan disks was inferred from that review.
