"""Compare the cycle-count sphere criterion with the actual two-register table."""

from itertools import permutations

from verify_odd_return_sphere_doubles import sphere_double
from verify_telescopic_sphere_subgroups import compose, cycles, inverse


def diagram(order):
    m = len(order)
    d = 3 * m + 1
    r, g = list(range(d)), list(range(d))
    for row, positions in (
        (r, [0, *range(1, m + 1)]),
        (g, [0, *range(m + 1, 2 * m + 1)]),
    ):
        for x, y in zip(positions, positions[1:] + positions[:1], strict=True):
            row[x] = y
    for i, j in enumerate(order, 1):
        b, marker = m + j, 2 * m + i
        r[b], r[marker] = marker, b
        g[i], g[marker] = marker, i
    return r, g


def readout(r, g):
    red, green = ([c for c in cycles(p) if len(c) % 2] for p in (r, g))
    assert len(red) == len(green) == 1
    (root,) = set(red[0]) & set(green[0])
    ranks, station = {}, g[root]
    while station != root:
        ranks[station] = len(ranks) + 1
        station = g[station]
    result, station = [], r[root]
    while station != root:
        result.append(ranks[r[g[station]]])
        station = r[station]
    return tuple(result)


def check(m):
    s = m + 1
    alpha = tuple((i + 1) % s for i in range(s))
    spheres = 0
    for order in permutations(range(1, s)):
        r, g = diagram(order)
        assert readout(r, g) == order
        green_order = (0,) + tuple(order.index(i) + 1 for i in range(1, s))
        beta = list(range(s))
        for x, y in zip(green_order, green_order[1:] + green_order[:1], strict=True):
            beta[x] = y
        face_count = sum(len(cycles(compose(p, alpha))) for p in (beta, inverse(beta)))
        assert face_count <= s + 1
        expected = face_count == s + 1
        assert sphere_double(r, g).isSphere() == expected
        assert sphere_double(alpha, beta).isSphere() == expected
        spheres += expected
    return spheres


if __name__ == "__main__":
    for m in (2, 4, 6):
        print("Registered sites", m, "sphere permutations", check(m))
