"""Four-block first returns, square length, and the forest substitution."""

from itertools import pairwise, permutations, product
from random import Random

from verify_cubic_involution_tree import defect, labels, returns
from verify_residue_complements import cycles, inv, mul
from verify_three_letter_square_root import c, orbits


def lift(r, s, h):
    d = len(s)
    v = mul(s, inv(h))
    x = tuple(range(d, 3 * d)) + tuple(range(d)) + tuple(3 * d + i for i in r)
    y = (
        tuple(range(3 * d, 4 * d))
        + tuple(d + i for i in inv(s))
        + tuple(range(d))
        + tuple(range(2 * d, 3 * d))
    )
    l = (
        tuple(3 * d + i for i in h)
        + tuple(range(d, 2 * d))
        + tuple(2 * d + i for i in v)
        + inv(h)
    )
    return x, y, l


def test(r, s, h):
    d = len(h)
    v = mul(s, inv(h))
    y = mul(h, h, s, inv(h), inv(h))
    x0, r0, l = lift(r, s, h)
    assert c(mul(r0, inv(x0))) == d + c(mul(r, s))
    switched = mul(l, r0, inv(l))
    assert c(mul(switched, inv(x0))) == d + c(mul(r, y))
    assert len(orbits(switched, x0)) == len(orbits(r, y))
    rows = (
        list(cycles(r))
        + list(cycles(s))
        + [[i, h[i], j, h[j]] for w in cycles(v) for i, j in pairwise(w)]
    )
    gap = defect(d, rows)
    lab = labels(l)
    assert gap == defect(
        c(l), [[lab[i] for i in row] for g in (x0, r0) for row in cycles(g)]
    )
    a = d - c(v)
    if (
        c(r) + c(s) + a != d + 1
        or c(mul(r, s)) != a + 1
        or len(orbits(r, s)) != 1
        or gap
    ):
        return False
    assert len(orbits(r, y)) == 1
    b = len(orbits(h, s))
    g2 = d + 2 * b - c(h) - c(s) - c(v)
    assert 0 <= g2 and g2 % 2 == 0 and c(s) - b + g2 <= d - c(mul(h, h))
    lab = labels(h)
    assert defect(c(h), [[lab[i] for i in row] for row in cycles(v)]) == 0
    if c(mul(r, y)) != a + 1:
        return False
    assert defect(8 * d + 1, returns(x0, r0, l)) == 0
    return True


def forest():
    identity = (0, 1, 2)
    group = list(permutations(identity))
    h = (1, 2, 3, 0)
    for s in permutations(range(4)):
        v = mul(s, inv(h))
        if c(s) + c(v) != 5:
            continue
        y = mul(h, h, s, inv(h), inv(h))

        def ok(p, values):
            return all(
                mul(identity, *(values[i] for i in row)) == identity
                for row in cycles(inv(p))
            )

        for values in product(group, repeat=4):
            if not ok(s, values):
                continue
            w = [mul(values[h[i]], values[i]) for i in range(4)]
            assert ok(y, values) == all(w[i] == w[v[i]] for i in range(4))


def main():
    rng = Random(454)
    hits = 0
    for d in range(2, 9):
        domain = list(range(d))
        for _ in range(160):
            r, s, h = (tuple(rng.sample(domain, d)) for _ in range(3))
            hits += test(r, s, h)
    assert hits
    print("Checked 1120 lifts including binary passes", hits)
    r, s, h = (0, 1, 3, 2), (1, 2, 3, 0), (0, 2, 3, 1)
    assert test(r, s, h) and c(h) > len(orbits(s, h))
    assert mul(s, inv(h)) == (1, 0, 2, 3)
    forest()
    print("Checked noncommuting assignments and the four-site example")


if __name__ == "__main__":
    main()
