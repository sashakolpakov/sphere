"""Check the cube record using only permutations in the cubic mother.

python3 -B worklogs/verify_cubic_extension_cube.py
"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations
from math import factorial

from verify_residue_complements import cycles, inv, mul

stats = Counter()


def orbits(*generators):
    unseen = set(range(len(generators[0])))
    while unseen:
        queue = [min(unseen)]
        unseen.remove(queue[0])
        for i in queue:
            for g in generators:
                if g[i] in unseen:
                    unseen.remove(g[i])
                    queue.append(g[i])
        yield queue


def image_order(y, z):
    e = tuple(range(len(y)))
    seen = {e}
    growth = [e]
    for x in growth:
        for g in (y, z):
            a = mul(g, x)
            if a not in seen:
                seen.add(a)
                growth.append(a)
    return len(seen)


def reconstruct(y, z, p):
    """Return every compatible root using one starting image per even-word orbit."""
    n = len(z)
    left = [mul(y, z), mul(z, z)]
    right = [mul(y, p, inv(z)), p]

    def extend(f):
        if len(f) == n:
            q = tuple(f[i] for i in range(n))
            if mul(q, q) == mul(y, q, z) and mul(q, q, q) == mul(y, p, z):
                yield q
            return
        root = next(i for i in range(n) if i not in f)
        for target in set(range(n)) - set(f.values()):
            values = {**f, root: target}
            path = [root]
            ok = True
            for i in path:
                for a, b in zip(left, right):
                    u, v = a[i], b[values[i]]
                    if u in values:
                        if values[u] != v:
                            ok = False
                            break
                    else:
                        values[u] = v
                        path.append(u)
                if not ok:
                    break
            if ok and len(set(values.values())) == len(values):
                yield from extend(values)

    return set(extend({}))


def profile(p):
    return sorted(map(len, cycles(p)))


def component_test(p, M):
    """Compare actual touched cycles with the restricted permutations."""
    D = {i for i, j in enumerate(p) if i != j}
    g = mul(p, M)
    touched = sum(bool(D.intersection(c)) for c in cycles(g))
    rank = len(p) - len(cycles(p))
    f, b, excess, blocks = 0, 0, 0, 0
    for part in orbits(p, M):
        to = {v: i for i, v in enumerate(sorted(D.intersection(part)))}
        if not to:
            continue

        def first(x, to=to):
            x = M[x]
            while x not in to:
                x = M[x]
            return to[x]

        alpha = tuple(to[p[x]] for x in to)
        beta = tuple(first(x) for x in to)
        face = mul(alpha, beta)
        assert len(list(orbits(alpha, beta))) == 1
        assert len(cycles(face)) == sum(c[0] in part for c in cycles(g))
        m = len(to)
        k = m - len(cycles(alpha))
        w = len(cycles(beta)) - 1
        t = len(cycles(face))
        e = k - w - t + 1
        assert w <= k and e >= 0 and e % 2 == 0
        d = max(profile(g))
        ratio = Fraction(3, 2 * d)
        assert e <= (1 - ratio) * (k - w) + 1 + ratio * abs(k - Fraction(2 * m, 3))
        f += t
        b += w + 1
        excess += e
        blocks += 1
    assert f == touched and excess + b - blocks == rank - (f - blocks)
    stats["multiple components"] += blocks > 1
    stats["positive excess"] += excess > 0
    return touched


def record(y, z, k):
    p = mul(k, z, z, inv(k))
    L = mul(y, z)
    U = mul(k, k, k)
    assert mul(k, k) == mul(y, k, z) and mul(y, p, z) == U
    assert mul(k, L, inv(k)) == mul(y, p, inv(z)) == mul(U, inv(z), inv(z))
    assert profile(mul(p, inv(L))) == profile(L)
    assert profile(mul(p, z, y)) == profile(U)
    t1 = component_test(p, inv(L))
    assert t1 == sum(any(p[i] != i for i in c) for c in cycles(L))
    t2 = component_test(p, mul(z, y))
    assert t2 * max(profile(U)) >= sum(i != j for i, j in enumerate(p))
    return p


def check(n):
    names = tuple(range(n))
    by = defaultdict(lambda: defaultdict(set))
    for B in permutations(names):
        if mul(B, B) != names:
            continue
        for z in permutations(names):
            y = mul(B, z, B, inv(z), B)
            if len(list(orbits(y, z))) > 1:
                continue
            k = mul(B, z)
            p = record(y, z, k)
            by[y, z][p].add(k)
    for (y, z), table in by.items():
        J = list(orbits(mul(y, z), mul(z, z)))
        assert len(J) <= 2
        if any(d % 2 for d in profile(y) + profile(z)):
            assert len(J) == 1
        sym = n >= 4 and image_order(y, z) == factorial(n)
        for p, group in table.items():
            assert reconstruct(y, z, p) == group
            assert len(group) <= n ** len(J)
            if sym:
                assert len(group) == 1
                stats["symmetric"] += 1
            stats["multiple roots"] += len(group) > 1
            stats["fibres"] += 1


if __name__ == "__main__":
    for n in range(1, 6):
        check(n)
    assert all(stats.values())
    assert Fraction(2) - Fraction(9, 4 * 26) == Fraction(199, 104)
    print(dict(stats))
