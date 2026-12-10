"""Check separated-partition sphere lifts and genuine grouped roots.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_johansson_separated_partition_lifts.py
"""

from itertools import permutations, product
from math import comb

from verify_alternating_johansson_pairs import compose, cycles, inverse
from verify_johansson_cube_fillings import cubical_filling, orbit_count
from verify_johansson_partial_matching_lifts import lifted_tables


def forward_cycle(d):
    return tuple(range(1, d)) + (0,)


def noncrossing_partition(d, blocks):
    y = list(range(d))
    for block in blocks:
        for i, site in enumerate(block):
            y[site] = block[i - 1]
    return tuple(y)


def verify_filling(y):
    d = len(y)
    u = forward_cycle(d)
    x = compose(u, inverse(y))
    z = compose(inverse(u), compose(y, u))
    c = compose(inverse(x), compose(y, x))
    assert c == compose(y, compose(z, inverse(y)))
    assert len(cycles(c)) + len(cycles(compose(c, u))) == d + 1
    a, b, theta = lifted_tables(x, y)
    assert orbit_count(a, b) == 1
    assert (
        len(cycles(a)) + len(cycles(b)) + len(cycles(compose(inverse(a), b)))
        == len(a) + 2
    )
    tri = cubical_filling(a, b, theta)
    assert tri.size() == 24 * d and tri.isValid() and tri.isClosed() and tri.isSphere()
    return c, z


def verify_counts():
    # Riordan numbers as Motzkin paths with no level step at height zero.
    levels = {0: 1}
    riordan = [1]
    for _ in range(8):
        following = {}
        for h, count in levels.items():
            choices = (1,) if h == 0 else (h - 1, h, h + 1)
            for k in choices:
                following[k] = following.get(k, 0) + count
        levels = following
        riordan.append(levels.get(0, 0))
    for d in range(2, 9):
        u = forward_cycle(d)
        found = 0
        for y in permutations(range(d)):
            moved = {i for i in range(d) if y[i] != i}
            if any((i + 1) % d in moved for i in moved):
                continue
            if len(cycles(y)) + len(cycles(compose(y, u))) == d + 1:
                found += 1
        expected = sum(
            (d * comb(d - m, m) // (d - m)) * riordan[m] for m in range(d // 2 + 1)
        )
        assert found == expected
    print(
        "Numbered separated-support count agrees with direct permutation enumeration through d=8"
    )


def check_fixed_cube(k):
    d = 4 * k + 3
    roots = set()
    for choices in product((0, 1), repeat=k - 2):
        offsets = (0, *choices, 0)
        b = [k + 3 * i + offsets[i - 1] for i in range(1, k + 1)]
        y = list(range(d))
        for i, site in enumerate(b, 1):
            y[i], y[site] = site, i
        u = forward_cycle(d)
        z = compose(inverse(u), compose(y, u))
        r = compose(y, z)
        prescribed = list(range(d))
        for i, j in ((0, b[0] - 1), (k, b[-1])):
            prescribed[i], prescribed[j] = j, i
        assert compose(r, compose(r, r)) == tuple(prescribed)
        c = compose(y, compose(z, y))
        assert len(cycles(c)) + len(cycles(compose(c, u))) == d + 1
        roots.add(r)
    assert len(roots) == 2 ** (k - 2)
    print(f"Degree {d}: {len(roots)} distinct sphere-certified roots of one fixed cube")


def main():
    verify_counts()
    check_fixed_cube(8)
    for d, blocks in (
        (7, ((0, 2, 5),)),
        (11, ((0, 2, 8), (4, 6))),
        (15, ((0, 2, 4, 12), (6, 8, 10))),
    ):
        y = noncrossing_partition(d, blocks)
        c, z = verify_filling(y)
        assert c == z and max(map(len, cycles(y))) >= 3
        print(f"Degree {d}, blocks {blocks}: separated noninvolutive sphere")
    for k in (2, 3, 4):
        d = 3 * k + 2
        y = list(range(d))
        for i in range(1, k + 1):
            j = k + 2 * i
            y[i], y[j] = j, i
        _, z = verify_filling(tuple(y))
        assert sum(len(row) == 3 for row in cycles(compose(y, z))) == k - 1
        print(f"Degree {d}, {k - 1} consecutive triple groupings: sphere")


if __name__ == "__main__":
    main()
