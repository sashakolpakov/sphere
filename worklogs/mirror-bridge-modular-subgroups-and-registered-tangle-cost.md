# Mirror-bridge modular subgroups realized by two independent tangle balls

Let H be a connected rooted oriented trivalent one-face map of genus g>=1.
Take a second copy with all rotations reversed. Split the root edge in
each copy at its midpoint and join the two new vertices by a bridge.
Choose the bridge on the marked root side and its reflected side.
Denote the resulting map by J(H). It has one face and genus 2g. In
particular it gives a torsion-free one-cusp subgroup of PSL(2,Z)
of index 24g-6. Let L(J) be the least total slot count of a sphere
extension of the three separate involution returns attached to J, with
connected full anchor, as in the [surface correspondence](universal-involution-first-return-sphere-extensions.md).

Fix any spanning tree T of H and contract it in the surface. There are
2g remaining edges, each with two sides in the single face order.
Write D for this numbered chord matching on 4g positions. A ball
tangle for D has a marked rim on its boundary with the strand ends
in the named cyclic order; every chord is a disjoint properly
embedded strand. Count the whole triangulated ball, including the
ordered boundary port. Strands can be knotted. Let b(D) be its least
tetrahedron count, allowing bounded subdivisions of the stations.
All comparisons below have absolute constants.

    L(J(H)) is comparable to g + b(D).

More generally, partition the chords of D into D_1 and D_2 with
their induced position orders. Then

    L(J(H)) is comparable to g + b(D_1) + b(D_2).

In particular, if their disk-and-bands genera are h_1,h_2, then

    L(J(H)) <= C [g + h_1 log(h_1+1) + h_2 log(h_2+1)].

The closed chart here is specified combinatorially in advance,
independently of tangle choices or knot types. Its rooted input H
is recoverable at polynomial ambiguity. This is an actual
separate-return extension of J(H).

## From a tangle to a punctured surface in S³

Glue a ball to the ordered tangle ball along their boundary. In the
added ball put a disk spanning the terminal rim, with short disjoint
intervals for all strand feet. In the tangle ball thicken each strand
to an oriented band attaching to its two designated intervals.
Framings of disjoint arcs can be chosen independently: a normal disk
bundle over an interval is trivial, and the end charts can be aligned
with the two oriented attachment intervals. No cap along the final
band surface boundary is used. The union S of the original disk and
the 2g bands has as spine the bouquet dual to H/T. Its vertex order
is the face order used for D. It has one boundary component because
H/T has one vertex. Euler characteristic then gives genus g.

This can be done relative to triangulations with O(b(D)+g) tetrahedra.
Within a fixed derived refinement take tubes about the strand cores
and small vertex balls at subdivision points. In each normal link
circle choose the two bank directions and connect the successive
ones in edge tubes. Across a subdivision-vertex ball the two
incident core rays with their short cross intervals are a single
strip; one may choose a simple connecting arc in the spherical
link and a narrow parallel strip. Their combinatorial lengths are
bounded linearly by the link size. Each original incident simplex
is counted a bounded number of times because the strands are disjoint.
Cutting the tubes along the chosen radial sectors and coning boundary
disks gives a mesh with that strip present. Equivalently use the
[registered ribbon construction](two-page-genus-sensitive-ribbon-hosts-in-the-sphere.md).
Rim fan changes and the added disk have linear total cost.

Two independent bank tangles suffice for the same construction.
Insert vacant stations in their boundary rims to restore the full
interleaved order, paying O(g) by relative collars. Glue their
boundary spheres with the order matched. Put the vertex disk on
one seam hemisphere and make the bands in the two respective balls,
choosing their ends on the appropriate bank. The band surface
again has precisely the full matching D in its vertex order. Empty
banks are permitted. [Ball registration](two-bank-matching-hosts-without-a-ribbon-cap.md)

## The closed chart is the bridge sum with the mirror

