"""Check determinant recursion and construct transposition references on named sites."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_positive_third_permutation import setup
from verify_three_reference_incidence_rank import check_rank, quartets
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs, plane


def index(a, b):
    return abs(setup(a, b)[1])


def excess(a, b, l):
    return 2 * len(l) + 1 - c(l) - c(mul(inv(a), l)) - c(mul(inv(b), l))


def restrict(p, g):
    loc = {v: i for i, v in enumerate(g)}
    return tuple(loc[p[v]] for v in g)


def smooth(a, b, cut, swap):
    n = len(a)
    s = cyc(n, cut)
    u, v = (mul(a, s), b) if swap else (a, mul(b, s))
    assert all(u[x] == v[x] and u[x] not in cut for x in cut)
    h = cyc(n, *[(x, u[x]) for x in cut])
    U, V = mul(h, u), mul(h, v)
    assert all(U[x] == V[x] == x for x in cut)
    parts = []
    for sites in orbs(U, V):
        if sites[0] in cut:
            continue
        f, g = restrict(U, sites), restrict(V, sites)
        assert plane(f, g) and o(f, g) == 1
        parts.append((sites, f, g))
    assert len(parts) in [1, 2]
    t = 1
    for _, f, g in parts:
        t *= index(f, g)
    return h, parts, t


def solve(A, B, stats):
    n = len(A)
    I = tuple(range(n))
    t = index(A, B)
    if n == 1:
        assert t == 1
        return I
    l0, a, b, cut = min(
        (
            (p, mul(inv(p), x), mul(inv(p), y), g)
            for p, x, y in ((I, A, B), (A, I, B), (B, I, A))
            for g in orbs(mul(inv(x), y))
        ),
        key=lambda L: len(L[3]),
    )
    assert len(cut) <= 2 and t == index(a, b)
    cases = [smooth(a, b, cut, i) for i in range(len(cut))]
    if len(cut) == 1:
        assert len(cases[0][1]) == 1 and cases[0][2] == t
        stats["singleton"] += 1
    elif all(len(z[1]) == 1 for z in cases):
        assert t == sum(z[2] for z in cases)
        stats["sum"] += 1
    else:
        assert sorted(len(z[1]) for z in cases) == [1, 2]
        assert all(z[2] == t for z in cases)
        stats["split"] += 1
    h, parts, _ = min(cases, key=lambda z: (-len(z[1]), z[2]))
    L = list(I)
    for sites, f, g in parts:
        r = solve(f, g, stats)
        for i, x in enumerate(sites):
            L[x] = sites[r[i]]
    L = mul(l0, h, tuple(L))
    assert 1 << excess(A, B, L) <= t
    return L


def check(a, b, stats, brute=False):
    n = len(a)
    L = solve(a, b, stats)
    e = excess(a, b, L)
    if brute:
        perms = list(permutations(range(n)))
        assert min(excess(a, b, p) for p in perms) <= e
        refs = (L, mul(inv(a), L), mul(inv(b), L))
        for C in perms:
            lo, corank = check_rank(refs, mul(inv(L), C))
            assert lo <= corank
            if corank == 0:
                assert lo + e <= e
                stats["rank passes"] += 1
    stats["fixed pairs"] += 1


def main():
    stats = Counter()
    for n in range(1, 7):
        perms = list(permutations(range(n)))
        types = set()
        for a in perms:
            key = tuple(sorted(map(len, orbs(a))))
            if key in types:
                continue
            types.add(key)
            for b in perms:
                if o(a, b) == 1 and plane(a, b):
                    check(a, b, stats, n <= 5)
    rng = Random(11997)
    for n in range(7, 16):
        for _ in range(35):
            v = tuple(range(n))
            p = tuple(rng.sample(v, n))
            a = b = cyc(n, p)
            for _ in range(n):
                i, j = sorted(rng.sample(v, 2))
                t = cyc(n, (p[i], p[j]))
                u, w = (mul(a, t), b) if rng.randrange(2) else (a, mul(b, t))
                if plane(u, w) and o(u, w) == 1:
                    a, b = u, w
            check(a, b, stats)
    for m in range(1, 11):
        I, R, T = quartets(m)
        assert index(R, T) == 2**m
        assert excess(R, T, solve(R, T, stats)) == excess(R, T, I) == m
    # Join two four-site actions at a transposition of the difference.
    _, r, t = quartets(1)

    def double(p):
        return (0, 1) + tuple(k + x for k in (2, 6) for x in p)

    h = cyc(10, (0, 2), (1, 6))
    a, b = mul(h, double(r)), mul(h, double(t), cyc(10, (0, 1)))
    assert plane(a, b) and o(a, b) == 1 and index(a, b) == 4
    check(a, b, stats)
    assert stats["split"] and stats["sum"]
    print(stats)


if __name__ == "__main__":
    main()
