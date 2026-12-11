"""Find the meridian crossing of a private cap return in the bare exterior cone."""

from collections import deque

from verify_closed_double_sided_meridian_exchange import cap_exterior
from verify_folded_rear_meridian_seam import fixture


def check(height, archive_depth):
    handlebody, edge = fixture(height, False, archive_depth, mark_terminal_rim=True)
    sphere, red_edge, apex = cap_exterior(handlebody, edge)
    exterior = set(range(handlebody.size(), sphere.size()))
    roofs = {
        em.tetrahedron().index() for em in red_edge.embeddings()
    } & exterior
    assert len(roofs) == 2
    cap = {
        t.index(): t for t in sphere.tetrahedra()
        if t.description().startswith('private-cap ')
    }
    cap_faces = {t.triangle(3).index() for t in cap.values()}
    start = min(cap)
    sign = cap[start].description().split()[1]
    opposite = {i for i, t in cap.items() if t.description().split()[1] != sign}

    def flood(seed, allowed):
        previous = {seed: None}
        queue = deque([seed])
        while queue:
            i = queue.popleft()
            t = sphere.tetrahedron(i)
            for k in range(4):
                j = t.adjacentTetrahedron(k).index()
                if j in allowed and j not in previous and t.triangle(k).index() not in cap_faces:
                    previous[j] = i
                    queue.append(j)
        return previous

    complete = flood(start, exterior)
    target = min(opposite, key=lambda i: cap[i].description())
    path = [target]
    while path[-1] != start:
        path.append(complete[path[-1]])
    path.reverse()
    used = roofs & set(path)
    assert len(used) == 1
    at = path.index(next(iter(used)))
    fixed = sphere.tetrahedron(path[at])
    # The path traverses the bank chamber between its two faces at the axis FX.
    left, right = [
        next(k for k in range(4) if fixed.adjacentTetrahedron(k).index() == path[at+d])
        for d in (-1, 1)
    ]
    sides = {red_edge.vertex(k).index() for k in range(2)}
    assert {fixed.vertex(left).index(), fixed.vertex(right).index()} == sides
    poles = {fixed.vertex(k).index() for k in range(4)} - sides
    assert len(poles) == 2 and apex in poles

    available = exterior - roofs
    private = set(flood(start, available))
    back = set(flood(target, available))
    assert not private & back and private | back == available
    def vertices(part):
        return {sphere.tetrahedron(i).vertex(k).index() for i in part for k in range(4)}
    cap_vertices = {t.vertex(k).index() for t in cap.values() for k in (0, 1, 2)}
    assert vertices(private) & vertices(back) == poles | cap_vertices
    for station in sides:
        two = []
        for i in roofs:
            t = sphere.tetrahedron(i)
            k, = [k for k in range(4) if t.vertex(k).index() in sides-{station}]
            two.append(t.triangle(k))
        assert two[0] != two[1]
        edge_sets = [{face.edge(k).index() for k in range(3)} for face in two]
        assert len(edge_sets[0] & edge_sets[1]) == 2
    return len(private), len(back), len(path)


if __name__ == '__main__':
    for height, depth in ((1, 0), (2, 0), (3, 5), (5, 20)):
        print(height, depth, check(height, depth))
