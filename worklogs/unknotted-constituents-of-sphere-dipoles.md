# Unknotted constituents of sphere dipoles and an off-diagonal splice

The six-cube bipyramid seed has an unknot for each of its 15 pairs of
long diagonals. In an ordinary chain of these seeds, all \(\binom p2\)
pairs are still unknots, where \(p=4r+2\) for \(r\) seeds. A choice of
seam maps makes the entire \(p\)-edge spatial dipole planar. This gives
a factorial number of *marked
pairings* that admit unlink resolutions. The tetrahedron cost of
retaining the pairing after all marks are erased remains open.
[Seed, native cube table and ordinary splices](high-genus-normalizations-in-sphere-dipoles.md)

## A disk certificate and its behavior under connected sum

Write \(e_i\) for the rank-03 diagonal of cube \(i\) and
\(K_{ij}=e_i\cup e_j\). The interior of each edge is embedded, and its
endpoints are the two distinct poles. In each cube the six orders of
the three coordinate steps give six paths of cubical edges from
rank 0 to rank 3 through ranks 1 and 2. Each path is embedded, since
its vertex ranks strictly increase.

If two cubes have a common such path \(P\), their constituent
\(K_{ij}\) bounds a disk. In each abstract cube cone \(P\) to the
midpoint of its long diagonal. This disk has boundary \(P\cup e_i\)
and meets the cube boundary just in \(P\). It stays embedded in the
quotient since the open cube embeds and the image of \(P\) embeds.
The disks in two different cubes meet exactly in \(P\), so their
union is the required embedded disk. This also works in cubes whose
boundary corners are identified. In the seed every pair of the six
cubes shares a path. The checker reads the three edge IDs in each
flag from the tetrahedral face table. [Native verifier](verify_dipole_constituent_knots.py)

