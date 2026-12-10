# Matching hosts from spatial cycle-deletion kernels

This is a positive relative hosting reduction for the partial-matching
source in [the matching-first construction](matching-first-prefixes-have-removable-local-handle-summands.md).
It requires an arbitrary spatial graph host, not a prescribed ribbon
surface or a handlebody exterior. The aggregate return-path load is
linear. The resulting generic numerical bound is still
O(n + g log(g+1)); no sublogarithmic host bound is proved here.

## The graph and its deleted circuits

Let Y be a full cycle on n sites, let beta be an involution with m
transpositions, and put

    pi = beta Y,    c = number of cycles of pi,    2g = m+1-c.

Products act right to left. Start with the directed Y-circle and identify
the two sites of each beta transposition. Keep physical loops and
parallel edges. The resulting connected directed graph G has

    V(G)=n-m,    E(G)=n,    maximum degree at most four.

An unmatched vertex has one incoming and one outgoing half-edge. A
matched vertex has two of each. At every matched vertex use the
continuation that changes from one old site to the other; at an
unmatched vertex use the only continuation. If the edge starting at i
is denoted e_i, its successor is e_(beta Y i). Thus the pi cycles are
edge-disjoint directed closed trails partitioning all physical edges.
They need not be simple cycles.

Choose one physical edge of every such trail and delete these c edges.
Call the remaining graph Gamma. For a nonsingleton trail, all its other
edges give a path between the deleted edge's endpoints. These paths
are edge-disjoint for different trails and remain present throughout
the deletions. A singleton trail is a loop. Therefore Gamma stays
connected and

    V(Gamma)=n-m,    E(Gamma)=n-c,    rank(Gamma)=2g.       (1)

Retain the directed local half-edge slots, the matched/unmatched role,
and the continuation matching, including the empty slots of deleted
edges. There are at most four slots at each vertex, so this is a fixed
finite palette. A path in the restricted continuation joins precisely
the two empty slots of one deleted edge. A deleted singleton loop is
the zero-length case: its two empty slots are paired by the local
continuation. Consequently no arbitrary matching of the deleted
endpoints is extra input.

Restoring those closures gives G and its two possible directed
continuations at every matched vertex. Taking the other continuation
there, and the sole one at unmatched vertices, gives the original
single Y-circle. Splitting each matched vertex into its two old sites
and joining them by a beta chord recovers the complete cyclic matching.
Thus the locally marked Gamma has an exact inverse on these inputs.
If an origin and direction are wanted, supplying them loses at most
2n choices. The assertion is about physical half-edges, not equality of
their endpoint names.

## Bounded-load restoration in an arbitrary sphere host

Suppose a triangulated S^3 with H tetrahedra contains a marked
subdivision of Gamma as an actual graph subcomplex. Then a triangulated
S^3 of size O(H+n) contains the original Y-circle and its beta chords,
with the inverse just described.

To see this, choose disjoint small vertex balls and product tubes for
the physical edges of Gamma. Route the missing edge of each pi trail
parallel to the retained part of that trail. Every retained physical
edge belongs to exactly one trail. Hence its tube carries at most ONE
additional strand, regardless of the lengths of the individual return
paths. If a trail revisits a vertex, its different passages still use
different half-edge slots. At each vertex there are only boundedly
many incoming strands and prescribed joins. In a three-dimensional
ball, any of these bounded endpoint pairings has disjoint arc interiors;
fix triangulated templates for all the finitely many possibilities.
The zero-length loops use another fixed template. Finally perform the
bounded four-port vertex split which separates the two Y visits and
inserts the beta chord.

The total number of traversed physical tubes is at most E(Gamma),
rather than a sum of long routes sharing the same edges. A fixed
subdivision of the supplied triangulation gives regular neighbourhoods
and matching collars with O(H) total incidence charts. The templates
then cost O(H+n) in total. If the supplied subdivision has additional
degree-two vertices, charge their passages to H. All replacements are
inside actual vertex balls and edge tubes and leave their outer
boundary maps fixed, so the ambient manifold remains S^3.

This proves an aggregate geometric bound, not merely a graph immersion.
It makes no claim that the recovered circle is unknotted, that a
particular ribbon surface survives, or that the graph exterior is a
handlebody. It also does not turn the particular manifold M_ret into
S^3 by an unpriced surgery: it constructs a new sphere host from the
stated supplied host. Constant local role marks suffice to read the
circle, the sites, and the chords in the output. Forgetting those marks
has at most exp(O(H+n)) fibres.

## A handlebody exterior is preserved when supplied

There is a stronger relative conclusion under an additional input
promise. If the supplied spatial Gamma has handlebody exterior E, the
restored circle-and-matching graph can also be chosen with handlebody
exterior, at the same O(H+n) cost.

Write N(Gamma) as vertex balls and edge tubes. On each vertex-ball
frontier, remove its incident tube mouths and mark one small distinct
foot disk for each deleted-edge endpoint. The number of relevant
mouths and feet together is at most four, including both physical ends
of a loop. The partial pi continuation gives a matching of these slots.
Every retained half-edge is used just once. Any such local matching
can be realized by disjoint proper arcs on this punctured sphere:
connect a paired pair of distinct boundary components and cut along
that arc. The cut stays connected and planar, so the next pair can be
joined disjointly. Iterate. There are only boundedly many slots and
patterns, so fixed local charts suffice. No additional prescribed
vertex-ribbon boundary chart is imposed here.

