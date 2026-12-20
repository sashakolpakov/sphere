"""Commuting registers, a single additional relation and a full translation."""

from collections import defaultdict
from itertools import permutations

from verify_all_commuting_registers import invariants
from verify_five_directed_returns import parts
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


def additive(f, p, s):
    n = len(f)
    u = mul(inv(s), inv(f), p)
    delta = mul(f, inv(u))
    if cycles(u) + cycles(delta) != n + 1:
        return None
    t = mul(f, s)
    h = mul(p, s)
    assert mul(t, inv(h), t) == delta
    assert mul(t, t) == mul(f, h, inv(u))
    rows = [[i + 1, t[i] + 1, -f[i] - 1, -p[i] - 1] for i in range(n)]
    tree = [[i + 1, -delta[i] - 1] for i in range(n)]
    tree.extend([i + 1, t[i] + 1, -u[i] - 1, -t[u[i]] - 1] for i in range(n))
    result = invariants(n, rows)
    assert result == invariants(n, tree)
    if result != (1, []):
        return None
    c = mul(inv(p), s)
    assert cycles(c) == 1 and transitive(t, h)
    if cycles(p) == n or cycles(s) == n:
        assert cycles(mul(u, u)) == cycles(u)
    return u, h, t


def linear():
    for n in range(1, 6):
        f = perm(n, list(range(n)))
        groups = defaultdict(list)
        for p in permutations(range(n)):
            for s in permutations(range(n)):
                if mul(p, s) != mul(s, p):
                    continue
                result = additive(f, p, s)
                if result is not None:
                    u, h, t = result
                    groups[u, h].append(t)
        for (_, h), values in groups.items():
            assert len(values) <= n * n
            t = values[0]
            half = (h, mul(t, h, inv(t)), mul(t, t))
            assert len(parts(*half)) <= 2
            for another in values:
                chi = mul(another, inv(t))
                assert mul(t, chi, inv(t)) == inv(chi)
                assert all(mul(chi, x) == mul(x, chi) for x in half)


def have_cyclic_proof(f, p, s):
    # A sufficient test using free cancellation after equalities.
    n = len(f)
    t = mul(f, s)
    labels = list(range(n))
    while True:
        old = labels.copy()
        for i in range(n):
            a, b, c, d = [labels[j] for j in (i, t[i], f[i], p[i])]
            if a == c:
                labels = [b if e == d else e for e in labels]
            elif b == d:
                labels = [a if e == c else e for e in labels]
        if labels == old:
            return len(set(labels)) == 1


def nilpotent(f, p, s):
    n = len(f)
    t = mul(f, s)
    for i in range(1, n):
        x = [int(j == i) for j in range(n)]
        for _ in range(n - 1):
            y = [0] * n
            j = 0
            for _ in range(n):
                a = y[j] - x[p[j]] + x[t[j]]
                j = f[j]
                if not j:
                    assert a == 0
                y[j] = a
            x = y
        assert not any(x)


def windows():
    total = 0
    for n in range(2, 7):
        for k in range(n):
            p = tuple((i + k) % n for i in range(n))
            s = tuple((i + k + 1) % n for i in range(n))

            def word(i, j, n=n):
                return [1 + (i + x) % n for x in range(j)]

            def rows(g, k=k, n=n):
                return [
                    word(i, k) + [-a for a in reversed(word(g[i], k + 1))]
                    for i in range(n)
                ]

            for f in permutations(range(n)):
                if cycles(f) != 1:
                    continue
                u = mul(inv(s), inv(f), p)
                if cycles(u) + cycles(mul(f, inv(u))) != n + 1:
                    continue
                result = invariants(n, rows(f))
                assert result == invariants(n, rows(u))
                if result == (0, []):
                    assert additive(f, p, s)
                if have_cyclic_proof(f, p, s):
                    nilpotent(f, p, s)
                    assert result == (0, [])
                    total += 1
    assert total


if __name__ == "__main__":
    linear()
    windows()
    print(
        "Commuting ranks, cyclic differences, square roots, affine tests and both window systems verified."
    )
