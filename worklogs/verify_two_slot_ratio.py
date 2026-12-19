"""Verify the path classification over the plane commuting tuple."""

from collections import Counter
from itertools import permutations

from verify_five_directed_returns import parts
from verify_two_block_five_returns import nullity
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive
from verify_universal_slot_lifts import family, substitute


def types(names):
    """Representatives of cycle types in increasing order of cycle lengths."""

    def split(left, start):
        if not left:
            yield []
        for width in range(start, len(left) + 1):
            for tail in split(left[width:], width):
                yield [left[:width]] + tail

    return split(names, 1)


def masks(n, r):
    for paired in types(list(range(0, 2 * r, 2))):
        partners = [[i + 1 for i in row] for row in paired]
        for single in types(list(range(2 * r, n))):
            yield perm(n, *(paired + partners + single))


def equations(j, sig, t, u):
    # B consists of the larger sites of the transpositions in this numbering.
    back = inv(u)
    tb = inv(t)
    x = [[i + 1] if i > j[i] else [] for i in range(len(j))]
    projected = []
    full = []
    for i, h in enumerate(j):
        if i > h:
            continue
        if i == h:
            projected.append([i + 1])
            continue
        projected.append([i + 1])
        w = []
        for a in [i, h]:
            w += [b + 1 for b in (a, sig[a], back[a], j[back[a]])]
        projected.append(w)
        left = [1 + i, -1 - back[i], 1 + tb[sig[i]], -1 - sig[i]]
        right = [1 + h, -1 - back[h], 1 + tb[sig[h]], -1 - sig[h]]
        full.append(left + [-a for a in reversed(right)])
    return nullity((perm(len(j)),), projected), substitute(full, x)


def check(j, sig, u, stats):
    n = len(j)
    t = mul(sig, u, j)
    p = mul(t, inv(u))
    if any(p[h] != i for i, h in enumerate(p)):
        return
    comp = parts(t, u)
    rolls = parts(mul(t, u))
    if len(rolls) + cycles(t) + cycles(u) != n + 2 * len(comp):
        return
    marked = {i for i in range(n) if i <= j[i]}
    active = [[i for i in row if i in marked] for row in rolls]
    active = [row for row in active if row]
    if len(active) != len(comp):
        return
    stats["plane candidates"] += 1
    if not transitive(t, u, perm(n, sorted(marked))):
        return
    loss, _ = equations(j, sig, t, u)
    if loss:
        return
    stats["binary passes"] += 1
    z = perm(n, [i for row in active for i in row])
    v = mul(inv(t), z, inv(u))
    assert cycles(t) + cycles(v) + cycles(u) + cycles(z) == 2 * n + 2
    assert mul(sig, sig) == perm(n) and mul(p, sig) == mul(sig, p)
    assert {frozenset(c) for c in parts(j, p)} == {
        frozenset(c) for c in parts(j, p, sig)
    }
    m = mul(u, j, inv(u))
    assert {frozenset(c) for c in parts(j, p)} == {frozenset(c) for c in comp}
    for row in comp:
        sites = set(row)
        c = {i for i in sites if j[i] == i}
        assert all(sig[i] in sites and j[i] in sites for i in sites)
        assert sum(i < p[i] for i in sites) == len(marked & sites) - 1
        assert {u[i] for i in c} == {i for i in sites if m[i] == i}
        assert all(t[u[i]] == i for i in sites - marked)
        if sig[row[0]] == row[0]:
            assert len(c) == 1 and all(sig[i] == i for i in sites)
            continue
        assert len(c) == 2 and len(row) in (2, 6)
        assert all(sig[i] != i and p[i] != i for i in sites)
        if len(row) == 6:
            assert all(j[u[i]] == u[i] for i in sites - marked)
            stats["six-site components"] += 1
        path = [min(c)]
        for i in path:
            h = p[i] if len(path) % 2 else j[i]
            if h != i:
                path.append(h)
        assert set(path) == sites and [sig[i] for i in path] == path[::-1]


def main():
    stats = Counter()
    for n in range(1, 8):
        for r in range(n // 2 + 1):
            j = perm(n, *((2 * i, 2 * i + 1) for i in range(r)))
            for sig in masks(n, r):
                for u in permutations(range(n)):
                    check(j, sig, u, stats)
    # s0,b1,s1,b0,o0,o1
    j = perm(6, (0, 1), (2, 3))
    sig = perm(6, (0, 2), (1, 3), (4, 5))
    u = perm(6, (3, 4, 1, 5))
    t = perm(6, (3, 0, 4), (1, 2, 5))
    assert mul(sig, u, j) == t
    assert equations(j, sig, t, u) == (0, family([[2], [4]]))
    assert stats["six-site components"] > 0
    print(dict(stats))


if __name__ == "__main__":
    main()
