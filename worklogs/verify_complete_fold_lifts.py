"""Check shortening-complete-folds-and-counting-their-imprimitive-lifts.md."""

from collections import Counter
from itertools import permutations, product
from math import comb

from verify_local_pair_slopes import roots
from verify_pinned_cycle_products import letters, words
from verify_transport_folds import (
    blocks,
    folds,
    graph,
    permutation,
    plane,
    rows,
)
from verify_transport_folds import inverse as inv
from verify_transport_folds import multiply as mul
from verify_two_block_return_endomorphism import eliminate
from verify_whitehead_pins import check as shorten


def complete(s, t):
    return len(set(folds(graph(s, t)[0]).values())) == 2


def lift2(s, t, ps, bs):
    n = len(ps[0])
    z = letters(t)
    pp = [None, *ps, *map(inv, ps[::-1])]
    return tuple(
        n * h + a for i, h in enumerate(s) for a in bs.get(i, range(n))
    ), tuple(n * h + a for i, h in enumerate(t) for a in pp[z[i]])


def implications(s, t, ps, bs):
    """Apply the D-copy implications without constructing the lifted graph."""
    n = len(ps[0])
    z = letters(t)
    pp = [None, *ps, *map(inv, ps[::-1])]
    d = mul(t, t)
    c = blocks(d)
    m = n * len(t)
    ids = list(range(2 * m))

    def v(i, a):
        return n * i + a

    def w(i, a):
        return m + n * i + a

    def join(i, j):
        x, y = ids[i], ids[j]
        if x == y:
            return False
        for h, b in enumerate(ids):
            if b == y:
                ids[h] = x
        return True

    comparisons = []
    for i, r in enumerate(z):
        for a in range(n):
            join(v(i, a), v(s[i], bs.get(i, range(n))[a]))
            join(w(i, a), w(s[d[i]], bs.get(d[i], range(n))[a]))
            for j in range(i):
                if c[i] == c[j]:
                    b = pp[r][a]
                    comparisons.append((w(i, a), w(j, a), v(t[i], b), v(t[j], b)))
    while True:
        change = False
        for x, y, u, h in comparisons:
            if ids[x] == ids[y]:
                change |= join(u, h)
            if ids[u] == ids[h]:
                change |= join(x, y)
        if not change:
            break
    return len(set(ids)) == 2


def check(s, t, ps, bs, verify_folds=False):
    n = len(ps[0])
    a, b = lift2(s, t, ps, bs)
    assert plane(a, mul(b, b))
    full = complete(a, b)
    if verify_folds:
        assert full == implications(s, t, ps, bs)
    pp = [None, *ps, *map(inv, ps[::-1])]
    z = letters(t)
    one = tuple(range(n))
    cost = 0
    returns = rows(mul(s, t))
    for cycle in returns:
        w = one
        for i in cycle:
            w = mul(bs.get(t[i], one), mul(pp[z[i]], w))
        cost += n - len(rows(w))
    q = len(rows(mul(a, b)))
    assert n * len(returns) - cost == q
    ok = q == n * len(ps) + 1
    assert ok == (cost == n - 1 and len(returns) == len(ps) + 1)
    if ok and full:
        eliminate(words(a, b, ()), n * len(ps))
    return full, ok


def check_reduction(s, t, stats):
    k = mul(s, t)
    ik = inv(k)
    si = inv(s)
    sd = mul(k, t)
    z = letters(t)
    syms, r, a = {}, {}, {}
    for i, u in enumerate(z):
        syms[2 * i] = u
        syms[2 * i + 1] = -u
        a[2 * i] = 2 * ik[i] + 1
        a[2 * ik[i] + 1] = 2 * i
        r[2 * i] = 2 * ik[sd[i]] + 1
        r[2 * ik[i] + 1] = 2 * si[i]
    shorten(r, a, syms, dict.fromkeys(syms.values(), 1), stats)


def one_shift(s, t, n, sites):
    k = len(rows(t))
    q = len(rows(mul(s, t)))
    assert complete(s, t) and q <= k + 1
    for i in sites:
        hits = 0
        for ps in product(permutations(range(n)), repeat=k):
            full, ok = check(s, t, ps, {i: tuple(range(1, n)) + (0,)})
            assert full
            hits += ok
        assert hits == (comb((k + 1) * n, n) // (k * n + 1) if q == k + 1 else 0)


def main():
    stats = Counter(two_vertex=1)
    for t, s in roots():
        if complete(s, t) and len(rows(mul(s, t))) == len(rows(t)) + 1:
            check_reduction(s, t, stats)
        if complete(s, t):
            one_shift(s, t, 2, range(len(t)))
    t = permutation((0, 1, 2, 3), (4, 5, 6, 7))
    s = permutation((0, 7, 4, 3), (1, 6, 2), (5,))
    check_reduction(s, t, stats)
    assert stats["long cuts"] > 0
    print("Two-vertex shortening checks", dict(stats))
    one_shift(s, t, 3, range(8))
    one_shift(s, t, 4, [0, 5])
    print("Single-shift counts agree with the ordered factorization formula")
    s = permutation((0,), (1,), (2, 3))
    t = permutation((0, 1, 2, 3))
    lam = (1, 2, 0)
    assert check(s, t, ((0, 1, 2),), {0: lam, 1: inv(lam)}, True) == (False, False)
    seen = set()
    for beta in product(permutations(range(3)), repeat=3):
        bs = dict(enumerate(beta))
        a, b = lift2(s, t, ((0, 1, 2),), bs)
        if not plane(a, mul(b, b)):
            continue
        for p in permutations(range(3)):
            seen.add(check(s, t, (p,), bs, True))
    assert len(seen) == 4
    print("Base-coordinate implications agree with lifted folds for all four outcomes")


if __name__ == "__main__":
    main()
