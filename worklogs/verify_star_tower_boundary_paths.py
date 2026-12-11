"""Trace star-sector flips, old bank directions, and a relative tower refund."""

from itertools import pairwise, permutations

from verify_backed_meridian_fan_splits import solid
from verify_distinct_pole_seam import ball
from verify_local_meridian_fan_edits import R


def star_boundary(p, changed):
    """Use different material symbols for the two banks of each selected spoke."""
    n = len(p)
    root_slots = [
        (colour, i) for j, v in enumerate(p) for colour, i in [(0, j), (1, v)]
    ]
    boundary = []
    for j, (colour, i) in enumerate(root_slots):
        boundary.append(("root", colour, i))
        if colour == (i in changed):
            boundary.append(("spoke +", colour, i))
            boundary.append(("leaf edge", i, colour))
            boundary.append(("leaf", 1 - colour, i))
            boundary.append(("leaf edge", i, 1 - colour))
            boundary.append(("spoke -", colour, i))
        boundary.append(("bank edge", j))
    assert len(root_slots) == 2 * n
    return boundary, root_slots


def sector_choices(p):
    n = len(p)
    changed = set()
    for i in reversed(range(n)):
        rim, slots = star_boundary(p, changed)
        a, b = rim.index(("root", 1, i)), rim.index(("leaf", 1, i))
        cuts = set(rim[min(a, b) + 1 : max(a, b)])
        choices = [("bank edge", j) in cuts for j in range(2 * n)]
        flips = {slots[j] for j in range(2 * n) if choices[j - 1] != choices[j]}
        assert flips == {(0, i), (1, i)}
        for k in range(n):
            if k == i:
                assert (("leaf edge", k, 0) in cuts) != (("leaf edge", k, 1) in cuts)
            else:
                assert (("leaf edge", k, 0) in cuts) == (("leaf edge", k, 1) in cuts)
                colour = int(k in changed)
                assert (("spoke +", colour, k) in cuts) == (
                    ("spoke -", colour, k) in cuts
                )
        changed.add(i)


def original_handlebody(n, height):
    # Outbound bank, three material leaf sides, return bank, material root side.
    length = 6 * n
    pole = [("pole", j) for j in range(height + 1)]
    top = [("top", j) for j in range(length)]
    bottom = [("bottom", j) for j in range(length)]
    after = lambda j: (j + 1) % length
    cells = [
        (top[j], top[after(j)], a, b) for j in range(length) for a, b in pairwise(pole)
    ]
    rear, lower = "rear", "lower"
    cells.extend((rear, pole[-1], top[j], top[after(j)]) for j in range(length))
    cells.extend((rear, lower, bottom[j], bottom[after(j)]) for j in range(length))
    wall = {}
    for j in range(length):
        a, b = j, after(j)
        if j % 6 == 4:
            a, b = b, a
        wall[j] = [(top[a], top[b], bottom[b]), (top[a], bottom[b], bottom[a])]
        cells.extend((rear, *f) for f in wall[j])
    tri, _ = ball(cells)
    table = {tet.description(): tet for tet in tri.tetrahedra()}
    for i in range(n):
        a = 6 * i
        for f, g in zip(wall[a], wall[a + 4], strict=True):
            table[str((rear, *f))].join(0, table[str((rear, *g))], R.Perm4())
    assert tri.isValid() and tri.isOrientable() and tri.homology().rank() == n

    def sector(s, u, v):
        return table[str((top[s], top[after(s)], u, v))]

    for i in range(n):
        a = 6 * i
        j, k = (a - 1) % length, after(a + 4)
        for u, v in pairwise(pole):
            left, right = sector(j, u, v), sector(k, u, v)
            assert left.edge(5) == right.edge(5)
            assert left.triangle(0) != right.triangle(1)
            assert sector(a, u, v).edge(5) == sector(a + 4, u, v).edge(5)
            assert sector(a, u, v).edge(0) == sector(a + 4, u, v).edge(0)
    return tri, table, top, bottom, pole


def local_refund(width, height):
    rim = [("rim", i) for i in range(width + 1)]
    pole = [("pole", i) for i in range(height + 1)]
    before = [[x, y, a, b] for x, y in pairwise(rim) for a, b in pairwise(pole)]
    after = [[x, y, pole[0], pole[-1]] for x, y in pairwise(rim)]
    for x in (rim[0], rim[-1]):
        after.extend([[x, pole[0], a, b] for a, b in pairwise(pole[1:])])
    assert len(after) == width + 2 * (height - 1)
    assert solid(before) == solid(after)


if __name__ == "__main__":
    schedules = 0
    for n in range(1, 8):
        for p in permutations(range(n)):
            sector_choices(p)
            schedules += 1
    for n, h in ((2, 2), (5, 4), (7, 7)):
        original_handlebody(n, h)
    for width, height in ((12, 2), (15, 7), (9, 12)):
        local_refund(width, height)
    print(
        f"{schedules} sector schedules, three physical handlebodies and three relative refunds"
    )
