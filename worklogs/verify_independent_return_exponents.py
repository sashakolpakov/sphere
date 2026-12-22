"""Independent exponents, local rotations, based presentations and kernel forms."""

from collections import Counter
from itertools import combinations
from random import Random

from verify_all_commuting_registers import invariants
from verify_register_first_return import hom
from verify_residue_complements import cycles
from verify_three_forests import det
from verify_two_hub_rotations import c, cyc, inv, invert, mul, o


def walk(p, k, bits):
    n = len(p)
    r = mul(p, k, inv(p))
    rows = []
    slots = {}
    pairs = []
    a = inv(p)
    for perm, steps in [
        (k, lambda i: [(2, "p")]),
        (k, lambda i: [(3, "l"), (2, "l")]),
        (mul(k, r), lambda i: [(-1, "n"), (2, "r"), (1, "u"), (3, "m"), (2, "m")]),
        (tuple(range(n)), lambda i: [(-3, "o"), (1, "f"), (3, "i"), (-1, "g")]),
        (p, lambda i: [(3, "w")] * bits[i] + [(1, "w")]),
    ]:
        for group in cycles(perm):
            row = []
            edges = []
            for i in group:
                j = i
                for g, label in steps(i):
                    edge = a[j] if g == -1 else j
                    x = 1 + (abs(g) - 1) * n + edge
                    row.append(x if g > 0 else -x)
                    start = (j, g, label)
                    j = {1: p[j], -1: a[j], 2: k[j], 3: j, -3: j}[g]
                    end = (j, -g, label)
                    assert start not in slots and end not in slots
                    slots[start] = len(slots)
                    slots[end] = len(slots)
                    edges.append((slots[start], slots[end]))
                assert j == perm[i]
            pairs.extend((u[1], v[0]) for u, v in zip(edges, edges[1:] + edges[:1]))
            rows.append(row)
    assert sum(map(len, rows)) == 13 * n + sum(bits)
    rot = []
    for i in range(n):
        for g, order in enumerate(("nufwg", "prlm", "lmiwo" if bits[i] else "lmio"), 1):
            for a in (g, -g):
                rot.append(
                    tuple(slots[i, a, z] for z in (order if a > 0 else order[::-1]))
                )
    R = cyc(len(slots), *rot)
    M = cyc(len(slots), *pairs)
    assert o(M, R) == n
    actual = Counter(map(len, cycles(mul(R, M))))
    assert actual == Counter(
        {2: 2 * n + 2 * sum(bits), 3: 6 * n - 2 * sum(bits), 4: n + sum(bits)}
    )
    seen = {0}
    while len(seen) < n:
        for u in sorted(seen):
            for g in [p, k]:
                if g[u] not in seen:
                    rows.append([u + 1 + (n if g is k else 0)])
                    seen.add(g[u])
    return rows


def native(p, k, bits):
    n = len(p)
    rows = []
    for i in range(n):
        rows.extend(
            [[i + 1 + n, i + 1, -1 - k[i]], [-1 - i - n, i + 1, n + 1 + p[i], -1 - i]]
        )
    for group in cycles(p):
        rows.append(
            [i + 1 for i in group] + [n + 1 + group[0]] * sum(bits[i] for i in group)
        )
    return rows


def form(p, k, bits, rows, stats):
    n = len(p)
    U, V = cycles(k), cycles(p)
    B = [[len(set(u) & set(v)) for v in V] for u in U]
    r = [sum(bits[i] for i in v) for v in V]
    for J in combinations(range(len(V)), len(U)):
        invB = invert([[row[j] for j in J] for row in B])
        if invB:
            break
    else:
        return
    basis = []
    for j in range(len(V)):
        if j in J:
            continue
        x = [int(i == j) for i in range(len(V))]
        for h, row in zip(J, invB):
            x[h] = -sum(row[i] * B[i][j] for i in range(len(U)))
        basis.append(x)

    def value(y, x):
        val = sum(a * b * d for a, b, d in zip(y, x, r))
        ex = {i: x[j] for j, v in enumerate(V) for i in v}
        ey = {i: y[j] for j, v in enumerate(V) for i in v}
        for u in U:
            height = 0
            for i in u:
                val -= height * ey[i]
                height -= ex[i]
            assert height == 0
        return val

    Q = [[value(y, x) for x in basis] for y in basis]
    for i, x in enumerate(basis):
        for j, y in enumerate(basis):
            assert Q[i][j] + Q[j][i] == sum(
                a * b * (2 * d - len(v)) for a, b, d, v in zip(x, y, r, V)
            )
    # The transport equations in each cycle sum to zero after abelianization.
    omit = {2 * v[-1] + 1 for v in V}
    rows = [w for i, w in enumerate(rows) if i not in omit]
    mat = [[row.count(j) - row.count(-j) for j in range(1, 2 * n + 1)] for row in rows]
    assert abs(det(Q)) == abs(det(mat))
    stats["forms"] += 1
    if basis:
        stats["nonempty"] += 1


def main():
    rng = Random(9328)
    stats = Counter()
    for n in range(1, 10):
        for _ in range(125):
            p, k = [tuple(rng.sample(range(n), n)) for _ in range(2)]
            bits = [rng.randrange(2) for _ in range(n)]
            core = native(p, k, bits)
            form(p, k, bits, core, stats)
            r = mul(p, k, inv(p))
            if o(k, r) != 1 or 2 * c(k) + c(mul(k, r)) != n + 2:
                continue
            raw = walk(p, k, bits)
            assert invariants(3 * n, raw) == invariants(2 * n, core)
            stats["orders"] += 1
            if n <= 4 and stats[n] < 14:
                assert hom(3 * n, raw, {}) == hom(2 * n, core, {})
                stats[n] += 1
    assert stats["nonempty"] > 0 and stats[4] > 0
    print(stats)


if __name__ == "__main__":
    main()
