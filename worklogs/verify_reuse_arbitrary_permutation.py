"""Pass through arbitrary permutations and test the excursion on nonabelian labels."""

from itertools import pairwise, permutations
from random import Random

from verify_double_coset_paths import (
    ONE,
    S3,
    clock,
    count,
    cycles,
    g,
    inv,
    jump,
    mixed,
    mul,
    perm,
    rank,
    valid,
    words,
)


def step(a, i, j):
    return mul(a, perm(len(a), (i, j)))


def prepare(a, pair0):
    initial = pair0 is None
    h = clock(len(a))
    route = [a]
    while True:
        b = mul(h, a)
        rows = list(cycles(b))
        where = {i: j for j, row in enumerate(rows) for i in row}
        if initial and len(rows) == 1:
            break
        if not initial and count(a) == 3:
            break
        pair = next(
            (i, j)
            for r in cycles(a)
            for i in r
            for j in r
            if (initial or (i in pair0 and j in pair0)) and where[i] != where[j]
        )
        a = step(a, *pair)
        route.append(a)
    while count(a) > 1:
        b = mul(h, a)
        row = max(cycles(b), key=len)
        assert all(len(t) == 1 or t == row for t in cycles(b))
        where = {i: j for j, t in enumerate(cycles(a)) for i in t}
        i = next(i for i in row if where[i] != where[b[i]])
        a = step(a, i, b[i])
        route.append(a)
    assert all(g(x) == g(a) for x in route)
    return route


def square(a):
    b = mul(clock(len(a)), a)
    row = max(cycles(b), key=len)
    assert len(row) == 2 * g(a) + 1
    i = row[0]
    j = b[i]
    k = a[i]
    while k not in row:
        k = a[k]
    assert j != k
    left, right = step(a, i, j), step(a, i, k)
    d = step(left, i, k)
    assert step(right, j, k) == d
    assert g(left) == g(d) == g(right) == g(a) - 1
    assert jump(left, right)[-1] == 0
    return [left, a, right, d, left], set(row)


def path(a, old=None):
    if not g(a):
        return [a], 0
    up = prepare(a, old)
    if old:
        assert len(up) == 4
    sq, sites = square(up[-1])
    prior, m = path(sq[0], sites)
    route = prior[: m + 1] + up[::-1] + up[1:] + sq[2:] + prior[m + 1 :]
    mark = m + len(up)
    assert route[mark] == a and len(route) - 1 <= 9 * len(a)
    return route, mark


def traverse(route, values):
    h = clock(len(route[0]))
    bank = [values]
    for a, b in pairwise(route):
        tau = mul(inv(b), a)
        i, j = [i for i in tau if i != tau[i]]
        new = []
        for x in bank:
            for z in S3:
                y = list(x)
                y[i] = mul(x[i], z)
                y[j] = mul(x[j], inv(z))
                if valid(b, y) and valid(mul(h, b), y):
                    assert mixed(tau, x, y)
                    new.append(tuple(y))
        bank = new
    return bank


if __name__ == "__main__":
    rng = Random(273)
    for n in range(1, 24):
        h = clock(n)
        for j in range(9):
            a = tuple(rng.sample(range(n), n))
            route, mark = path(a)
            assert g(route[0]) == g(route[-1]) == 0 and route[mark] == a
            dim, rows = words(route)
            assert rank(rows) == dim
            if n <= 7:
                unit = (ONE,) * n
                assert traverse(route, unit) == [unit]
    for n in [3, 4, 5]:
        h = clock(n)
        from verify_double_coset_paths import assignments

        for a in permutations(range(n)):
            if (
                g(a)
                and count(a) == 1
                and max(map(len, cycles(mul(h, a)))) == 2 * g(a) + 1
            ):
                sq, _ = square(a)
                for x in assignments(sq[0]):
                    assert traverse(sq, x) == [x]
    print("Checked the opposite triples, the marked paths and ordered S3 transport.")