On each edge tube join the two selected positions by one longitudinal
strip. Since every retained edge has just one return passage, these
local arcs and strips give disjoint boundary arcs for ALL the retained
trail paths simultaneously. A trail revisiting a vertex uses distinct
slots there. A singleton deleted loop has its two private feet in one
vertex chart and requires no edge strip.

Push these boundary arcs slightly into E. Each pushed arc cobounds an
embedded bridge disk with its boundary arc, and all these disks are
disjoint. Drilling regular neighbourhoods of the pushed arcs therefore
adds ordinary one-handles to E; cutting the new handlebody along the
bridge disks returns E. This is the standard boundary-parallel-arc
operation, with actual simultaneous bridge disks, not a conclusion
from algebraic linking numbers. The final vertex-to-tree split is
relative to the original ports and preserves the regular neighbourhood
of the graph. It preserves the exterior handlebody as well.

All bridge strips follow the already bounded-load chart, so they have
O(H+n) total incidence size. The tree restoration below likewise
preserves the regular neighbourhood up to the added contractible
fingers. Thus a free spatial host of the small core suffices for a
free spatial host of the original cyclic matching. This does not
supply a disk capping any prescribed ribbon boundary or a prescribed
standard Heegaard surface.

## The core has only O(g) vertices

Prune degree-one trees from Gamma and suppress degree-two paths. For
g>0 its rank is r=2g>=2, so the remaining connected multigraph K has
minimum degree three and maximum degree four. Loops count twice in
degree. From E(K)-V(K)+1=r and 2E(K)>=3V(K),

    V(K) <= 2r-2 = 4g-2,
    E(K) <= 3r-3 = 6g-3.                                (2)

All pruned rooted trees, path subdivisions, attachment slots, and local
continuations have aggregate O(n) size. An arbitrary actual sphere host
for K can be extended to a host for Gamma at additive O(n), up to a
uniform constant on the supplied host size. First put each physical
core edge in one product tube with a fixed inner chart, paying its
supplied exterior incidence chart once. Put its subdivisions and
attached trees inside that tube and the adjoining vertex balls. This
avoids multiplying a high exterior edge valence by the subdivision
length. Bounded-degree rooted trees have linear-size ball templates.
The preceding restoration theorem therefore gives the quantitative
reduction

    sphere-host cost(Y,beta) <= O(n + sphere-host cost(K)). (3)

When g=0, Gamma is a tree and is hosted directly at O(n) cost.

The [surface-map host theorem](../surface-map-heegaard-embedding-cost.md)
gives a generic O(g log(g+1)) host for a bounded-degree graph on O(g)
vertices: choose a rotation system and apply that theorem to its
cellular capped ribbon surface. Equation (3) recovers
O(n+g log(g+1)). This is the same numerical scale as the
[compatible ribbon-defect cap](ribbon-defect-cap-for-the-two-cycle-handlebody.md),
but its geometric hypothesis is weaker: any spatial host of K works.
The [weak-cycle-basis construction](../sphere-normal-generation-constructions.md)
is a separate sufficient source of such hosts. The present return paths
do not constitute a cycle basis killing K's remaining rank.

## What reuse of a fixed core can and cannot supply

For a fixed abstract physical core K, the number of these locally marked
kernels of total size at most n is exp(O(n)), uniformly in K. Subdivision
lengths form a composition of at most n among O(g) edge slots. The
attached bounded-degree rooted trees and their attachment orders have
exponential counts. Every remaining orientation, continuation and
empty-slot role belongs to a fixed alphabet. Rooting K if necessary
only adds a linear factor; counting labelled roots and ports is a valid
upper code. In particular a growing numerical site label is not being
silently supplied by the host.

Thus repeated reuse of one expensive core, varying only these linear
attachments, cannot produce a diverging logarithmic source count per
output tetrahedron. The unrestricted number of degree-three/four
cores of size O(g) is at most exp(O(g log(g+1))), so the same argument
also gives the scoped source bound exp(O(n+g log(g+1))). A new gain via
(3) must supply many genuinely different core graphs with unusually
cheap actual sphere hosts, or another inverse-preserving geometric
operation. This is a restriction on this reduction's decoration
freedom, not an upper bound on all sphere triangulations.

## Verification status

The incidence counts, connectivity after deletion, inverse, and
bounded-load routing above are all-size parameter arguments. No native
tetrahedron experiment or sphere census is used as evidence for them.
The supplied host premise in (3) is an actual embedded graph in an
actual triangulated sphere; an abstract graph drawing or a homology
calculation does not satisfy it. No improved universal host bound, and
no superexponential sphere lower bound, is asserted.

An independent read-only review checked the physical-dart inverse,
the bounded-load restoration, and the core inequalities. It also
checked the handlebody-exterior extension via the local distinct-slot
matching and simultaneous bridge disks. As a supplementary finite
arithmetic check, all 13,231 partial matchings on 1 through 10 sites
passed connectivity, rank, loop, return-path-load, and core-size tests.
Those checks are not a native mesh construction and do not replace
the all-size parameter arguments.
