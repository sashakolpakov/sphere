"""Compare original and cycle-rank presentations on the four-block family."""

from itertools import permutations

from verify_paired_orbits import free, reverse
from verify_residue_complements import clock, cycles, inv, mul, prefix
from verify_three_forests import det


def determinant(words, n):
    return det([[w.count(i) - w.count(-i) for i in range(1, n + 1)] for w in words])


def solve(a, p, d, rev):
    n = len(a)
    t = clock(n)
    c = mul(d, a)
    ai = inv(a)
    h = mul(ai, d, a)
    k = mul(ai, ai, inv(p), d, a, a)
    assert mul(k, h) == inv(t)
    assert prefix(mul(a, k, ai), h)
    q = n + 1 - len(cycles(h)) - len(cycles(k))
    assert q >= 0 and q % 2 == 0
    hi = inv(h)
    vertex = list(cycles(h)) + [tuple(hi[j] for j in reversed(v)) for v in cycles(k)]
    root = len(cycles(h))
    assert 0 in cycles(k)[0]
    order = [root]
    parent = {}
    for v in order:
        for i in vertex[v][:: (-1 if rev else 1)]:
            (w,) = [s for s, u in enumerate(vertex) if i in u and s != v]
            if w not in order:
                order.append(w)
                parent[w] = i
    assert len(order) == len(vertex)
    loose = [i for i in range(n) if i not in parent.values()]
    assert len(loose) == q
    z = {i: (j + 1,) for j, i in enumerate(loose)}
    for v in order[:0:-1]:
        r = vertex[v]
        i = parent[v]
        j = r.index(i)
        z[i] = reverse(free(*(z[u] for u in r[j + 1 :] + r[:j])))
        assert not free(*(z[u] for u in r))
    m = []
    for i in range(n):
        x = a[h[i]]
        stop = a[k[h[i]]]
        w = ()
        for _ in range(n):
            if x == stop:
                break
            w = free(w, z[x])
            x = h[x]
        assert x == stop
        m.append(w)
    for row in cycles(k):
        assert not free(*(m[hi[j]] for j in row))
    x = {0: ()}
    for i in [0] + list(range(n - 1, 1, -1)) if n > 1 else []:
        x[(i - 1) % n] = free(x[i], m[i])
    new = [free(reverse(z[i]), x[i], reverse(x[h[i]])) for i in loose]
    y = [()] + [(i,) for i in range(1, n)]
    old = [
        free(y[i], y[a[i]], reverse(y[c[t[i]]]), reverse(y[t[i]])) for i in range(1, n)
    ]
    assert abs(determinant(old, n - 1)) == abs(determinant(new, q))
    if not q:
        assert not any(x.values())
    return q


def main():
    found = set()
    for n in range(1, 7):
        t = clock(n)
        prefs = [p for p in permutations(range(n)) if prefix(p, t)]
        for tail in permutations(range(1, n)):
            a = (0,) + tail
            for d in prefs:
                c = mul(d, a)
                p = mul(c, c, t, inv(mul(a, a)))
                if prefix(p, d):
                    for rev in [False, True]:
                        found.add(solve(a, p, d, rev))
    assert {0, 2, 4} <= found
    print(
        "Verified free interval products and determinant preservation for both tree orders."
    )


if __name__ == "__main__":
    main()
