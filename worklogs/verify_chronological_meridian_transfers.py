"""Read the input permutation and an independent transfer order from a completed table."""

from verify_bulk_meridian_transfer import graph_cap, pages, reading
from verify_bulk_permutation_edge_registers import R, at, between, reference_bulk
from verify_matching_writes_along_two_face_bridges import triangle_flag


PERMUTATION = (0, 2, 3, 4, 1)
# Job, panels of the punctured torus, panels of the meridian and its branch.
STEPS = (
    (1, ((12, 3), (13, 1), (121, 1), (120, 0)), ((123, 2), (124, 2), (122, 1))),
    (3, ((36, 3), (37, 1), (131, 3), (123, 0), (130, 0)),
        ((133, 2), (134, 2), (132, 1), (140, 0))),
    (2, ((24, 3), (25, 1), (122, 1), (123, 0), (142, 1)),
        ((145, 2), (146, 2), (144, 1), (152, 0))),
    (0, ((0, 3), (1, 1), (141, 3), (133, 0), (152, 0)),
        ((157, 2), (158, 2), (159, 1), (164, 0))),
    (4, ((48, 3), (49, 1), (141, 3), (120, 0), (164, 0)),
        ((169, 2), (170, 2), (168, 1), (176, 0))),
)


def oriented(tri, sites, roles):
    return [triangle_flag(tri.tetrahedron(cell).triangle(facet), vertices)
            for (cell, facet), vertices in zip(sites, roles, strict=True)]


def check_sphere_sides(tri, pole, hub, faces):
    """The two link disks at a private cap tip must both have a hub spoke."""
    tip = tri.vertex(pole)
    link, inclusion = tip.buildLink(), tip.buildLinkInclusion()
    assert link.isSphere()
    neighbours = {}
    hub_sides = set()
    for i in range(link.size()):
        cell = tri.tetrahedron(inclusion.simpImage(i))
        perm = inclusion.facetPerm(i)
        assert cell.vertex(perm[3]).index() == pole
        neighbours[i] = {link.triangle(i).adjacentTriangle(j).index() for j in range(3)
                         if cell.triangle(perm[j]).index() not in faces}
        if any(cell.vertex(perm[j]).index() == hub for j in range(3)):
            hub_sides.add(i)
    todo, parts = set(neighbours), []
    while todo:
        stack, component = [next(iter(todo))], set()
        while stack:
            i = stack.pop()
            if i in todo:
                todo.remove(i)
                component.add(i)
                stack.extend(neighbours[i])
        parts.append(component)
    assert len(parts) == 2 and all(part & hub_sides for part in parts)


def check_reads(tri, permutation, hub, centres):
    _, h, d, _, data = reading(tri, permutation)
    x = at(tri, hub)
    old = None
    for label, flag in centres:
        w = at(tri, flag)
        faces = [item for item in pages(tri, w, h, d) if item[2] == data[label]]
        assert len(faces) == 2 and faces[0][:3] == faces[1][:3]
        ids = {tri.tetrahedron(cell).triangle(facet).index()
               for _, _, _, (cell, facet, _) in faces}
        assert len(ids) == 2
        check_sphere_sides(tri, w, x, ids)
        if old is not None:
            assert between(tri, old, w)
        old = w


def replay(permutation, steps):
    tri = reference_bulk(permutation)
    q, h, d, ref, _ = reading(tri, permutation)
    first = next(f for _, _, rim, f in pages(tri, q, h, d) if rim == ref)
    hub = graph_cap(tri, [first])[0][0], 3
    centres = []
    for label, transfer_sites, meridian_sites in steps:
        q, h, d, _, _ = reading(tri, permutation)
        before = tri.vertex(q).linkEulerChar()
        x = at(tri, hub)
        roles = [(h, d, q), (h, d, q), (x, h, q), (x, d, q)]
        previous = at(tri, centres[-1][1]) if centres else None
        if previous is not None:
            roles.append((x, previous, q))
        start = tri.size()
        graph_cap(tri, oriented(tri, transfer_sites, roles))
        y = at(tri, (start, 3))
        assert tri.vertex(y).linkEulerChar() == 0
        assert len(between(tri, q, y)) == 1
        roles = [(h, d, y), (h, d, y)]
        for cell, facet in meridian_sites[2:]:
            tet = tri.tetrahedron(cell)
            vertices = {tet.vertex(i).index() for i in range(4) if i != facet}
            endpoint, = vertices - {q, y}
            roles.append((q, previous, y) if endpoint == previous else (endpoint, q, y))
        private = tri.size()
        graph_cap(tri, oriented(tri, meridian_sites, roles))
        assert tri.vertex(y).linkEulerChar() == 2
        edge, = between(tri, at(tri, hub), at(tri, (start, 3)))
        removed = {em.simplex().index() for em in edge.embeddings()}
        assert len(removed) == edge.degree() and min(removed) >= start and max(removed) < private
        assert tri.collapseEdge(edge)
        first_private = private - len(removed)
        hub = first_private, 2
        centres.append((label, (first_private, 3)))
        assert tri.vertex(at(tri, (0, 0))).linkEulerChar() == before + 2
        check_reads(tri, permutation, hub, centres)
    return tri


if __name__ == "__main__":
    table = replay(PERMUTATION, STEPS)
    assert table.size() == 180 and table.isClosed() and table.isOrientable()
    probe = R.Triangulation3(table)
    probe.simplify()
    summands = probe.summands()
    assert len(summands) == len(STEPS)
    assert all(p.isOrientable() and p.homology().rank() == 1 and not p.isIrreducible()
               for p in summands)
    print("180 tetrahedra, both orders, five linked cap tips and five verified sphere cuts")
