"""Check the conjugator bounds in both choices of cycle coordinates."""

from itertools import permutations, product
from random import Random

from verify_signed_dual_pair import (
    components,
    count,
    cycle_names,
    inv,
    mul,
    pairing_family,
    plane,
    rank,
    signed_words,
)
from verify_universal_signed_matching import encode


def orbits(*args):
    return len(list(components(*args)))


def normal(k, n, q):
    plus = []
    colours = {}
    for i in range(len(k)):
        if i in colours:
            continue
        todo = [(i, 0)]
        while todo:
            x, s = todo.pop()
            if x in colours:
                assert colours[x] == s
                continue
            colours[x] = s
            if not s:
                plus.append(x)
            todo.extend([(k[x], s), (n[x], 1 - s), (q[x], 1 - s)])
    a = tuple(plus.index(k[i]) for i in plus)
    b = tuple(plus.index(n[k[n[i]]]) for i in plus)
    p = tuple(plus.index(n[q[i]]) for i in plus)
    r = len(plus)
    g = mul(n, k, q)
    assert mul(b, p) == tuple(plus.index(g[i]) for i in plus)
    assert mul(a, inv(p)) == tuple(plus.index(n[g[n[i]]]) for i in plus)
    o = orbits(k, n, q)
    assert orbits(a, b, p) == o
    assert o + count(p) == orbits(a, p) + orbits(b, p)
    for x, y in [(a, p), (b, inv(p))]:
        assert count(x) + count(y) + count(mul(x, inv(y))) == r + 2 * orbits(x, y)


def corrections(k, n, q, d):
    red = signed_words(n)
    blue = signed_words(q)
    if len(n) <= 8:
        choices = product(permutations(blue), product([0, 1], repeat=len(red)))
    else:
        labels = cycle_names(k)
        align = []
        for i, j in red:
            match = next(
                (
                    (u, v)
                    for u, v in blue
                    if {labels[u], labels[v]} == {labels[i], labels[j]}
                ),
                None,
            )
            align.append(match)
            if match is not None:
                blue.remove(match)
        pairs = [edge if edge else blue.pop() for edge in align]
        choices = [
            (
                pairs,
                [
                    labels[i] != labels[u]
                    for (i, j), (u, v) in zip(red, pairs, strict=True)
                ],
            )
        ]
    yield d
    for edges, signs in choices:
        result = list(n)
        for (i, j), (u, v), flip in zip(red, edges, signs, strict=True):
            result[i], result[j] = (v, u) if flip else (u, v)
        yield tuple(result)


def check(f, d, n, stats):
    assert plane(f, d) and plane(f, mul(n, d, n))
    m = len(n)
    r = m // 2
    g = mul(f, inv(d))
    q = mul(d, n, inv(d))
    k = mul(n, g, q)
    if count(k) != r + orbits(k, n, q):
        return
    labels = cycle_names(k)
    rows = []
    for i, j in signed_words(n):
        row = [0] * m
        for s in i, d[j]:
            row[labels[s]] += 1
        for s in j, d[i]:
            row[labels[s]] -= 1
        rows.append(row)
    if rank(rows, 2) != r - 1 or rank(rows, 101) != r:
        return
    normal(k, n, q)
    pairs = cycle_names(n)
    reps = sorted(set(pairs))
    best = m
    for p in corrections(k, n, q, d):
        assert mul(p, n, inv(p)) == q
        delta = count(k) - orbits(k, p)
        best = min(best, delta)
        e = mul(inv(p), d)
        assert mul(e, n) == mul(n, e)
        bar = tuple(reps.index(pairs[e[i]]) for i in reps)
        assert count(e) <= 2 * count(bar) <= 2 * delta + 2
        x = mul(k, p)
        assert mul(x, n, inv(p), n) == mul(n, g, n)
        assert 0 <= m - count(x) - count(p) + count(k) <= 4 * delta
        assert mul(x, e) == mul(n, f, n)
        slacks = [m - count(t) - count(mul(t, e)) + count(e) for t in (p, x)]
        assert min(slacks) >= 0 and sum(slacks) <= 8 * delta + 2
        if not delta:
            assert count(e) == 1 and slacks == [0, 0] and mul(*([e] * r)) == n
    stats.add(best)


def main():
    stats = set()
    rng = Random(22321)
    for r in range(1, 18):
        m = 2 * r
        c = tuple(i ^ 1 for i in range(m))
        a = tuple((i + 1) % m for i in range(m))
        b = tuple(
            i if i in (0, m - 1) else (i + 1 if i % 2 else i - 1) for i in range(m)
        )
        for f, d, n in [
            pairing_family(r),
            encode(a, b, c, rng.randrange(m)),
            encode(b, a, c),
        ]:
            for t in (f, mul(n, f, n)):
                check(t, d, n, stats)
    for m in (2, 4):
        n = tuple(i ^ 1 for i in range(m))
        for f in permutations(range(m)):
            for d in permutations(range(m)):
                if plane(f, d) and plane(f, mul(n, d, n)):
                    check(f, d, n, stats)
    assert 0 in stats and max(stats) > 1
    print("Verified both involutions, forest gluing and conjugator bounds.")


if __name__ == "__main__":
    main()
