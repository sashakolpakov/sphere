# Folding the disks that fill a registered graph

Let \(Y\) be a finite polygonal spine with an orientable three-manifold
thickening. Distinguish oriented edge types and individual polygon
corners. Let \(K\) be a finite connected subgraph of the one-skeleton of
the universal cover. For every complementary edge of a spanning tree
of \(K\), give a van Kampen proof of its fundamental loop over \(Y\).
Measure size \(L\) by the graph plus the total cells and side incidences
in the chosen diagrams, including spurs. Then a triangulated three-sphere
of size \(O(L)\) can retain \(K\) with its marked vertices and edges.
At specified lifts entire native vertex links can be retained at additional
cost linear in their sizes. Markings for a counting argument need a
bounded inventory of their own.

At the basepoint of each chosen loop attach a fresh copy of its disk
diagram by the basepoint alone. A disk diagram is a simply connected
polygonal complex mapping face by face to \(Y\), with a based boundary
walk whose label freely reduces to that of the specified loop. This
allows planar diagrams with cut vertices and spurs. The resulting
complex has precisely the fundamental group of \(K\). It maps into the
true universal cover, extending the given inclusion of \(K\), since each
fresh diagram is simply connected.

Whenever two distinct outgoing oriented edges at one vertex map to the
same oriented edge of the base, fold them together. Each fold surjects
on fundamental groups. A walk through newly identified endpoints can be
lifted in pieces, joining them by going back along one of the two edges
and out along the other. Such detours project to backtracking. The old
polygon relations remain valid. The lifted map factors through each
fold by uniqueness of an edge lift, so the register remains injective.
The process ends with a graph immersion. Two based walks with the same
freely reduced label now have the very same reduced edge path. Each
chosen fundamental loop therefore agrees in the graph group with the
boundary of its disk diagram. Their images are all null and generate
the whole fundamental group by surjectivity.

If two faces have the same designated corner of the same native polygon
at the same folded vertex, merge them respecting that corner. Determinism
of edge lifts gives identical parametrized boundaries in this alignment.
The merge preserves the fundamental group, since it deletes a duplicate
attaching relation. It also factors the lifted map. Keep distinct faces
when only their unbased boundary loops agree. At every vertex the link
now injects in the native link. The link vertices inject by the graph
immersion, and repeated native link edges were exactly the duplicate
corners just treated. The orientation and cyclic sector orders along
each edge restrict consistently from the base thickening.

Take a ball at each vertex with these links embedded on its boundary,
attach tubes along the edges, and thicken the polygon faces in the
prescribed sectors. This gives a connected compact orientable
three-manifold retracting onto the folded complex. The construction
uses linear size: each selected link graph is planar and its embedding
on a sphere can be completed to a triangulation with a linear number
of triangles, allowing auxiliary vertices. Cone the link spheres inside
the vertex balls, subdivide the edge tubes into the incident sectors,
and triangulate the thickenings of the polygon disks in linear size.
Full prescribed native link diagrams may be included in the corresponding
spheres instead. The manifold is simply connected, so its boundary
components are spheres by duality. Coning them gives an orientable
closed simply connected three-manifold, hence a three-sphere. A fixed
subdivision and local role marks recover the retained vertices, edges
and designated link diagrams at exponential cost in the final size.

In particular the union of the *images* of the original disk diagrams
inside the actual cover need not be simply connected. The construction
retains its marked graph and uses the folded diagrams as the spine of a
new manifold. The size bound requires disks in a genuine thickenable
native spine. Abstract changes of group generators alone do not bound
that disk cost.

Disks can also be shared. Attach a single simply connected diagram at
a chosen register basepoint and let it certify any number of based
register loops, provided each has the same freely reduced label as some
closed walk in the diagram at that basepoint. The deterministic folding
argument kills all those loops at once. Only the cells of the shared
diagram count toward the tetrahedron bound. More generally a diagram
can be glued along a common tree in the register and the diagram, so
that its based proofs can start at any vertex of that tree. It contributes
no new generators before folding. The maps on the common tree must
agree in the native spine.