Suppose two sphere dipoles are spliced along embedded port cubes with
diagonals \(u,v\). Their boundary squares form a separating sphere in
the new manifold. A constituent from one summand has its original knot
type, since it lies in the punctured summand and the two possible
complementary balls are homeomorphic relative to the seam. If \(e_i\)
and \(e_j\) come from opposite summands, their constituent intersects
the separating sphere just in the two poles. Close the arc on either
side by a simple arc in the seam from pole to pole, smoothing the
corners. In the original port ball that arc and the straight diagonal
cobound a disk. The sphere therefore gives the connected-sum
decomposition
\[
                         K_{ij}=K_{iu}\mathbin{\#}K_{vj}.
\]
Orientations of the summands can be chosen for this formula. In
particular a sum of two unknotted constituents stays unknotted.
Induction gives the assertion for all \(\binom p2\) edge pairs of every
ordinary chain.

## A common path for a linear number of diagonals

In the seed the four cubes in each of the sets
\[
          \{0,1,2,3\},\qquad \{0,1,4,5\},\qquad \{2,3,4,5\}
\]
share one increasing path. Take the first set. The common path is
specified by an order of the three axes in each embedded port cube.
At each connected sum choose the unique permutation of the axes
taking the outgoing port's ordered flag to the incoming one.
The paths then agree on the actual seam, including the identities
of their three edges. Each new block adds two surviving diagonal
edges to the common book of disks. After \(r\) blocks there are
\(2r+2\) distinct diagonals with disjoint disk interiors ending on
the same three-edge path \(P\).

The same seam preserves the second four-page book. The flag orders of
the two paths in port 0 are \((2,1,0)\) and \((1,0,2)\), while in port 1
they are \((1,2,0)\) and \((2,0,1)\), respectively. The axis permutation
\((0,2,1)\) takes the latter orders to the former. Both common paths
\(P_1,P_2\) therefore persist all the way through the chain. Their
interiors are disjoint, since in an embedded terminal cube their
rank-01 and rank-23 edges differ and hence so do both intermediate
vertices. The two books cover all \(4r+2\) long diagonals.

To see that the entire spatial dipole is planar, fix one terminal
diagonal \(e_*\) and take its two disk pages, one to each path. They
meet just along \(e_*\), by radial projection from the midpoint of this
embedded terminal cube. For each other diagonal keep one page to its
corresponding path. The union is an embedded suspension of a tree.
The tree has vertices \(P_1,P_2\) and all the diagonals, with one
edge per retained page. Away from small balls about the two poles
this suspension is a PL product of the tree with an interval. Its
oriented regular neighbourhood there is a disk times an interval:
thicken each tree vertex to a disk and each tree edge to a band in
the transverse section. The cyclic orders of incident sheets are
constant along the interval. In this product the diagonal strands
are copies of the interval at distinct points of the transverse disk.
A simple circle in its interior through all these points, times the
interval and coned off inside the two end balls, is an embedded
sphere containing the full dipole.

For any prescribed perfect matching
of \(2m\) such strands, join the corresponding points of a transverse
disk by disjoint arcs. Such arcs exist inductively since a union of
disjoint arcs with endpoints in the interior leaves the disk
connected. Use the same arcs in both end balls. The strips obtained
as the arcs times the interval are disjoint spanning disks for the
resulting \(m\) circles. Thus every one of the \((2m-1)!!\) matchings
admits a simultaneous unlink resolution. Unit integral surgeries
on this unlink yield \(S^3\), as each unknot surgery takes place
inside its own ball.

There is a concrete cost when both endpoint resolutions must be drawn
on the existing pole links. For a link with \(O(p)\) triangles truncate
each strand endpoint in a constant-sized template, fixing one
boundary point there. Put the disjoint arcs in normal form in this
punctured surface. In each triangle the counts of the three possible
arc types specify their disjoint arrangement, and the order along
each common edge determines how arcs continue. A system using at
most \(L\) normal arcs therefore gives at most
\[
                    \binom{L+Cp}{Cp}
\]
possible sets of multiplicities, for an absolute constant \(C\).
This is exponential in \(p\) when \(L=O(p)\). The estimate is relative
to the given assignment of strand names at the endpoints. It makes
explicit what a linear-cost construction must improve if it is to
encode all matchings. A distinct marked pairing alone gives no
multiplicity statement for unmarked sphere triangulations.

## An off-diagonal splice with a facial certificate

Use two copies of the numbered bipyramid seed. In the rank-0 links
delete facet 0 from each copy; in the rank-3 links delete facet 1
from each. At each extreme glue the triangular boundaries by
\(j\mapsto h-j\pmod3\) in the original oriented facet coordinates.
Retain the seed registration on all pairs that survive. Each side
now has an unregistered rank-0 facet 1 and an unregistered rank-3
facet 0. Register the former with the latter in the opposite
summand by \(j\mapsto s_i-j\pmod3\), where \(i=0,1\) names the summand
of the rank-0 facet. The result has ten cubes and sixty tetrahedra.

At \((h_A,h_B,s_0,s_1)=(1,2,0,0)\) the resulting filled
3-manifold is \(S^3\). For a direct certificate number the surviving
rank-0 facets first by summand, then by their original facet number
in increasing order, starting the new numbering at zero. Contract
dipole edge zero and denote the other nine edges by \(x_1,\ldots,x_9\).
The actual ribbon faces include the following attaching words:
\[
 x_4^{-1},\quad x_6,\quad x_3x_4^{-1},\quad x_6x_7^{-1},\quad
 x_6^{-1}x_7x_2^{-1},\quad x_1x_2^{-1},\quad
 x_1x_5^{-1},\quad x_5x_9^{-1},\quad x_8x_9^{-1}.
\]
They kill the nine generators in the displayed order. Both extreme
links are triangular connected sums of spheres. The facial
criterion in the seed note now proves the assertion.

Running all 81 phase tuples gives three sphere outputs, at
\((0,1,1,1),(1,2,0,0),(2,0,2,2)\). Among the other tuples, 24
are closed with first homology \(\mathbb Z/3\), 12 are closed with
first homology \(\mathbb Z^2\), and 42 have a nonspherical middle link.
All 81 ways to pair the orphans within their own summands have a
nonspherical middle link. These counts distinguish phase tuples.
[Native verification and facial words](verify_dipole_constituent_knots.py)

## A relative criterion for applying the move to an arbitrary host

The same off-diagonal move gives a sphere on a pointed host satisfying
the following twelve interval tests and a cyclic-generation condition.
The host's extreme links must be spheres, and the selected triangular
window on each of the two extreme links must be an embedded disk.

Use the signed directed corner walks underlying the facial words. An
occurrence \(+x\) crosses from the \(A\) side to the \(B\) side, while
\(-x\) traverses the reverse direction. Number the corners from one.
Their facial successor is
\[
       S(+x)=-B(x),\qquad S(-x)=+A^{-1}(x).
\]
Mark both signs of the six corners of the two selected slots,
numbered \(1,\ldots,6\) in the oriented charts of the move. A marked
traversal has an arrival end at one extreme and a departure end at
the other. Starting just after a marked traversal \(v\), follow its
face up to the next marked traversal \(t(v)\). Record the intervening
word \(I_v\) over the other slot names, omitting both marks. A
one-mark face returns to its starting mark. Faces with no marks are
recorded separately.

Contract any one unmarked slot. Let \(U_H\) be the free group on the
remaining unmarked slots modulo the normal closure of the unmarked
face words. Compute \(I_v\) in this group. In the seed, contracting
slot 2, the two unmarked faces give \(e_2e_3^{-1},e_4e_5^{-1}\);
thus \(U_{\rm seed}=\langle z\rangle\), where \(e_4=e_5=z\).
For the seed with slots 0,1 selected the full interval table is

| \(v\) | \(1\) | \(2\) | \(3\) | \(4\) | \(5\) | \(6\) | \(-1\) | \(-2\) | \(-3\) | \(-4\) | \(-5\) | \(-6\) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| \(t(v)\) | \(-4\) | \(-6\) | \(-5\) | \(4\) | \(-3\) | \(6\) | \(-1\) | \(-2\) | \(5\) | \(1\) | \(3\) | \(2\) |
| exponent of \(z\) in \(I_v\) | 0 | 0 | 0 | 0 | 0 | \(-1\) | 0 | 1 | 0 | 0 | 0 | 0 |

Suppose the host admits compatible oriented charts at the two slots
with the same \(t(v)\). Suppose also that \(U_H\) is generated by an
element \(u\) and that its interval values are the indicated powers
of \(u\). The trivial group and finite cyclic groups are allowed.
Adjoining the ordinary seed by the crossed-orphan splice at phases
\((1,2,0,0)\) then gives \(S^3\).

Indeed, cut each old marked directed crossing at its ends. On the
hole side of an old marked corner the triangular boundary gluing
reconnects the ends of its two turns to the opposite summand. On
the surviving orphan side the two turns lead to opposite directions
of a new labelled orphan edge. Every old turn between unmarked
corners remains unchanged. Consequently the new faces that meet the
seam are cyclic concatenations of the twelve host intervals, the
fresh summand's intervals, and the new orphan crossings. Which
intervals follow each other depends only on the signed endpoint
names, their first-return permutation and the four prescribed
phases. This description includes zero-length intervals.

The final group thus comes from \(U_H\) by adjoining four unmarked
fresh slot labels and two orphan labels, imposing the untouched
fresh faces and the reconnected faces. The map \(z\mapsto u\) gives
a surjection on old coefficients and fixes all six new labels.
By the interval table it carries every seed-splice relator to its
host-splice counterpart. The host-splice group is therefore a
quotient of the trivial seed-splice group proved above. Both extreme
links are ordinary connected sums of spheres, so the facial
criterion proves the sphere assertion. Establishing how many
pointed hosts pass the test is a further counting problem.
[Verification of the interval table](verify_dipole_constituent_knots.py)
