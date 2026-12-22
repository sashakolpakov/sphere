"""Verify the three-list transfer and the positive presentation."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_bank_exchange import cycles
from verify_binary_four_return_rank import rank
from verify_two_hub_rotations import c, inv, mul, o


def transfer(p, l, k):
    m = len(p)
    I = tuple(range(m))
    s = mul(k, p, inv(l))
    assert mul(s, k, inv(l)) == p
    e = tuple(i + m for i in I) + tuple(i + 2 * m for i in inv(l)) + mul(s, l)
    q = I + tuple(i + 2 * m for i in I) + tuple(i + m for i in I)
    P = p + tuple(range(m, 3 * m))
    f = mul(q, e)
    t = mul(e, e, f, inv(P), inv(f))
    assert t == tuple(i + 2 * m for i in inv(l)) + s + tuple(i + m for i in k)
    r = mul(q, inv(t))
    assert c(t) == 1 and mul(e, e, q, e) == mul(inv(r), e, P)
    assert c(P) + c(q) + c(r) + c(mul(P, q, r)) == 6 * m + 2
    return P, e, f


def group_check(p, l, k, data, a):
    P, e, f = data
    x = tuple(a) + tuple(map(inv, a)) + tuple(a[i] for i in l)
    good = all(mul(a[i], a[l[i]]) == mul(a[j], inv(a[k[j]])) for i, j in enumerate(p))
    assert all(mul(x[i], x[f[i]], x[e[f[i]]]) == x[j] for i, j in enumerate(P)) == good
    return good


def integrate(p, l, k, n, j, w, data, stats):
    names = {i: v for v, row in enumerate(cycles(j)) for i in row}
    I = (0, 1, 2)
    for values in product(permutations(I), repeat=c(j)):
        d = [values[names[i]] for i in range(len(p))]
        if any(mul(*(d[i] for i in row)) != I for row in cycles(w)):
            continue
        v = {0: I}
        queue = [0]
        for i in queue:
            for dest, delta in ((n[i], I), (w[i], d[i])):
                y = mul(v[i], delta)
                if dest not in v:
                    v[dest] = y
                    queue.append(dest)
                assert v[dest] == y
        assert len(v) == len(p)
        a = [mul(v[i], inv(v[l[i]])) for i in range(len(p))]
        assert group_check(p, l, k, data, a)
        stats["integrations"] += 1
        stats["nonconstant"] += int(any(g != I for g in d))


def verify(p, l, k, rng, stats):
    m = len(p)
    j = mul(inv(p), k, p)
    if j != mul(l, inv(k), l):
        return
    n = mul(l, k, inv(l))
    w = mul(inv(n), p)
    if c(w) + c(n) != m + 1:
        return
    stats["systems"] += 1
    data = transfer(p, l, k)
    S = mul(p, inv(n))
    E = mul(l, S)
    assert mul(E, E, inv(S), E) == mul(n, E, n, S)
    assert mul(S, l, l) == mul(k, p)
    assert c(mul(n, S)) + c(S) + c(n) == m + 2
    perms = list(permutations(range(3)))
    for _ in range(5):
        group_check(p, l, k, data, rng.choices(perms, k=m))
    if c(j) <= 3:
        integrate(p, l, k, n, j, w, data, stats)
    if (
        m % 2 == 0
        or rank(
            [(1 << i) ^ (1 << l[i]) ^ (1 << x) ^ (1 << k[x]) for i, x in enumerate(p)]
        )
        != m - 1
    ):
        return
    assert o(l, k) == 1
    names = {i: v for v, row in enumerate(cycles(j)) for i in row}
    rows = []
    for row in cycles(w):
        val = 0
        for i in row:
            val ^= 1 << names[i]
        rows.append(val)
    assert rank(rows) == c(k)
    M = mul(l, l, inv(n))
    assert mul(S, M, inv(S)) == k
    assert o(k, M) == o(k, S)
    R = mul(inv(k), M)
    delta = 2 * (m - c(S)) - (m - c(R))
    assert 0 <= delta <= 2 * (o(k, M) - 1)
    assert m - c(mul(R, inv(S))) == m - c(S)
    partial = {i: w[i] for i in range(m) if i != j[i]}
    starts = set(p) - set(partial.values())
    for a in starts:
        u = a
        while u in partial:
            u = partial[u]
        partial[u] = a
    assert mul(n, tuple(partial[i] for i in range(m))) == p
    stats["decoded"] += 1
    stats["missing"] += len(starts)


def main():
    stats = Counter()
    rng = Random(480)
    for m in range(2, 6):
        p = tuple(range(1, m)) + (0,)
        for l, k in product(permutations(range(m)), repeat=2):
            verify(p, l, k, rng, stats)
    # L K^-1 is a square root of J K^-1.
    for m in (6, 7):
        roots = {}
        for x in permutations(range(m)):
            roots.setdefault(mul(x, x), []).append(x)
        p = tuple(range(1, m)) + (0,)
        for k in permutations(range(m)):
            for x in roots.get(mul(inv(p), k, p, inv(k)), []):
                verify(p, mul(x, k), k, rng, stats)
    print(stats)
    assert stats["decoded"] and stats["nonconstant"] and stats["missing"]


if __name__ == "__main__":
    main()
