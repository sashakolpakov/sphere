"""Compare signed cycle overlaps with integer first-return presentations."""

from collections import Counter
from itertools import permutations
from math import prod
from random import Random

from regina import engine as regina
from verify_schreier_fibre_forests import bank, conj, ct, model, orbits


def smith(a):
    if not a or not a[0]:
        return []
    m = regina.MatrixInt(a)
    regina.smithNormalForm(m)
    return [
        m.entry(i, i).longValue()
        for i in range(min(m.rows(), m.columns()))
        if m.entry(i, i) != 0
    ]


def dot(p, q):
    return sum(a * b for a, b in zip(p, q))


def exponents(w, n):
    v = [0] * n
    for u in w:
        v[abs(u) - 1] += 1 if u > 0 else -1
    return v


def coordinates(b, x, offset, n):
    germ, rows = bank(b, x, offset)
    E = [exponents(w, n) for w in rows]
    signs = [
        [row[abs(a) - 1] * (1 if a > 0 else -1) if a else 0 for a in germ] for row in E
    ]
    for row in signs:
        assert all(row[i] == -row[x[i]] == -row[b[i]] for i in range(n + 1))
    return germ, E, signs


def skew(germs, n):
    out = []
    for i in range(1, n + 1):
        l, r = germs.index(i), germs.index(-i)
        if r < l:
            r += 2 * n
        out.append(exponents((germs * 2)[l + 1 : r], n))
    return out


def check(x, y):
    m = len(x)
    n = m - 1
    a = tuple(-i % m for i in range(m))
    b = tuple((1 - i) % m for i in range(m))
    p, e, c = coordinates(b, x, 0, n)
    q, f, d = coordinates(a, y, n // 2, n)
    K = skew([v for i in range(m) for v in (p[-i], q[-i]) if v], n)
    H = [[dot(u, v) for v in d] for u in c]
    zero = [[0] * len(c) + h for h in H] + [
        [-dot(v, u) for u in c] + [0] * len(d) for v in d
    ]
    assert [[dot([dot(row, r) for r in K], s) for row in e + f] for s in e + f] == zero
    r, words = model(a, b, x, y)
    g = (m - ct(r)) // 2
    assert smith(K) == [1] * (2 * g)
    J = [exponents(w, n) for w in words]
    assert all(dot(row, v) == 0 for row in J[len(c) : len(c) + ct(r)] for v in K)
    orders = smith(J)
    h = smith(H)
    assert len(h) <= g
    assert (len(h) == g) == (len(orders) == n)
    if len(h) == g:
        assert prod(orders) == prod(h)
        return prod(h)


def test_paths(m):
    b = tuple((1 - i) % m for i in range(m))
    actual = Counter(
        conj(p, b)
        for p in permutations(range(m))
        if all(p[p[i]] == i for i in range(m)) and ct(p) + ct(b) == m + ct(p, b)
    )
    assert len(actual) == prod(range(1, m + 1, 2))
    for x, c in actual.items():
        assert c == prod(len(a) // 2 for a in orbits(b, x) if len(a) % 2 == 0)


def pick(rng, m):
    xs = rng.sample(range(m), m)
    out = list(range(m))
    for a, b in zip(xs[::2], xs[1::2]):
        out[a] = b
        out[b] = a
    return out


if __name__ == "__main__":
    for m in (3, 5, 7):
        test_paths(m)
    rng = Random(87261)
    orders = set()
    for m in (5, 7, 9, 11, 21):
        for _ in range(240):
            orders.add(check(pick(rng, m), pick(rng, m)))
        for a in range(m):
            assert (
                check(
                    [(a - i) % m for i in range(m)], [(a + 1 - i) % m for i in range(m)]
                )
                == 1
            )
    print(
        "Integer and overlap matrices agree. Finite orders encountered:",
        sorted(orders - {None}),
    )