On the punctured S draw the *primal* one-face graph H. First for
the contracted dual bouquet, its complementary annulus has a
characteristic outside rim with the side occurrences in order and
an inner boundary at the missing cap. Place the dual vertex in
this annulus and fan to the named side positions, with the inner
hole in one fan sector. Complete the dual edges across the band
cores once each. This gives H/T, and the complement has the original
hole in its characteristic face. Expand its vertex to the old
plane spanning tree with the given cyclic port allocation. Disk
chart changes, or a common stack of collars along the cut faces,
have O(g) cost on an O(g) chart of S. A refined band mesh of
size t can be changed to that chart at O(t+g) cost using prisms
in the parameter disks and compatible vertical rectangles.
Choose the hole sector to give access from the specified side
of the root edge. Equivalently a regular ribbon neighbourhood of
the resulting H in S is S with a boundary collar removed. In it
every side occurrence has its own short strip to the rim.

Take the derived regular neighbourhood of this two-sided surface
inside the ambient S³. It is S times an interval, also when the
boundary knot is nontrivial. Its boundary is closed of genus 2g.
It contains H on one horizontal bank and its mirror on the other.
Away from these graphs the two characteristic annular faces and
the vertical boundary cylinder make a single annulus. Join the
root midpoints across it, from the chosen side to the reflected
side. The arc cuts this annulus to a disk. Splitting those two
edges and including the arc gives exactly J(H) with its prescribed
rotations. Its remaining face can be fanned in the characteristic
disk. The neighbourhood, bridge, fans and both bank chart changes
cost O(t+g) altogether. One may lay identical horizontal charts on
the two banks of a product collar to put the bridge over one radial
strip and one vertical segment. Thus the closed surface correspondence
gives a spherical extension of J(H) with linear overhead.

## Reverse direction and multiplicity

From any spherical extension for J(H), separate the marked sheets
at ambient vertices by link disks and restore the chart, using the
[linear converse](universal-involution-first-return-sphere-extensions.md).
This gives an embedded closed surface with the prescribed J(H) chart.
On it take a ribbon neighbourhood of the selected half H. It is a
punctured surface of genus g. Contract T in a disk chart and install
the dual bouquet in the annular characteristic face exactly as above,
now interchanging primal and dual. The dual vertex has cyclic order
the face order of H/T. Take a small vertex disk with all the band
feet and thicken it to a ball. Its exterior in S³ is a ball and the
trimmed dual edges there are disjoint proper strands. The strip
endpoints lie on a single rim in the required order. All drill,
trim and rim operations have linear cost by the same disjoint
neighbourhood bounds or the [path-frontier construction](../edge-partition-forest-routing.md).
This gives b(D)<=C(L(J(H))+g). Forgetting unwanted strands and
recharting the rims gives the bound for b(D_1)+b(D_2) as well.
Since J(H) has index 24g-6 and twice as many retained slots, its
minimum cost is already at least a constant times g.

For the genus estimate, a single bank with l chords and band genus
h has relative tangle cost O(l+h log(h+1)). Put its rim and the
bands on their capped surface, use the surface-map Heegaard
construction, and drill a neighbourhood of the original vertex disk.
Two balls and the mirror construction then give the estimate displayed
above. Independently of the numerical budget, one can recover H from
J(H) by choosing the bridge and the bank, deleting the bridge and
suppressing the two resulting midpoints. The number of bridge,
bank and root-side readings is O(g), since the bridge endpoint
specifies the split root edge. In particular passing to this fixed
mirror family preserves factorial entropy of subgroup classes.

The [native sphere reduction](trivalent-one-face-universality-and-modular-subgroup-classes.md)
also passes to mirror inputs. A native sphere supplies H in an embedded
closed surface at linear cost; a ribbon neighbourhood of H provides
the punctured surface used above. The inverse ambiguities remain
exponential at worst. Thus superexponential sphere growth is equivalent
to having superexponentially many of these *mirror* subgroup classes
at some fixed linear cost. General classes have log-count
2g log g+O(g) before doubling. Using only the genus estimate on
the two pages gives a matching upper estimate for input log-count
O(g+sum h_i log(h_i+1)), by plane-tree expansion of each chord
core. A saving in actual ball cost or a different construction
is needed for the lower bound.
