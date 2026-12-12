# Two Jordan curves give sphere donors with selectable packet order

For each subset of \(q\) ordered packets there is a four-vertex generalized triangulation of \(S^3\) with \(N=2q+2\) tetrahedra. Two opposite edges run through **all** the tetrahedra. The cyclic orders around these edges record the original order and the selected subset. One flagged tetrahedron recovers both orders. In particular there are at least \(2^q/(24N)\) unmarked isomorphism classes in this zero-off-axis family. Each donor individually realizes a radix pass. A sequence of \(\lceil\log_2 q\rceil\) such orders can specify an arbitrary permutation of the packets.

## From two Jordan curves to two opposite edges

Let \(\alpha,\beta\) be simple circles crossing transversely on a 2-sphere, with positive even intersection number \(N\). Form a four-coloured graph whose vertices are the crossings. The two colours 0 and 1 mark the \(\alpha\)-arcs according to which side of \(\beta\) they occupy. Similarly colours 2 and 3 mark \(\beta\)-arcs according to the side of \(\alpha\). At each crossing each colour occurs once. Use a tetrahedron with vertices of colours \(0,1,2,3\) at each crossing. An arc of colour \(i\) glues opposite-\(i\) facets by matching vertex colours.

Every three-colour graph is connected and describes a 2-sphere link. Indeed, it consists of one complete circle and disjoint chords on one side of that circle. In its drawing on the 2-sphere the uncut side is a face with the two colours of the complete circle alternating. Each face on the cut side lies on a single side of the other Jordan curve. Its boundary alternates between chords and arcs of a single colour of the complete circle. Thus all complementary faces are precisely the two-colour cycles used to build the vertex link. This verifies that there are four true vertices and every vertex link is a sphere. The residues on colours \(0,1\) and \(2,3\) are single cycles, so there is one true edge joining vertices 2 and 3, and one joining 0 and 1. Both edges occur in every tetrahedron.

The manifold is \(S^3\). Assign the values 0 to vertices \(0,1\) and 1 to vertices \(2,3\), and extend affinely on each tetrahedron. The portion on either side of level \(1/2\) is a PL regular neighbourhood of its respective edge. This follows locally by cutting each tetrahedron across the middle quadrilateral, or by passing to the derived subdivision and taking the regular neighbourhood of the full two-vertex subcomplex. Each edge has distinct endpoints and is embedded, so each neighbourhood is a 3-ball. The manifold is their union along their full boundary.

### Converse and upper bound for two full axes

Conversely, suppose every tetrahedron of a closed generalized triangulated 3-manifold contains each of two specified opposite edges and those edges have four distinct endpoints. Every tetrahedron then contains the four true vertex colours exactly once and every gluing preserves them. The level sphere above carries one quadrilateral per tetrahedron, with the two pairs of opposite sides distinguished by which edge's endpoint colour the original facet omits. Draw the two transverse midlines in each quadrilateral and continue straight across the gluings. For each direction the components are the edge links of the corresponding endpoint pair. Since each specified edge accounts for every occurrence, each direction is a single closed curve. It visits every quadrilateral exactly once, hence has no self-intersection. The two curves therefore have the Jordan-circle description above. In particular, the manifold is automatically a sphere even if this was not assumed.

After root and colour choices, cutting along the first Jordan circle leaves two disks. Their noncrossing perfect matchings of the \(N\) crossing positions specify the entire second circle and its coloured graph up to at most four side conventions. Consequently there are at most \(4\,\mathrm{Cat}(N/2)^2\le4^{N+1}\) rooted diagrams with the prescribed axes and directions. This also puts an exponential ceiling on what a single such donor can record. A fixed number of additional marked tetrahedra changes the ceiling by a polynomial factor.

## One selectable pass

Write the order along \(\alpha\) as
\[
0,\ a_1,b_1,\ a_2,b_2,\ \ldots,\ a_q,b_q,\ z .
\]
For a subset \(A\subseteq[q]\), give \(\beta\) the following order:
\[
0,\ (a_i,b_i)_{i\in A\ \mathrm{increasing}},\
z,\ (b_i,a_i)_{i\notin A\ \mathrm{decreasing}} .
\]
This circle exists with the indicated crossings. Join consecutive positions of the proposed \(\beta\) cyclically, alternating between the upper and lower disks bounded by \(\alpha\). In the upper disk the long chords between consecutive selected packets, including the end chords from 0 and to \(z\), have disjoint endpoint intervals along the displayed order of \(\alpha\). Each remaining upper chord joins consecutive positions \(a_i,b_i\) and therefore crosses none of them. In the lower disk the long chords similarly follow the complementary packets in reverse and the short chords join consecutive positions in the selected packets. The rule also covers an empty run, whose long chord is \(0z\). All chords on each side can be drawn disjointly. Their union is the single prescribed circle.

