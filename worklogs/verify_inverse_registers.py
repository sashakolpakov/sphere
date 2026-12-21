"""Integral and noncommutative checks for one-positive-list-for-inverse-commuting-registers.md."""

from collections import Counter
from itertools import permutations, product
from math import gcd
from random import Random


def pivots(matrix):
    """Rank and integral index for a matrix with full column rank."""
    matrix = [list(row) for row in matrix]
    rank, index = 0, 1
    n = len(matrix[0])
    for col in range(n):
        if rank == len(matrix):
            break
        for j in range(rank + 1, len(matrix)):
            while matrix[j][col]:
                mul = matrix[rank][col] // matrix[j][col]
                matrix[j], matrix[rank] = (
                    [x - mul * y for x, y in zip(matrix[rank], matrix[j], strict=True)],
                    matrix[j],
                )
        if matrix[rank][col]:
            index *= abs(matrix[rank][col])
            rank += 1
    return rank, index if rank == n else 0


def inv(p):
    return tuple(p.index(i) for i in range(len(p)))


def compose(p, q):
    return tuple(p[i] for i in q)


def orbits(*pp):
    rest = set(range(len(pp[0])))
    parts = []
    while rest:
        block = [rest.pop()]
        for i in block:
            for p in pp:
                if p[i] in rest:
                    rest.remove(p[i])
                    block.append(p[i])
        parts.append(block)
    return parts


def lookup(parts):
    idx = {i: k for k, block in enumerate(parts) for i in block}
    return tuple(idx[i] for i in range(len(idx)))


def integrate(edges, n):
    """Recover U with U[a] * label = U[b] on each edge."""
    nbr = [[] for _ in range(n)]
    for a, b, label in edges:
        nbr[a].append((b, label))
        nbr[b].append((a, inv(label)))
    vals = [None] * n
    for root in range(n):
        if vals[root] is not None:
            continue
        vals[root] = one
        todo = [root]
        for a in todo:
            for b, label in nbr[a]:
                nxt = compose(vals[a], label)
                if vals[b] is None:
                    vals[b] = nxt
                    todo.append(b)
                elif nxt != vals[b]:
                    return None
    return vals


G = tuple(permutations(range(3)))
one = G[0]


def word(labels):
    acc = one
    for x in labels:
        acc = compose(acc, x)
    return acc


def cyclic_order(ss, j, gen):
    """Eliminate single occurrences, returning None for any unresolved group."""
    alive = {i + 1 for i in gen}
    ws = [[j[i] + 1 for i in z if j[i] + 1 in alive] * (1 + len(z) % 2) for z in ss]

    def reverse(seq):
        return [-i for i in reversed(seq)]

    while len(alive) > 1:
        for pos, word0 in enumerate(ws):
            var = next((a for a in alive if sum(abs(b) == a for b in word0) == 1), None)
            if var is not None:
                break
        else:
            return None
        ws.pop(pos)
        alive.remove(var)
        start = next(i for i, b in enumerate(word0) if abs(b) == var)
        subst = word0[start + 1 :] + word0[:start]
        if word0[start] > 0:
            subst = reverse(subst)
        values = {var: subst, -var: reverse(subst)}
        ws = [[a for b in row for a in values.get(b, [b])] for row in ws]
    if not alive:
        return 1
    return gcd(*(sum(1 if x > 0 else -1 for x in w) for w in ws))


