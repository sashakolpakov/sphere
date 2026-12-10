"""Check the two-gap contour insertion against its switched 3-dimensional table.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_pointed_pure_triple_packets.py
"""

from collections import Counter
from itertools import combinations

from verify_alternating_johansson_pairs import compose, cycles, inverse
from verify_johansson_cube_fillings import regina
from verify_lossless_origami_mergers import (
    coloured_table,
    crossing_factors,
    phase_tables,
)


def packet(y, s, t):
    return packets(y, [(s, t)])


def packets(y, pairs):
    d = len(y)
    extended = list(y)
    chunks = {}
    for s, t in pairs:
        assert s < t and (t - s) % 3 == 0 and s not in chunks and t not in chunks
        start = len(extended)
        extended.extend(start + (i + 4) % 6 for i in range(6))
        chunks[s] = range(start, start + 3)
        chunks[t] = range(start + 3, start + 6)
    order = []
    for i in range(d):
        order.extend(chunks.get(i, ()))
        order.append(i)
    return compose(inverse(order), compose(extended, order))


def undo_rooted(y):
    removed = {j for i in (0, 1, 2) for j in (i, y[i], y[y[i]])}
    second = sorted(removed - {0, 1, 2})
    assert len(second) == 3 and second == list(range(second[0], second[0] + 3))
    old = sorted(set(range(len(y))) - removed)
    name = {s: i for i, s in enumerate(old)}
    return tuple(name[y[s]] for s in old), sum(s < second[0] for s in old)


def frame(y):
    x = tuple((s + 1) % len(y) for s in inverse(y))
    layers = [tuple(range(0, len(y), 3))]
    for _ in range(2):
        layers.append(tuple(y[s] for s in layers[-1]))
    maps = []
    for layer in layers:
        column = {s: i for i, s in enumerate(layer)}
        maps.append(tuple(column[x[s]] for s in layer))
    return maps, layers


def native(maps):
    n = len(maps[0])
    tri = regina.Triangulation3()
    black = [tri.newTetrahedron() for _ in range(n)]
    white = [tri.newTetrahedron() for _ in range(n)]
    for colour, matching in enumerate((tuple(range(n)), *maps)):
        for i, j in enumerate(matching):
            black[i].join(colour, white[j], regina.Perm4())
    return tri


def shared(p, a, b):
    return any(a in row and b in row for row in cycles(p))


def is_atom(y):
    return len(tuple(crossing_factors(y))) == 1


def check():
    totals = Counter()
    for n in range(2, 5):
        for y in phase_tables(n):
            maps, layers = frame(y)
            original = native(maps).isSphere()
            for c, layer in enumerate(layers):
                first, second = (i for i in range(3) if i != c)
                p = maps[c]
                for a, b in combinations(range(n), 2):
                    if shared(p, a, b):
                        continue
                    s, t = sorted((layer[p[a]], layer[p[b]]))
                    child = packet(y, s, t)
                    if s == 0:
                        assert undo_rooted(child) == (y, t)
                    if is_atom(y):
                        assert is_atom(child)
                    switched = list(maps)
                    row = list(p)
                    row[a], row[b] = row[b], row[a]
                    switched[c] = tuple(row)
                    after = native(switched)
                    x_child = tuple((i + 1) % len(child) for i in inverse(child))
                    actual = coloured_table(x_child, child)
                    assert actual.isSphere() == after.isSphere()
                    assert actual.homology() == after.homology()
                    both_shared = all(
                        shared(compose(inverse(maps[k]), p), a, b)
                        for k in (first, second)
                    )
                    if original and both_shared:
                        assert actual.isSphere()
                        totals["rho2"] += 1
                    totals["checked"] += 1
                    totals["creates_sphere"] += not original and actual.isSphere()
                    totals["destroys_sphere"] += original and not actual.isSphere()
    assert all(totals.values())
    print(totals)


def check_batches():
    comparisons = Counter()
    for y in phase_tables(4):
        maps, layers = frame(y)
        # Use one representative for every choice of two row colours,
        # including two forest edges in the same row.
        for first, second in ((0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)):
            switched = list(maps)
            pairs = []
            used = set()
            for c in (first, second):
                p = switched[c]
                choice = next(
                    (
                        (a, b)
                        for a, b in combinations(range(4), 2)
                        if (c, a) not in used
                        and (c, b) not in used
                        and not shared(p, a, b)
                    ),
                    None,
                )
                if choice is None:
                    break
                a, b = choice
                used.update(((c, a), (c, b)))
                pairs.append(sorted((layers[c][p[a]], layers[c][p[b]])))
                row = list(p)
                row[a], row[b] = row[b], row[a]
                switched[c] = tuple(row)
            if len(pairs) == 2:
                child = packets(y, pairs)
                x = tuple((i + 1) % len(child) for i in inverse(child))
                got, want = coloured_table(x, child), native(switched)
                assert (
                    got.isSphere() == want.isSphere()
                    and got.homology() == want.homology()
                )
                comparisons["same-row" if first == second else "different-row"] += 1
    assert len(comparisons) == 2
    print(comparisons)


if __name__ == "__main__":
    check()
    check_batches()
