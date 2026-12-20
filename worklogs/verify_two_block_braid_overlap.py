"""Check inverse recovery and reduction of the two-block difference equations."""

from itertools import permutations, product
from random import Random

from verify_all_commuting_registers import invariants
from verify_diagonal_factorizations import s3count
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


def data(p, q, o, x, y, a, d):
    assert len(o) == len(a) == len(d) and o <= a | d and a <= x | o and d <= y | o
    assert {p[i] for i in d} & x == a - o and {q[i] for i in a} & y == d - o
    edges = {(i, inv(p)[i]) for i in a - o} | {(inv(q)[j], j) for j in d - o}
    s = dict(edges)
    assert (
        len(s) == len(edges)
        and len(set(s.values())) == len(s)
        and s.keys() <= a
        and set(s.values()) <= d
    )
    return s, sorted(a - s.keys()), sorted(d - set(s.values()))


def invert(p, q, o, x, y, a, d, s):
    h = {j: i for i, j in s.items()}
    z = {}
    for i in o:
        if i in d:
            z[i] = q[h[i]]
        if i in a:
            j = h[p[s[i]]]
            if i in z and z[i] != j:
                return
            z[i] = j
    if set(z.values()) != a:
        return
    b = list(range(len(p)))
    c = b.copy()
    for i in o:
        b[i] = z[i]
        c[i] = s[z[i]]
    for i in x:
        b[i] = p[i] if p[i] in x else next(j for j in o if c[j] == p[i])
    for i in y:
        c[i] = q[i] if q[i] in y else next(j for j in o if b[j] == q[i])
    b, c = tuple(b), tuple(c)
    assert mul(c, b, inv(c)) == p and mul(b, c, inv(b)) == q
    assert {i for i, j in enumerate(b) if i != j} == o | x
    assert {i for i, j in enumerate(c) if i != j} == o | y
    return b, c


def verify(b, c):
    n = len(b)
    p, q = mul(c, b, inv(c)), mul(b, c, inv(b))
    if not transitive(p, q) or cycles(p) + cycles(q) + cycles(mul(q, p)) != n + 2:
        return

    def supp(u):
        return {i for i, j in enumerate(u) if j != i}

    u, v = supp(b), supp(c)
    o, x, y = u & v, u - v, v - u
    a, d = {b[i] for i in o}, {c[i] for i in o}
    args = p, q, o, x, y, a, d
    known, e, f = data(*args)
    s = {b[i]: c[i] for i in o}
    assert known.items() <= s.items()
    assert invert(*args, s) == (b, c)
    if n <= 4:
        for order in permutations(f):
            t = known | dict(zip(e, order))
            pair = invert(*args, t)
            if pair:
                assert {pair[0][i]: pair[1][i] for i in o} == t
    h = {j: i for i, j in s.items()}
    rank = {j: i + 1 for i, j in enumerate(e)}
    reduced = [
        [rank[j] * sign for j, sign in ((h[i], 1), (i, 1), (b[i], -1)) if j in rank]
        for i in a & d
    ]
    direct = [[c[i] + 1, b[i] + 1, -1 - c[b[i]]] for i in range(n)]
    assert invariants(n, direct) == (
        invariants(len(e), reduced) if reduced else (len(e), [])
    )
    assert len(e) - len(a & d) == len([i for i in a - o if s[i] not in o])
    if n <= 3:
        assert s3count(n, direct) == s3count(len(e), reduced)


def main():
    for n in (2, 3, 4):
        for b, c in product(permutations(range(n)), repeat=2):
            verify(b, c)
    rng = Random(482)
    for n in (5, 7, 12, 16):
        for _ in range(500):
            b, c = (tuple(rng.sample(range(n), n)) for _ in range(2))
            verify(b, c)
        full = perm(n, tuple(range(n)))
        verify(full, perm(n))
        verify(perm(n), full)
    print(
        "Forced matches, inverse reconstruction, full integral ranks and noncommuting assignments checked."
    )


if __name__ == "__main__":
    main()
