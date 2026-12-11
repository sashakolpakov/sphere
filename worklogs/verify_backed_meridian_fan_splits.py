"""Split an exposed fan along two link edges and verify both inherited links."""

from collections import defaultdict
from itertools import combinations, pairwise

from verify_interleaved_two_hub_reset import R
from verify_local_meridian_fan_edits import join


def cycle_edges(rim):
    return list(pairwise([*rim, rim[0]]))


def solid(cells):
    tri = R.Triangulation3()
    sides = defaultdict(list)
    for labels in cells:
        t = tri.newTetrahedron()
        for i in range(4):
            sides[frozenset(labels[:i] + labels[i + 1 :])].append((t, labels, i))
    boundary = set()
    for face, ports in sides.items():
        if len(ports) == 1:
            boundary.add(face)
        else:
            assert len(ports) == 2
            join(*ports)
    assert tri.isValid() and tri.isOrientable() and tri.isBall()
    return boundary


def incident(cells, v):
    sides = defaultdict(list)
    for i, tetra in enumerate(cells):
        if v in tetra:
            for x, y in combinations((x for x in tetra if x != v), 2):
                sides[frozenset((x, y))].append(i)
    return sides


def split(cells, u, v, w, rim, index):
    a, b = rim[0], rim[index]
    sides = incident(cells, v)
    path = {frozenset((a, u)), frozenset((b, u))}
    assert all(len(sides[e]) == 2 for e in path)
    neighbors = defaultdict(list)
    for edge, pieces in sides.items():
        if len(pieces) == 2 and edge not in path:
            left, right = pieces
            neighbors[left].append(right)
            neighbors[right].append(left)
    (start,) = sides[frozenset(rim[:2])]
    to_visit = [start]
    replace = set()
    while to_visit:
        face = to_visit.pop()
        if face not in replace:
            replace.add(face)
            to_visit.extend(neighbors[face])
    for i in replace:
        cells[i] = [w if x == v else x for x in cells[i]]
    cells.extend(([v, w, a, u], [v, w, u, b], [v, w, a, b]))
    return [(w, rim[: index + 1]), (v, [*rim[index:], a])]


def check(n):
    u, v = "back", "initial"
    rim = list(range(n))
    cells = [[u, v, a, b] for a, b in cycle_edges(rim)]
    underside = {frozenset((u, a, b)) for a, b in cycle_edges(rim)}
    faces = [(v, rim)]
    for t in range(n // 4):
        front, polygon = max(faces, key=lambda e: len(e[1]))
        faces.remove((front, polygon))
        # Rotate the endpoints to exercise link edges created by earlier splits.
        shift = t % len(polygon)
        polygon = polygon[shift:] + polygon[:shift]
        faces.extend(split(cells, u, front, ("fan", t), polygon, len(polygon) // 2))
        assert len(cells) == n + 3 * (t + 1)
        exposed = set(underside)
        for apex, cycle in faces:
            exposed.update(frozenset((apex, a, b)) for a, b in cycle_edges(cycle))
            link = incident(cells, apex)
            assert all(len(link[frozenset((u, a))]) == 2 for a in cycle)
        assert exposed == solid(cells)
    return len(faces) - 1


if __name__ == "__main__":
    for n in (16, 64, 100):
        edits = check(n)
        print(
            f"{n} rim sides: {edits} backed splits used exactly {3 * edits} new tetrahedra"
        )
