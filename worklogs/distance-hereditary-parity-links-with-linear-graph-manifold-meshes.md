# Every distance-hereditary graph has a linear graph-manifold link model

There is an absolute C such that every distance-hereditary graph on m
vertices is the mod-two linking graph of m unknotted components in an
at-most-Cm-tetrahedron S^3. The entire link exterior has a decomposition
into Seifert pieces. For disconnected graphs one may either use split
union, interpreting the exterior componentwise after sphere cuts, or
use the even-linking join below to obtain a nonsplit link and a graph
manifold exterior in the irreducible sense as well.

Every component is supplied with a disjoint solid-torus neighbourhood
whose boundary has a fixed-size chart carrying its meridian and
preferred zero longitude. These are actual boundary curves, available
for later replacements; their sizes do not grow with the history.

## Three fixed two-child patterns

A connected distance-hereditary graph is obtained from one vertex by
adding pendant vertices, false twins and true twins. This is the
pruning characterization of Bandelt--Mulder; see
[Uehara--Uno, Theorem 1](https://www.jaist.ac.jp/~uehara/pdf/dh.pdf#page=3).
Apply it to each connected component when necessary.

Suppose the parent component C has a zero-framed neighbourhood
V = D^2 x S^1. Replace its standard filled core block by one of these
three fixed patterns, each with two child tube neighbourhoods:

| Graph operation | Two child curves inside V | Mutual linking |
| --- | --- | --- |
| False twin | Two untwisted parallel cores | 0 |
| True twin | Two core strands with one full twist | +1 |
| Pendant | The old core and a small meridian circle | +1 |

The two twin children have winding number one in V and are individually
isotopic to its core. A full-twisted child can be written as
theta -> (exp(i theta) p, exp(i theta)); decreasing |p| gives an isotopy
to the core. Thus it remains an unknot whenever the parent was an
unknot. In the pendant pattern the meridian bounds an actual disk
inside V, meeting the retained core once; it too is an unknot. This
disk need not avoid the other child to prove the meridian's knot type.

For any old component J outside V, linking is a homomorphism on H_1(V):

    lk(child, J) = winding(child in V) lk(C,J).

Hence both twins copy all old neighbours; their prescribed mutual
linking decides whether they are true or false twins. The pendant has
winding zero, so it links no outside component, and links its parent
once. Inductively the connected constructions even realize the
adjacency matrix by integer linking numbers zero and +1.

## The exteriors and their peripheral charts are bounded templates

Each pattern exterior is homeomorphic to P x S^1, for P a pair of pants.
For false twins this is literally (D^2 minus two disks) x S^1. For true
twins use the homeomorphism

    (z, exp(i theta)) -> (exp(i theta) z, exp(i theta))

of V. It carries the untwisted pair to the full-twisted pair. It does
change peripheral slopes, but only by one fixed twist.

For the pendant pattern, let A be the core of the complementary solid
torus S^3 minus int(V). The three-component link C,M,A consists of the
core C and two meridians M,A. In the solid torus exterior of C these
two meridians are parallel cores. Its complement is therefore
(D^2 minus two disks) x S^1. This is exactly V minus the two child tubes,
so no further filling or unpriced outside region is being assumed.

For reference the regular-fibre slopes, up to signs, can be chosen as
follows. Every mu and lambda here is the actual meridian and preferred
zero longitude of the indicated tube, including the parent V:

| Pattern | Parent boundary fibre | First child fibre | Second child fibre |
| --- | --- | --- | --- |
| False twin | lambda | lambda | lambda |
| True twin | mu + lambda | mu + lambda | mu + lambda |
| Pendant, core first | mu | mu | lambda |

In the true-twin row the image of a product longitude has self-linking
one; subtracting its meridian gives the child's preferred zero
longitude. This is a single fixed boundary correction, not a twist
whose coefficient depends on depth. In the pendant row the product
fibre is the meridian of C and the zero longitude of each meridian
component; on the parent boundary it is the parent meridian.

Triangulate these three compact pattern exteriors once, including all
three boundary meridian/zero-longitude charts. Add bounded collars to
give every boundary the same parametrized torus triangulation. Also
fix a triangulated solid torus with its core as a subcomplex and this
boundary chart. All of these are finite fixed objects. Gluing a
pattern to an active parent boundary and filling its two child tubes
restores exactly the old solid torus V. Thus every operation preserves
the ambient S^3 and costs an absolute number of tetrahedra. Its two new
active tube charts are already installed; no later operation retriangulates
the old exterior or transports a long framing curve through it.

Starting with the standard unknot, the final exterior consists of its
fixed solid-torus exterior and one P x S^1 block per operation; there
are m leaf tube fillings. All gluing maps come from this finite library.
This proves the O(m) bound for the whole sphere, all cores and all
peripheral charts. If an honest simplicial complex is required, apply
a fixed subdivision to the resulting bounded-template face table.

Cutting along the construction tori exhibits only Seifert pieces.
Some construction tori can be inessential; simplifying them cannot
introduce a hyperbolic piece. For a connected graph the link is
nonsplit, since a separating sphere would force every cross-part
linking number to vanish. Its exterior is consequently irreducible,
and is a graph manifold in the usual JSJ sense.

## Disconnected graphs, including the irreducible convention

The direct construction places the connected models in disjoint balls.
Their split union costs the sum of their meshes plus O(m), and sphere
cuts of its exterior leave the graph-manifold exteriors above.

If a nonsplit exterior is desired, use instead a fixed two-component
T(2,4) torus link between each successive pair of connected models.
Each of its components is an unknot and their linking is two. Take a
component-connected-sum of its first component with one selected
component of the first model, and of its second with one selected
component of the second model. The selected old components remain
unknots. Their new mutual linking is two, and every other cross-model
linking is zero, so the mod-two graph remains the disjoint union.

Each component-connected-sum inserts a P x S^1 composing piece with
meridian fibres at its three boundaries. Its preferred longitude is
the usual connected-sum longitude. This is again a fixed relative
template, with bounded marked meridian/longitude charts. The T(2,4)
exterior is Seifert (an annular base with one order-two exceptional
fibre). Consequently these joins preserve a Seifert decomposition and
cost O(1) apiece. The graph of nonzero integer linking numbers becomes
connected, so the resulting link is nonsplit and its exterior is an
irreducible graph manifold. This also covers edgeless graphs.

The statement is a converse realization theorem for this restricted
graph class. It does not produce more than exponentially many graph
types, and does not assert a general bound for sphere triangulations.

Words independently checked the pendant pattern: M and the exterior
core A are zero-linked parallel meridians in the exterior of C, giving
the literal three-component keychain and its P x S^1 complement. The
child unknot and peripheral-chart claims pass with the specified
zero-framed parent embedding; no arbitrary torus-map choice is used.