Fix as root the tetrahedron at 0 with an ordering of its four vertices. The face colours propagate uniquely through the connected table. Choose the two side-colour conventions so the forward \(\alpha\) walk starts with face 0 and the forward \(\beta\) walk starts with face 2. The marked table now recovers \(z\) as the predecessor on \(\alpha\), the packet pairs as consecutive positions from 0, and \(A\) as the packets between 0 and \(z\) along \(\beta\). This proves the claimed unmarked lower bound since a table with \(N\) tetrahedra has at most \(24N\) such flags. The two sentinel crossings are included in the displayed tetrahedron count.

## How the orders compose

Discard the sentinels and treat each consecutive pair as a packet with reversible orientation. Each pass sends the chosen packets to the front in order, followed by the others in reverse order. Give distinct \(h\)-bit keys to the packets and run one pass per bit, least significant first, selecting the packets whose bit is 0. After pass \(j\) the classes of low \(j\)-bit keys occur in a fixed order \(G_j\), with empty classes omitted. The induction starts with the empty key and satisfies
\[
G_{j+1}=(0G_j,\ 1\,\mathrm{reverse}(G_j)).
\]
It follows by preserving the zero group and reversing the one group. When \(h=\lceil\log_2 q\rceil\), any prescribed permutation of the packets results by assigning keys in the desired order along \(G_h\).

This last claim describes a sequence of marked sphere tables. A count of distinct final spheres requires a geometric operation that makes the packet correspondence between successive passes readable inside **one** sphere. In these donors either full star exhausts the face table, so excision of that full star leaves no exterior to stack. Simply storing each of the \(h\) tables uses \((2q+2)h\) tetrahedra even before joining, whereas a \(q!\) count at cost \(O(q\log q/\log^*q)\) would retain the iterated-log gain. A sublinear marginal volume for additional passes on an existing set of packets would bridge this difference.

## Embedded fans have a linear residual cost

For comparison, suppose a generalized sphere has edges \(e=ab\) and \(f=xy\) with four distinct endpoints, both full stars embedded simplicial fans, degrees \(d,h\ge4\), and just one common tetrahedron. Let \(c\) count the tetrahedra incident to neither edge. Then
\[
c=n-d-h+1\ \ge\ d+h-6 .
\]
Indeed, \(x,y\) are consecutive in the simple rim of \(e\). Omit the three rim edges incident to at least one of them. Each of the \(2(d-3)\) boundary triangles over the other rim edges has an exterior tetrahedron. This tetrahedron cannot contain \(f\) because the boundary triangle contains neither endpoint of \(f\). It cannot contain \(e\) because the full star is embedded. Exchanging axes gives \(2(h-3)\) more required faces.

An off-axis tetrahedron can serve at most two of the listed faces in total. If it serves just one fan and has one corresponding pole, three other positions span at most two consecutive edges of a simple cycle of length at least four. With both poles, the remaining two positions give at most two listed faces. Repeated vertices in a generalized tetrahedron do not increase this bound: when all three other positions have to be rim vertices, two identical names allow at most two pairs with distinct names. If the tetrahedron serves both fans, it must have a position for each pole and two further positions disjoint from all four endpoints. Only the two faces obtained by omitting a pole qualify. Division by two proves the inequality. In the two-circle donors the union of the full stars still has well-defined complement of size zero, but both stars have the entire tetrahedron set as their intersection.

## Verification

The [native verifier](verify_zero_defect_radix_donors.py) constructs every subset for \(1\le q\le7\), checks sphere recognition, the four vertices, the degrees and uniqueness of the two axes, and reads back the subset. The unmarked signature counts at those sizes are \(1,2,3,6,10,20,36\). It also routes all 5,040 permutations at \(q=7\) and every permutation for the smaller sizes. For the positive gluing operation with embedded fans see [the two-axis join](edge-star-joins-with-a-readable-interval-of-donor-sizes.md).
