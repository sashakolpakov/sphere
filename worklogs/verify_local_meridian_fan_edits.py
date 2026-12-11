"""Glue the local split and merge lenses to an actual triangulated ball."""

from itertools import pairwise

from verify_interleaved_two_hub_reset import R


def fan(rim, centre):
    return [(a, b, centre) for a, b in pairwise([*rim, rim[0]])]


def join(left, right):
    a, aa, f = left
    b, bb, g = right
    a.join(f, b, R.Perm4(*(g if i == f else bb.index(v) for i, v in enumerate(aa))))


def cone(triangulation, faces, apex):
    walls = {}
    base = {}
    for face in faces:
        tetra = triangulation.newTetrahedron()
        labels = [*face, apex]
        key = frozenset(face)
        assert key not in base
        base[key] = tetra, labels, 3
        for i in range(3):
            edge = frozenset(face[(i + j) % 3] for j in (1, 2))
            side = tetra, labels, i
            if edge in walls:
                join(side, walls.pop(edge))
            else:
                walls[edge] = side
    return base, walls


def layer(triangulation, front, bottom, top, apex):
    facets, walls = cone(triangulation, [*bottom, *top], apex)
    assert not walls
    for face in bottom:
        key = frozenset(face)
        join(front.pop(key), facets.pop(key))
    assert not front.keys() & facets.keys()
    front.update(facets)


def check(rim_size):
    tri = R.Triangulation3()
    rim = list(range(rim_size))
    front, walls = cone(tri, fan(rim, "centre"), "bottom")
    assert len(walls) == rim_size and tri.isBall()
    initial = set(front)
    for t, (start, count) in enumerate(((0, 3), (7, 5), (rim_size - 2, 4), (3, 2))):
        arc = [rim[(start + j) % rim_size] for j in range(count + 1)]
        old = [(a, b, "centre") for a, b in pairwise(arc)]
        new = [(arc[0], arc[-1], "centre"), *fan(arc, ("ear", t))]
        old_count = tri.size()
        old_slots = initial - {frozenset(f) for f in old}
        for step, (bottom, top) in enumerate(((old, new), (new, old))):
            layer(tri, front, bottom, top, ("layer", t, step))
            assert tri.isValid() and tri.isOrientable() and tri.isBall()
            assert old_slots <= front.keys()
        assert set(front) == initial
        assert tri.size() - old_count == 2 * (2 * count + 2)
    return tri.size() - rim_size


if __name__ == "__main__":
    small, large = check(16), check(128)
    assert small == large
    print(
        f"The same eight fan edits add {small} tetrahedra on both rims; all stages are balls."
    )
