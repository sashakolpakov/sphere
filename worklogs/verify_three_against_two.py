"""Check the alternating wheel, the three return words and both parity blocks."""

from random import Random

from verify_all_commuting_registers import based, invariants
from verify_nine_k33_returns import cyclic_word
from verify_paired_heads_cubic_words import switch, wheel
from verify_uniform_eight_cycle import cycles, inv, inverse, mul, perm

D_WORD = (1, 1, 1, -2, -1, -1)  # traversal order, P first generator


def pref(a, c):
    return cycles(a) + cycles(mul(c, inv(a))) == len(c) + 1


def canonical(rows):
    return sorted(r for w in rows if (r := cyclic_word(w)))


def verify(p, smith=False):
    n = len(p)
    m = 2 * n
    c = perm(n, list(range(n)))
    d = mul(inv(p), inv(p), inv(c), p, p, p)
    vertices, edges = wheel(m)
    for i in range(n):
        edges[m + 2 * i + 1] = edges[m + 2 * i + 1][::-1]
    pairs = [(i, m + 2 * inv(p)[i // 2] + 1 - i % 2) for i in range(m)]
    j, _, b, r = switch(vertices, edges, pairs)
    assert cycles(mul(j, b)) == n + cycles(d) + cycles(mul(c, inv(d)))

    def replace(t):
        i, h = divmod(abs(t) - 1, 2)
        w = [i + 1] if h else [-1 - i, -1 - inv(p)[i]]
        return w if t > 0 else inverse(w)

    old = [[x for t in row for x in replace(t)] for row in r[1:]]
    rows = [[i + 1, p[i] + 1, p[p[i]] + 1, -p[d[i]] - 1, -d[i] - 1] for i in range(n)]

    def change(x):
        t = p[p[abs(x) - 1]] + 1
        return t if x > 0 else -t

    assert canonical(old) == canonical([[change(t) for t in row] for row in rows])
    if smith and pref(d, c):
        native = based((p, c), [(2,), D_WORD, D_WORD + (-2,)])
        assert invariants(2 * n, native) == invariants(n, rows) == invariants(m, r[1:])
    return d, rows


def lift(l):
    d = len(l)
    t = perm(d, list(range(d)))
    r = mul(t, inv(l))
    f = mul(l, inv(t), l, inv(t), l, l, l)
    p = tuple(k for i in range(d) for k in (2 * r[i], 2 * l[i] + 1))
    a, rows = verify(p, d <= 6)
    assert a == perm(2 * d, *[(2 * i + 1, 2 * f[i]) for i in range(d)])
    assert pref(a, perm(2 * d, list(range(2 * d)))) == pref(f, t)

    def label(k):
        i, h = divmod(abs(k) - 1, 2)
        u = i + 1 if h else -1 - inv(l)[i]
        return u if k > 0 else -u

    z = [[label(k) for k in row] for row in rows]
    w = []
    for i in range(d):
        j = inv(t)[l[l[l[i]]]]
        w.append([i + 1, l[i] + 1, l[l[i]] + 1, j + 1, inv(t)[l[j]] + 1])
    assert canonical(z) == canonical(w + w)
    if pref(f, t):
        assert invariants(2 * d, rows) == invariants(d, w)
    return pref(f, t)


def run_pair(l, y, a, b):
    from verify_uniform_eight_cycle import transitive

    d = len(l)
    r = a + b + 1
    v = [l] * a + [y] * b + [mul(*([inv(l)] * a + [inv(y)] * b))]
    assert mul(*v[::-1]) == perm(d)
    t = mul(l, inv(y))
    f = mul(l, *([y] * b + [l] * a))
    counts = cycles(t) + cycles(f) + cycles(mul(inv(t), f))
    assert counts == cycles(mul(inv(y), l)) + cycles(
        mul(*([y] * b + [l] * (a + 1)))
    ) + cycles(mul(*([y] * (b + 1) + [l] * a)))
    assert (
        sum(cycles(mul(inv(v[i]), v[i - 1])) for i in range(r)) == (r - 3) * d + counts
    )
    if transitive(t, f) and counts == d + 2:
        rows = []
        for i in range(d):
            row = []
            for p in v:
                row.append(i + 1)
                i = p[i]
            rows.append(row)
        tw = (-2, 1)
        fw = (1,) * a + (2,) * b + (1,)
        h = based((l, y), [tw, fw, fw + (-1, 2)])
        assert invariants(d, rows) == invariants(2 * d, h)
        return 1
    return 0


if __name__ == "__main__":
    rng = Random(7541)
    for n in range(1, 18):
        c = perm(n, list(range(n)))
        a, _ = verify(c, True)
        assert a == perm(n)
        for i in range(12):
            verify(tuple(rng.sample(range(n), n)), n <= 8)
    ok = 0
    for n in range(1, 12):
        for t in range(15):
            ok += lift(tuple(rng.sample(range(n), n)))
    assert ok > 0
    print(
        "Verified the switched wheel, ordered substitutions and both blocks, including",
        ok,
        "prefix lifts.",
    )
    trials = 0
    for n in range(1, 9):
        for t in range(12):
            l = tuple(rng.sample(range(n), n))
            y = tuple(rng.sample(range(n), n))
            trials += run_pair(l, y, rng.randrange(1, 6), rng.randrange(1, 6))
    assert trials > 10
    print("Compared both power tests on", trials, "transitive plane pairs.")
