"""Recover the two ribbon disks and test planar routing on paired registers."""

from itertools import permutations


def successor(order):
    return {a: b for a, b in zip(order, order[1:] + order[:1])}


def orbit(row, start):
    seq = [start]
    cur = row[start]
    while cur != start:
        seq.append(cur)
        cur = row[cur]
    return tuple(seq)


def cycles(row):
    left = set(row)
    ans = []
    while left:
        seq = orbit(row, min(left))
        left.difference_update(seq)
        ans.append(seq)
    return ans


def rotated(order, start=0):
    i = order.index(start)
    return order[i:] + order[:i]


def register_faces(red, green, sense):
    back = {t: s for s, t in green.items()}
    row = {}
    for x in red:
        row[0, x] = (1, red[x])
        row[1, x] = (0, (green if sense > 0 else back)[x])
    return [
        tuple((c, x if not c or sense > 0 else back[x]) for c, x in face)
        for face in cycles(row)
    ]


def boundaries(rotations):
    """Outward directed edge on one disk, followed through the opposite disk."""
    return cycles(
        {(s, x): (1 - s, rotations[1 - s][x]) for s in range(2) for x in rotations[s]}
    )


def adjacent_before(rotation, edge, allowed):
    j = rotation.index(edge) - 1
    while rotation[j] not in allowed:
        j -= 1
    return rotation[j]


def test_surface(perm):
    h = len(perm)
    slots = tuple(range(2 * h + 1))
    g_coarse = (0, *(x for i in perm for x in (2 * i - 1, 2 * i)))
    r = {x: successor(g_coarse)[successor(slots)[x]] for x in slots}
    r_coarse = orbit(r, 0)
    assert r_coarse == (0, *range(2, 2 * h + 1, 2), *(2 * i - 1 for i in perm))

    def expand(order):
        return successor(
            tuple(x for i in order for x in ((0,) if not i else (2 * i - 1, 2 * i)))
        )

    regs = expand(r_coarse), expand(g_coarse)
    (positive,) = register_faces(*regs, 1)
    negs = register_faces(*regs, -1)
    (negative,) = [f for f in negs if len(f) != 2]
    assert len(negs) == 2 * h + 1
    term = {(c, 2 * slot): (c, slot) for c in (0, 1) for slot in slots}
    plus = [term[x] for x in positive if x in term]
    minus = [term[x] for x in negative if x in term]
    assert rotated(plus, (0, 0)) == [(0, j) for j in r_coarse] + [
        (1, j) for j in g_coarse
    ]
    assert rotated(minus, (1, 0)) == [(c, j) for j in slots for c in (1, 0)]
    plus_t = tuple(j for c, j in plus if not c)
    neg_t = tuple(reversed([j for c, j in minus if not c]))
    full = (plus_t, neg_t)
    even = {i for i in slots if i % 2 == 0}
    neutral = [successor(tuple(j for j in rot if j in even)) for rot in full]
    cuffs = boundaries(neutral)
    assert len(cuffs) == h + 1 and all(len(f) == 2 for f in cuffs)
    sector = {(1 - s, e): j for j, face in enumerate(cuffs) for s, e in face}
    private = []
    exterior = sector[0, 2 * h]
    for i in range(1, h + 1):
        a = 2 * i - 1
        assert sector[0, adjacent_before(plus_t, a, even)] == exterior
        private.append(sector[1, adjacent_before(neg_t, a, even)])
    assert set(private) == set(range(h + 1)) - {exterior}
    for i in range(h + 1):
        e = 2 * i
        assert {sector[0, e], sector[1, e]} == {
            (exterior, *private)[i],
            (exterior, *private)[(i + 1) % (h + 1)],
        }

    (boundary,) = boundaries(tuple(map(successor, full)))
    word = []
    for side, edge in boundary:
        if edge % 2:
            letter = edge if not side else -edge
            if word and word[-1] == -letter:
                word.pop()
            else:
                word.append(letter)
    assert not word


def orientation(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def crosses(a, b, c, d):
    return (
        orientation(a, b, c) * orientation(a, b, d) < 0
        and orientation(c, d, a) * orientation(c, d, b) < 0
    )


def test_spokes(perm):
    h = len(perm)
    pos = {v: i + 1 for i, v in enumerate(perm)}
    points = {i: (i, i * pos[i]) for i in pos}
    count = 0
    reconstruction = [h]
    for i in range(h - 1, 0, -1):
        a, b = sorted([pos[i], pos[i + 1]])
        digit = sum(a < pos[j] < b for j in range(i + 2, h + 1))
        actual = sum(
            crosses((0, 0), points[j], points[i], points[i + 1])
            for j in points
            if j not in (i, i + 1)
        )
        assert digit == actual
        count += actual
        idx = reconstruction.index(i + 1)
        reconstruction.insert(
            idx - digit if pos[i] < pos[i + 1] else idx + 1 + digit, i
        )
    assert tuple(reconstruction) == perm
    return count


if __name__ == "__main__":
    for h in range(1, 8):
        cases = largest = 0
        for perm in permutations(range(1, h + 1)):
            test_surface(perm)
            largest = max(largest, test_spokes(perm))
            cases += 1
        print(f"h={h} registers={cases} largest routing digit sum={largest}")
