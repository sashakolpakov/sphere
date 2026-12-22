"""Test the Hamiltonian criterion over S3 and the two permutation transfers."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_four_occurrence_square import ret
from verify_klein_loop_contractions import index
from verify_three_bank_involution import rotate
from verify_three_bank_positive_conjugator import INV, MUL, prefix, pure
from verify_three_letter_square_root import c, inv, mul, orbits, rank2


def words(f, g, pi, B, stats):
    n = len(f)
    cols = index(orbits(B))
    expected = set()
    for vals in product(range(6), repeat=c(B)):
        w = tuple(vals[cols[i]] for i in range(n))
        if pure(w, orbits(f) + orbits(g)):
            expected.add(w)
    actual = set()
    for tail in product(range(6), repeat=n - 1):
        h = (0, *tail)
        rows = [
            MUL[INV[h[i]]][h[g[i]]] == MUL[INV[h[pi[i]]]][h[f[pi[i]]]] for i in range(n)
        ]
        assert sum(rows) != n - 1
        stats["omissions"] += n
        if all(rows):
            k = tuple(h[i] for i in inv(g))
            assert k == tuple(h[i] for i in inv(f))
            w = tuple(MUL[INV[x]][y] for x, y in zip(k, h, strict=True))
            assert w not in actual
            actual.add(w)
            if any(MUL[a][b] != MUL[b][a] for a, b in product(set(h), repeat=2)):
                stats["noncommuting"] += 1
    assert actual == expected


def path(f, g, pi, B, i0, stats):
    n = len(f)
    part = [[i, n + i, 3 * n + i, 2 * n + i] for i in range(n)]
    part[i0] = part[i0][1:]
    F = rotate(4 * n, part)
    T = rotate(
        4 * n,
        [[i, 2 * n + g[i]] for i in range(n)]
        + [[n + i, 3 * n + f[i]] for i in range(n)],
    )
    L = rotate(4 * n, [[i, n + pi[i]] for i in range(n)])
    E = mul(T, L, T)
    P = mul(F, T)
    order = mul(F, L)
    assert c(P) == c(F) == n + 1 and len(orbits(F, T)) == 1
    assert c(order) == 1 and order == mul(P, E, T)
    assert ret(order, list(range(2 * n, 4 * n))) == tuple(i + n for i in pi) + tuple(
        range(n)
    )
    assert tuple(E[2 * n + i] - 3 * n for i in range(n)) == B
    assert prefix(E, order) == prefix(B, pi)
    val = index(orbits(F))
    for i, j in enumerate(pi):
        raw = [val[k] for k in (i, T[i], L[i], T[L[i]])]
        want = [val[k + n] for k in (i, g[i], j, f[j])]
        assert raw[1:] == want[1:] and (raw == want) == (i != i0)
    stats["paths"] += 1
    return P, T, E


def expand(p, q, e, stats):
    d = len(p) // 4

    def step(p, q, e, w, split):
        n = len(p)
        other = [a for a in orbits(p) if a != w]
        if split:
            other.extend([w[:2] + [n], [n + 1] + w[2:]])
        else:
            other.extend([w + [n], [n + 1]])
        h = rotate(n + 2, other)
        t = q + (n + 1, n)
        b = e + (n, n + 1)
        for r, s in [
            (mul(h, t), mul(p, q)),
            (mul(h, b, t), mul(p, e, q)),
            (mul(h, b, t, b), mul(p, e, q, e)),
        ]:
            assert c(r) == c(s) and ret(r, range(n)) == s
        return h, t, b

    while any(len(w) > 3 for w in orbits(p)):
        p, q, e = step(p, q, e, next(w for w in orbits(p) if len(w) > 3), True)
    while any(len(w) == 2 for w in orbits(p)):
        p, q, e = step(p, q, e, next(w for w in orbits(p) if len(w) == 2), False)
    while len(p) < 10 * d - 2:
        for k in (3, 4):
            p, q, e = step(p, q, e, next(w for w in orbits(p) if len(w) == k), k == 4)
    assert len(p) == 10 * d - 2 and c(p) + c(q) - 1 == c(e)
    assert Counter(map(len, orbits(p))) == Counter({1: d + 1, 3: 3 * d - 1})
    assert Counter(map(len, orbits(q, e))) == Counter({2: 3 * d - 1, 4: d})
    r = mul(e, q)
    assert mul(r, r, r, r) == tuple(range(len(p)))
    assert c(mul(p, e, q)) == 1 and prefix(e, mul(p, e, q))
    stats["fixed mother"] += 1


def main():
    stats = Counter()
    rng = Random(24081)
    for n in range(1, 6):
        pi = tuple(range(1, n)) + (0,)
        for g in permutations(range(n)):
            for f in permutations(range(n)):
                if c(g) + c(f) + c(mul(g, inv(f))) != n + 2 or len(orbits(f, g)) != 1:
                    continue
                B = mul(f, pi, inv(g))
                a = c(g) + c(f) - 1 - c(B)
                assert a >= 0
                if a == 0 and n <= 4:
                    words(f, g, pi, B, stats)
                if n <= 3 or rng.randrange(23) == 0:
                    path(f, g, pi, B, rng.randrange(n), stats)
                if not prefix(B, pi):
                    continue
                rows = [[1 + i, 1 + g[i], 1 + pi[i], 1 + f[pi[i]]] for i in range(1, n)]
                if rank2(n, rows) == 1:
                    assert a == 0 and len(orbits(g, mul(inv(pi), f, pi))) == 1
                    stats["rank checks"] += 1
                    if n <= 3 or rng.randrange(35) == 0:
                        expand(*path(f, g, pi, B, rng.randrange(n), stats), stats)
    print(dict(stats))
    assert stats["noncommuting"]


if __name__ == "__main__":
    main()
