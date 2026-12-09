# Two port rotations at a high-degree station

This separates a genuinely local station from a station whose port
correspondence travels through a three-dimensional ball. It gives an exact
positive transfer in the latter case, but does not supply a new cheap
permutation-tangle family.

## A spherical link cannot store factorially many local correspondences cheaply

Suppose a station's complete invariant consists of two rooted cyclic
orders on d ports and a correspondence between them, and this invariant is
recoverable from a spherical vertex link with L triangles and marks from a
fixed finite palette. Allow loops, multiple edges, marked corners, and a
bounded number of roots. There are at most C^L such marked links, with an
absolute C depending only on the palette.

An elementary encoding suffices. A connected plane map with E edges has a
plane spanning tree. Its plane-tree shape has at most 4^E choices. Cutting
open the tree leaves a disk; the other edges are noncrossing arcs in that
disk. Distributing their endpoints among the tree corners has at most
2^{O(E)} choices, and their noncrossing pairing has at most 4^E choices.
The rooted map is recovered from this code. A constant subdivision handles
generalized cells, and finite flags and colours multiply the count by
another constant to the power E. For a triangulated spherical link,
E=O(L).

It follows that a family realizing all (d-1)! relative cyclic orders needs

    max L >= c d log(d+1).

More generally, for any locally decodable family F of relative orders,

    log |F| <= C L_max.

The statement requires the correspondence itself to be readable from that
link. A correspondence carried by paths outside the link is not covered.
Nor does it prohibit one particularly complicated permutation from having
a short description or a short station.

There is an even sharper obstruction when the correspondence consists
literally of disjoint bands between two vertex disks in the spherical
link. If alpha,beta are their rotations, the dipole ribbon graph has d
edges, two vertices and c(alpha beta) faces. Thus

    2h = d-c(alpha beta).

Spherical planarity forces h=0, hence alpha beta is the identity. The two
orders are inverse cyclic orders, not independent. Here the convention
for beta includes the orientation of the second vertex disk.

## An actual ball tangle gives a sphere with the same port correspondence

Define a registered two-window station to be an actual triangulated
3-ball B with:

* two disjoint boundary disks P,Q, each containing d marked terminal sites
  in a rooted, oriented cyclic order;
* d disjoint properly embedded arcs, carried by the marked cell structure,
  each joining one site of P to one site of Q;
* no extra unnamed correspondence between the port chart and these actual
  arc ends.

Its permutation sigma is read by following the arcs from P to Q. The arcs
may be knotted or linked with each other. Let b be the total number of
tetrahedra after pricing the arc and port charts. Fixed finite role marks
on cells are permitted; arbitrary integer labels at the terminals are not
needed, since the rooted cyclic orders name the sites.

There is a marked S^3 containing exactly the same permutation data with

    at most C(b+d) tetrahedra.                            (1)

Indeed, double B along its actual boundary, retaining the two copies and
the original port/arc subcomplexes by finite marks. The double of a ball
is S^3, independently of the tangle. A constant relative subdivision, if
needed, distinguishes the two halves and the port disks. Their rooted
oriented port charts recover sigma from either marked half. The gluing
uses the same actual boundary triangulation, so there is no unpriced
overlay or port permutation.

Thus a family F_d of registered station balls of size at most b_d yields
at least

    |F_d| exp(-C(b_d+d))

unmarked sphere types of size at most C(b_d+d), up to the fixed root and
orientation convention. A sphere with N cells has only exp(O(N)) choices
of the finite marks used above. In particular,

    log |F_d| / (b_d+d) -> infinity                       (2)

would give the desired superexponential sphere lower bound. For a
factorial-sized family, b_d=o(d log d) is sufficient.

This is an exact positive transfer, not a construction of stations with
that bound. Merely assigning two independent rotations to a high-degree
abstract node does not supply the required ball and arc charts.

## Tree composition is additive, but does not make the registration free

Suppose each station additionally has a bounded number of disjoint
constant-size attachment disks, separate from its port windows and arcs.
Glue station balls along those disks according to a rooted binary tree.
Induction on the tree shows their union is a ball. Its total cell cost is
O(sum b_v), and doubling again gives S^3. Keep the actual joining disks
and their two side roles as finite marks; they recover the individual
station pieces. A root and local left/right marks recover their positions
in the tree.

Consequently, r independent choices from a station family F_d cost
O(r(b_d+d)) and contribute r log|F_d| bits before the exponential marking
loss. The gain per tetrahedron remains log|F_d|/(b_d+d). A tree therefore
preserves a genuine cheap high-degree station, but it cannot manufacture
one from unregistered port rotations.

For a station with one large old interface, (1) and the additive statement
apply only after that actual interface has been priced. A coned chart
transition can replace an already supplied disk chart at linear cost in
its two boundary descriptions; it does not prescribe an arbitrary
correspondence between unrelated terminal sets.