def check_groups(H, s, K, pins, odd, stats):
    n = len(s)
    sites = range(n)
    hi, si = inv(H), inv(s)
    q = compose(hi, si)
    h = compose(si, si)
    hs = orbits(h)
    ss = orbits(s)
    js = orbits(H)
    j = lookup(js)
    orbit = orbits(H, compose(s, compose(H, si)))
    o = len(orbit)
    v = lookup(orbit)
    tree = {j[i] for i in pins}
    gen = [k for k in range(len(js)) if k not in tree]

    def solution(x):
        return all(
            compose(x[i], x[q[i]]) == compose(x[hi[i]], x[si[i]]) for i in sites
        ) and all(word(compose(x[i], x[q[i]]) for i in z) == one for z in hs)

    def sign(d):
        return all(d[K[i]] == d[i] and d[s[i]] == inv(d[H[i]]) for i in sites)

    total = 0
    order = cyclic_order(ss, j, gen)
    small = len(ss) == len(gen) and odd <= 1 and order == 1 + odd
    for vals in product(G, repeat=len(gen)):
        y = [one] * len(js)
        for k, val in zip(gen, vals, strict=True):
            y[k] = val
        pos = all(word(y[j[i]] for i in z * (1 + (len(z) % 2))) == one for z in ss)
        x = [inv(y[j[i]]) for i in sites]
        assert pos == solution(x)
        if pos:
            total += 1
            if small:
                assert (
                    integrate(
                        [
                            (2 * v[i] + b, 2 * v[s[i]] + 1 - b, y[j[i]])
                            for i in sites
                            for b in (0, 1)
                        ],
                        2 * o,
                    )
                    is not None
                )

    actual = 0
    for vals in product(G, repeat=n - len(pins)):
        it = iter(vals)
        x = [one if i in pins else next(it) for i in sites]
        if not solution(x):
            continue
        actual += 1
        u = [compose(inv(x[hi[i]]), x[i]) for i in sites]
        assert all(u[s[i]] == compose(x[i], inv(x[hi[i]])) for i in sites)
        t = integrate(
            [(i, H[i], u[i]) for i in sites] + [(i, K[i], one) for i in sites], n
        )
        assert t is not None
        a = [compose(x[i], inv(t[H[i]])) for i in sites]
        b = [compose(t[s[i]], x[i]) for i in sites]
        assert all(a[i] == a[H[i]] and b[i] == b[H[i]] for i in sites)
        for z in ss:
            w = z * (1 + len(z) % 2)
            for start in (0, 1):
                assert (
                    word(inv((a, b)[(start + k) % 2][i]) for k, i in enumerate(w))
                    == one
                )
        U = integrate(
            [
                (2 * v[i] + e, 2 * v[s[i]] + 1 - e, inv((a, b)[e][i]))
                for i in sites
                for e in (0, 1)
            ],
            2 * o,
        )
        if U is None:
            assert not small
            continue
        d = [word((U[2 * v[i]], t[i], inv(U[2 * v[i] + 1]))) for i in sites]
        assert sign(d)
        assert solution([d[H[i]] for i in sites])
        for i in sites:
            assert word((inv(U[2 * v[s[i]] + 1]), d[H[i]], U[2 * v[i] + 1])) == x[i]
        stats["integrations"] += 1

    if small:
        assert actual == total == (4 if odd else 1)
        stats["small orders"] += 1
    stats["nonabelian tests"] += 1


def check(H, s, stats, *, groups=False):
    n = len(s)
    r = compose(s, compose(H, inv(s)))
    K = compose(H, r)
    js, ss, obs = orbits(H), orbits(s), orbits(H, r)
    if len(orbits(H, s)) != 1 or 2 * len(js) + len(orbits(K)) != n + 2 * len(obs):
        return
    pp = list(lookup(obs))
    pins = []
    for i, j in enumerate(s):
        if pp[i] != pp[j]:
            pins.append(i)
            p, q = pp[i], pp[j]
            pp = [q if a == p else a for a in pp]
    assert len(pins) == len(obs) - 1
    non_tree = [z for z in js if set(z).isdisjoint(pins)]
    A0 = [[len(set(z) & set(t)) for z in non_tree] for t in ss]
    rank, det = pivots(A0)
    if len(ss) != len(non_tree):
        det = 0
    odd = sum(len(z) % 2 for z in ss)
    si = inv(s)
    hi = inv(H)
    q = compose(hi, si)
    h = compose(si, si)

    def row(ids):
        ans = [0] * n
        for j, val in ids:
            ans[j] += val
        return ans

    rows = [row([(i, 1), (q[i], 1), (hi[i], -1), (si[i], -1)]) for i in range(n)]
    rows.extend(row([(i, 1)]) for i in pins)
    rows.extend(row([(j, 1) for i in z for j in (i, q[i])]) for z in orbits(h))
    r0, actual = pivots(rows)
    assert n - r0 == len(ss) + len(non_tree) - 2 * rank
    assert actual == 2**odd * det**2, (H, s, r, K, A0, actual, det)
    stats["integral tests"] += 1
    if groups:
        check_groups(H, s, K, pins, odd, stats)


def main():
    rng = Random(123)
    stats = Counter()
    for n in range(1, 22):
        for trial in range(360):
            H = list(rng.sample(range(n), n))
            if trial % 3 == 0:
                H = list(range(n))
                a = rng.sample(range(n), n)
                for i in range(1, n, 2):
                    H[a[i]], H[a[i - 1]] = a[i - 1], a[i]
            s = tuple(rng.sample(range(n), n))
            check(tuple(H), s, stats, groups=n <= 5 and trial < 32)
    for H, s in [
        ((1, 0, 3, 2), (2, 3, 0, 1)),
        ((1, 2, 3, 4, 0), (0, 4, 3, 2, 1)),
        ((1, 0), (1, 0)),
        ((1, 0), (0, 1)),
    ]:
        check(H, s, stats, groups=True)
    print(dict(stats))


if __name__ == "__main__":
    main()
