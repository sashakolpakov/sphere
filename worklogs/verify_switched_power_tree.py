"""Check the switches on cycles, integral ranks, forests and nonabelian label counts."""

from collections import Counter
from itertools import permutations, product
from math import gcd
from random import Random

from verify_all_commuting_registers import invariants
from verify_register_first_return import hom
from verify_residue_complements import cycles
from verify_two_hub_rotations import c, inv, mul, orbs


def component_count(n, edges):
    names = list(range(n))
    for x, y in edges:
        a, b = names[x], names[y]
        names = [a if u == b else u for u in names]
    return len(set(names))


def prefix(q, S):
    return c(q) + c(mul(inv(S), q)) == len(q) + 1


def check(q, r, steps, stats):
    n = len(q)
    S = tuple(range(1, n)) + (0,)
    p = list(range(n))
    wins = []
    for C, a in zip(cycles(r), steps, strict=True):
        for j, i in enumerate(C):
            p[i] = C[(j + a) % len(C)]
            wins.append([C[(j - k) % len(C)] + 1 for k in range(abs(a))])
    p = tuple(p)
    if not prefix(mul(q, inv(p)), S):
        return
    t = mul(inv(S), q)
    u = mul(inv(r), q, r)
    K = mul(inv(t), u)
    W = mul(S, inv(r), q, r, inv(q))
    assert K == mul(inv(q), W, q)
    h0 = mul(q, r, inv(q))
    raw = wins + [
        [x for i in f for x in (-r[inv(q)[i]] - 1, h0[i] + 1)] for f in cycles(W)
    ]
    E = cycles(p)
    m = len(E)
    e = {x: j for j, z in enumerate(E) for x in z}
    sig = tuple(e[r[z[0]]] for z in E)
    assert all(e[r[i]] == sig[e[i]] for i in range(n))
    J = cycles(sig)
    assert len(J) == c(r)
    rel = []
    for C, a in zip(cycles(r), steps, strict=True):
        g = gcd(len(C), a)
        z = next(z for z in J if e[C[0]] in z)
        assert len(z) == g
        rel.append([j + 1 for j in z] * (abs(a) // g))
    rows = [[x for i in f for x in (e[i] + 1, -e[u[i]] - 1)] for f in cycles(K)]
    A, B = orbs(t, p), orbs(q, p)
    v = len(A) + len(B)
    X = {i: j for j, z in enumerate(A) for i in z}
    Y = {i: j for j, z in enumerate(B, len(A)) for i in z}
    T = [(X[z[0]], Y[z[0]]) for z in E]
    assert m + 1 == v and component_count(v, T) == 1
    H = [(T[j][0], T[sig[j]][1]) for j in range(m)]
    h = component_count(v, H)
    assert h <= 1 + m - len(J)
    for row in rows:
        for i, x in enumerate(row):
            tail = int(x < 0)
            assert H[abs(x) - 1][tail] == H[abs(row[i - 1]) - 1][tail]
    short = n <= 4 or (n <= 6 and stats["checks"] % 101 == 0)
    ab = invariants(n, raw)
    assert ab == invariants(m, rows + rel)
    if short:
        assert hom(n, raw, {}) == hom(m, rows + rel, {})
        stats["nonabelian"] += 1
    good = all(a and len(z) % a == 0 for a, z in zip(steps, cycles(r), strict=True))
    if h == 1 + m - len(J) and good:
        forests = [f for f in product(*J) if component_count(v, [H[j] for j in f]) == h]
        assert len(forests) == 1
        bare = rows + [[j + 1] for j in forests[0]]
        assert ab == invariants(m, bare)
        if short:
            assert hom(m, bare, {}) == hom(n, raw, {})
        stats["forest"] += 1
        stats["switched"] += m < n and m > len(J)
    else:
        assert ab != (0, [])
    if m == n:
        ok = good and c(K) == 1 + 2 * (n - c(r))
        assert ok == (ab == (0, []))
        if ok:
            assert prefix(inv(r), mul(inv(t), q))
            if short:
                assert hom(n, raw, {}) == 1
            stats["return"] += 1
    stats["checks"] += 1


def main():
    rng = Random(80457)
    stats = Counter()
    for n in range(1, 8):
        S = tuple(range(1, n)) + (0,)
        prefixes = [q for q in permutations(range(n)) if prefix(q, S)]
        for _ in range(450):
            q = rng.choice(prefixes)
            r = tuple(rng.sample(range(n), n))
            C = cycles(r)
            check(q, r, [len(z) for z in C], stats)
            check(q, r, [rng.choice((0, -1, 1, 2, -2, 2 * len(z))) for z in C], stats)
            w = rng.choice(prefixes)
            p = mul(inv(w), q)
            check(q, p, [1] * c(p), stats)
    assert stats["switched"] and stats["return"] and stats["forest"]
    print("Power trees", stats)


if __name__ == "__main__":
    main()
