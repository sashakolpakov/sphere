"""Check the old-rank bound on the doubled two-tree table with Regina."""

from collections import Counter
from itertools import permutations

from census_rigid_prime_tree_registrations import masks, rank_mod_two
from verify_tree_shore_positive_cycles import compose, cycles, inverse, native_table


def orbit_parts(*perms):
    n = len(perms[0])
    labels = list(range(n))
    for row in perms:
        for x, y in enumerate(row):
            a, b = labels[x], labels[y]
            if a != b:
                labels = [a if v == b else v for v in labels]
    return labels


def parts(*perms):
    return len(set(orbit_parts(*perms)))


def genus(a, b):
    twice = len(a) + 2 * parts(a, b)
    twice -= len(cycles(a)) + len(cycles(b)) + len(cycles(compose(a, b)))
    assert twice >= 0 and twice % 2 == 0
    return twice // 2


def distance(a, b):
    return len(a) - len(cycles(compose(inverse(a), b)))


def corrected(u, v):
    labels = orbit_parts(v)
    e = list(v)
    omitted = 0
    for cycle in cycles(u):
        x = cycle[0]
        for y in cycle[1:]:
            a, b = labels[x], labels[y]
            if a == b:
                omitted += 1
                continue
            labels = [a if value == b else value for value in labels]
            e = [x if value == y else y if value == x else value for value in e]
    e = tuple(e)
    assert len(cycles(e)) == parts(u, v)
    assert distance(e, compose(u, v)) <= omitted
    assert distance(v, e) == len(cycles(v)) - len(cycles(e))
    return e, omitted


def check_template(r, v):
    n = len(r)
    ident = tuple(range(n))
    new = tuple(range(n, 2 * n))
    red, blue = r + new, new + v
    total = Counter()
    for a in permutations(ident):
        t = len(cycles(r)) - parts(a, r)
        if genus(a, compose(inverse(a), r)):
            continue
        u = compose(inverse(r), a)
        d1, d2 = compose(a, v), compose(u, v)
        e1, s1 = corrected(a, v)
        e2, s2 = corrected(u, v)
        g = len(cycles(v)) + 1 - len(cycles(e1)) - len(cycles(e2))
        assert s1 + s2 + g == 2 * t
        for b in permutations(ident):
            td = a + tuple(n + x for x in b)
            if not native_table(red, blue, td).isSphere():
                continue
            assert genus(b, d1) == genus(b, d2) == 0
            assert genus(b, e1) <= s1 and genus(b, e2) <= s2
            rows = masks(b) + masks(compose(b, e1)) + masks(compose(b, e2))
            betti = n - rank_mod_two(rows)
            rank_z = parts(b, v) + 1 - parts(b, e1) - parts(b, e2)
            assert 0 <= rank_z <= g + betti <= 2 * t
            total[t, rank_z] += 1
    print("sites", n, "sphere registrations by (old rank, corrected graph rank)",
          sorted(total.items()), flush=True)


if __name__ == "__main__":
    check_template((1, 2, 0, 3), (0, 1, 3, 2))
    check_template((1, 0, 3, 2, 4), (0, 2, 4, 3, 1))
