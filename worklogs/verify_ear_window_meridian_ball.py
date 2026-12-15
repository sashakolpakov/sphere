"""Check the compact ball and its marked meridian in one unspent left packet."""

from collections import defaultdict

import regina

PACKET = (
    "6LvfvvvgjLgPfzwMygwGgcusAsizqwgfuujIscsrHIikkiblmotvqyzBADxEHCI"
    "JKLKLOOR0S0T11YX5Z31435aaaaaaaaaaaaaaaaaaaaaaaaaafafaacfabafcbf"
)

# Each pair gives the tetrahedron and the outgoing facet in the canonical
# table. The curve crosses one link edge in each of thirteen link triangles.
MERIDIAN = (
    (10, 3), (16, 1), (29, 3), (37, 1), (25, 3), (12, 1), (7, 0),
    (18, 3), (32, 1), (42, 3), (45, 3), (34, 1), (22, 0),
)


def locate_packet(ambient, root, ordered_corners=(0, 1, 2, 3), excluded=()):
    """Transport the face table from a W,K,g(x+4),g(x+5) ordered tetrahedron.

    Return the lifted dual curve and the facet-preserving injection of
    packet tetrahedra. An occupied or inconsistent angular sector returns
    None. Material vertices or edges can still coincide on the boundary.
    """
    packet = regina.Triangulation3.fromIsoSig(PACKET)
    # In the canonical table, the four named corners have indices 2,0,1,3.
    flags = [0] * 4
    for before, after in zip((2, 0, 1, 3), ordered_corners, strict=True):
        flags[before] = after
    seen = {41: (root, regina.Perm4(*flags))}
    excluded = set(excluded)
    if root in excluded:
        return None
    pending = [41]
    while pending:
        index = pending.pop()
        dest, perm = seen[index]
        tet = packet.tetrahedron(index)
        target = ambient.tetrahedron(dest)
        for facet in range(4):
            adjacent = tet.adjacentTetrahedron(facet)
            if adjacent is None:
                continue
            other_facet = perm[facet]
            match = target.adjacentTetrahedron(other_facet)
            if match is None or match.index() in excluded:
                return None
            transport = (
                target.adjacentGluing(other_facet) * perm
                * tet.adjacentGluing(facet).inverse()
            )
            key = adjacent.index()
            image = (match.index(), transport)
            if key in seen:
                if seen[key] != image:
                    return None
            else:
                seen[key] = image
                pending.append(key)
    if len(seen) != packet.size() or len({j for j, perm in seen.values()}) != len(seen):
        return None
    curve = [(seen[tet][0], seen[tet][1][facet]) for tet, facet in MERIDIAN]
    return curve, seen


def verify_packet():
    packet = regina.Triangulation3.fromIsoSig(PACKET)
    assert packet.size() == 58
    curve, images = locate_packet(packet, 41, (2, 0, 1, 3))
    assert curve == list(MERIDIAN) and len(images) == 58
    singular, = [v for v in packet.vertices() if not v.isValid()]
    annulus = singular.buildLink()
    inclusion = singular.buildLinkInclusion()
    assert annulus.isValid() and annulus.isConnected() and annulus.isOrientable()
    assert annulus.eulerChar() == 0 and annulus.countBoundaryComponents() == 2
    assert sorted(s.eulerChar() for s in packet.boundaryComponents()) == [2, 2]

    # Identify which ordinary boundary component is attached to each end of
    # the annulus. At both ends a single disk remains after truncation.
    ends = []
    for circle in annulus.boundaryComponents():
        shores = set()
        for edge in circle.edges():
            embedding = edge.front()
            face = embedding.simplex().index()
            tet = packet.tetrahedron(inclusion.simpImage(face))
            omitted = inclusion.facetPerm(face)[embedding.vertices()[2]]
            shores.add(tet.triangle(omitted).boundaryComponent().index())
        assert len(shores) == 1
        ends.extend(shores)
    assert sorted(ends) == [0, 1]

    selected = {}
    for face in range(annulus.size()):
        tet = inclusion.simpImage(face)
        assert tet not in selected
        selected[tet] = (annulus.triangle(face), inclusion.facetPerm(face))

    crossed_edges = set()
    assert len({tet for tet, facet in MERIDIAN}) == len(MERIDIAN)
    for i, (tet, facet) in enumerate(MERIDIAN):
        adjacent = packet.tetrahedron(tet).adjacentTetrahedron(facet)
        assert adjacent.index() == MERIDIAN[(i + 1) % len(MERIDIAN)][0]
        triangle, perm = selected[tet]
        opposite = perm.inverse()[facet]
        assert opposite < 3
        edge = triangle.edge(opposite)
        assert not edge.isBoundary() and edge.index() not in crossed_edges
        crossed_edges.add(edge.index())

    # A triangle traversed by one dual arc has two complementary sectors.
    # Its corners belong to the same sector exactly when joined without
    # crossing the arc. The uncut link edges therefore compute both sides.
    neighbours = defaultdict(set)
    for edge in annulus.edges():
        if edge.index() not in crossed_edges:
            x, y = (edge.vertex(i).index() for i in range(2))
            neighbours[x].add(y)
            neighbours[y].add(x)
    component = {}
    for vertex in annulus.vertices():
        start = vertex.index()
        if start in component:
            continue
        pending = [start]
        while pending:
            node = pending.pop()
            if node in component:
                continue
            component[node] = start
            pending.extend(neighbours[node])
    sides = [
        {component[v.index()] for v in circle.vertices()}
        for circle in annulus.boundaryComponents()
    ]
    assert all(len(side) == 1 for side in sides) and sides[0] != sides[1]
    assert len(set(component.values())) == 2

    packet.truncate(singular)
    assert packet.isValid() and packet.isConnected()
    assert packet.countBoundaryComponents() == 1
    assert packet.boundaryComponent(0).eulerChar() == 2
    assert packet.isBall()
    print("58 tetrahedra, two disk shores, 13 distinct crossings, compact core a ball")


if __name__ == "__main__":
    verify_packet()
