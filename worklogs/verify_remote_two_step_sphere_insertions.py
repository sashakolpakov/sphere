"""Verify physical intermediate and final graphs against the six old circle orders."""

from itertools import permutations, product

from verify_full_wreath_native_doubling import triangulation
from verify_growing_common_power_roots import cycles, orbit_names, relative


def extended(row, count):
    return list(row) + list(range(len(row), len(row) + count))


def cut(row, x, j):
    row[x], row[j] = row[j], row[x]


def canonical(word):
    word = tuple(word)
    start = word.index(min(word))
    return word[start:] + word[:start]


def ordered(row, x, y):
    for cycle in cycles(row):
        if x in cycle:
            cycle = list(cycle)
            pos = cycle.index(x)
            circle = cycle[pos:] + cycle[:pos]
            if y in circle:
                return circle
    return None


def daughters(circle, y, a, b, first):
    x = circle[0]
    split = circle.index(y)
    if split:
        p, q = circle[1:split], circle[split:]
    else:
        p, q = circle[1:], []
    if first:
        return {canonical([x, a] + q), canonical([b] + p)}
    return {canonical([x] + q), canonical([a, b] + p)}


def sphere(rows):
    tri = triangulation(rows)
    return tri.isValid() and not tri.isIdeal() and tri.isSphere()


def check(n):
    rows = list(permutations(range(n)))
    identity = tuple(range(n))
    hits = remote = 0
    for p, m, s in product(rows, repeat=3):
        components = orbit_names(m, s)
        if len(set(components.values())) < 2 or not sphere((identity, p, m, s)):
            continue
        e, d = relative(m, p), relative(s, p)
        for x, y, z in product(range(n), repeat=3):
            if components[x] == components[p[x]]:
                continue
            if components[y] != components[x] or components[z] != components[p[x]]:
                continue
            eo, do = ordered(e, x, y), ordered(d, x, z)
            if eo is None or do is None:
                continue

            # First old-to-white, black-to-old cuts with a physical A bridge.
            b, a = n, n + 1
            mid = [extended(row, 1) for row in (identity, p, m, s)]
            for row, site in zip(mid[1:], (x, y, z)):
                cut(row, site, b)
            assert sphere(mid)
            # New bridge of colour P; keep physical white labels until normalization.
            end = [extended(row, 1) for row in mid]
            for row, site in ((end[0], b), (end[2], y), (end[3], b)):
                cut(row, site, a)
            assert sphere(end)
            new_p, new_m, new_s = (relative(end[0], row) for row in end[1:])
            pp, mm, ss = (extended(row, 2) for row in (p, m, s))
            # P' inserts a,b in this order after x.
            cut(pp, x, b)
            cut(pp, x, a)
            cut(mm, y, b)
            cut(ss, z, a)
            assert (tuple(pp), tuple(mm), tuple(ss)) == (new_p, new_m, new_s)

            for old, new, circle, site, first in (
                (e, relative(mm, pp), eo, y, True),
                (d, relative(ss, pp), do, z, False),
            ):
                expected = {canonical(c) for c in cycles(old) if x not in c}
                expected.update(daughters(circle, site, a, b, first))
                assert expected == {canonical(c) for c in cycles(new)}
            old_rows, new_rows = (identity, p, m, s), (tuple(range(n + 2)), pp, mm, ss)
            for i in range(4):
                for j in range(i):
                    change = len(cycles(relative(new_rows[j], new_rows[i]))) - len(
                        cycles(relative(old_rows[j], old_rows[i]))
                    )
                    assert change == (0 if (j, i) in ((0, 1), (2, 3)) else 1)
            hits += 1
            remote += int(x != y or p[x] != s[z])
    return hits, remote


if __name__ == "__main__":
    for degree, expected in ((2, (2, 0)), (3, (114, 36)), (4, (8664, 3960))):
        actual = check(degree)
        assert actual == expected
        print(f"Degree {degree}: {actual[0]} insertions, {actual[1]} remote.")
