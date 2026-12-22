"""Check the paired-row increment argument on original flag actions.

Use python3 -B worklogs/verify_cayley_rows.py.
"""

from collections import Counter, defaultdict
from random import Random

from verify_flag_hierarchy import action, bits, blocks, count, mul, orbit, rank
from verify_walk_any_degree import inverse, null


def cycles(p):
    used = set()
    out = []
    for i in range(len(p)):
        if i in used:
            continue
        row = []
        while i not in used:
            used.add(i)
            row.append(i)
            i = p[i]
        assert i == row[0]
        out.append(row)
    return out


def rank_pass(T, m, R):
    row = blocks(T, m)
    assert 6 * count(row) == len(T)
    return (
        rank(bits(row[i] for i in c) for c in cycles(mul(inverse(R), m))) == len(T) // 6
    )


def prepare(data, rng):
    p, q, c, links, *_ = data
    a, b = mul(p, c), mul(q, c)
    F = mul(a, b)
    packet, row, letter = blocks(a, b), blocks(a, c), blocks(b, c)
    forest = []
    gone = set()
    labels = list(set(row))
    rng.shuffle(labels)
    for i in labels:
        root = orbit(len(a), forest)
        u, v = packet[i], packet[c[i]]
        if root[u] != root[v]:
            forest.append((u, v))
            gone.add(i)
    keep = [i for i in range(len(p)) if row[i] not in gone]
    assert len(keep) == len(p) // 2 + 6
    idx = {i: u for u, i in enumerate(keep)}

    def restrict(x):
        return [idx[x[i]] for i in keep]

    def bypass(first, next_step):
        out = []
        for i in keep:
            j = first[i]
            while j not in idx:
                j = next_step[j]
            out.append(idx[j])
        return out

    T, m, C = map(restrict, (a, p, c))
    t = bypass(b, mul(b, c))
    R = mul(T, t)
    assert R == bypass(F, mul(F, p))
    assert C == mul(inverse(T), m)
    assert mul(inverse(R), m) == bypass(q, q)
    assert len(cycles(q)) == len(cycles(bypass(q, q)))
    assert count(blocks(p, q)) == count(blocks(m, R))
    assert rank_pass(T, m, R)
    anchors = []
    for link in links:
        i = next(idx[d] for d in keep if letter[d] == link)
        anchors.append((i, C[i]))
    assert count(orbit(len(m), list(enumerate(m)) + list(enumerate(R)) + anchors)) == 1
    return T, m, R, anchors


def alignments(T, m, R, anchors, rng):
    n = len(T)
    I = list(range(n))
    base = cycles(R)

    def test(h):
        assert h[0] == 0 and mul(R, h) == mul(h, R)
        S = mul(h, mul(T, inverse(h)))
        if mul(m, mul(S, m)) != inverse(S) or 6 * count(blocks(S, m)) != n:
            return False
        C = mul(inverse(S), m)
        if any(C[i] != j for i, j in anchors):
            return False
        return rank_pass(S, m, R)

    yield I
    for u, x in enumerate(base[1:], 1):
        for a in range(1, len(x)):
            h = I[:]
            for j, v in enumerate(x):
                h[v] = x[(j + a) % len(x)]
            if test(h):
                yield h
        for y in base[u + 1 :]:
            if len(x) != len(y):
                continue
            for a in range(len(x)):
                h = I[:]
                for j, v in enumerate(x):
                    w = y[(j + a) % len(y)]
                    h[v], h[w] = w, v
                if test(h):
                    yield h
    parts = defaultdict(list)
    for x in base[1:]:
        parts[len(x)].append(x)
    for _ in range(60):
        h = I[:]
        for d, rows in parts.items():
            for x, y in zip(rows, rng.sample(rows, len(rows))):
                a = rng.randrange(d)
                for j, v in enumerate(x):
                    h[v] = y[(j + a) % d]
        if h != I and test(h):
            yield h


def times(x, y):
    # D8 element r^i s^j encoded by 2i+j.
    return 2 * ((x // 2 + (-1) ** (x & 1) * (y // 2)) % 4) + ((x ^ y) & 1)


def inv(x):
    return x if x & 1 else (-x) % 8


def ratio(x, y):
    return times(inv(x), y)


def check_identity(T, m, R, h, x):
    """Verify the noncommutative equalities before imposing equal marks."""
    hi = inverse(h)
    S = mul(h, mul(T, hi))
    a, b = inverse(T), inverse(S)
    y = [x[i] for i in hi]
    d = [times(u, inv(v)) for u, v in zip(y, x)]
    g = [times(d[j], inv(d[i])) for i, j in enumerate(m)]
    marks = []
    for i, j in enumerate(m):
        assert g[j] == inv(g[i])
        q = ratio(x[i], x[T[i]])
        qb = ratio(x[j], x[a[j]])
        p = ratio(x[j], x[i])
        pT = ratio(x[m[T[i]]], x[T[i]])
        assert times(times(qb, pT), inv(q)) == p
        assert g[i] == times(times(y[j], p), inv(y[i]))
        marks.append((ratio(x[i], x[R[i]]), q, ratio(x[i], x[a[i]]), p, pT))
    if all(marks[i] == marks[j] for i, j in enumerate(h)):
        assert all(g[i] == g[j] for i, j in enumerate(S))
        assert all(d[i] == d[j] for i, j in enumerate(R))
        for c in cycles(mul(inverse(R), m)):
            z = 0
            for i in c:
                z = times(z, inv(g[i]))
            assert z == 0
        # Binary rank suffices for D8. Any nontrivial subgroup of D8
        # has a nonzero map to C2.
        assert all(i == 0 for i in g)
        assert y == x
    assert mul(b, m) == mul(m, S)


def identifiers(a):
    z = {}
    return [z.setdefault(v, len(z)) for v in a]


def stabilize(T, m, R, colors):
    n = len(T)
    a = inverse(T)

    def forms(i):
        return [(i, R[i]), (i, T[i]), (i, a[i]), (i, m[i]), (T[i], m[T[i]])]

    equations = []
    partitions = []
    while True:
        old = count(colors)
        seq = [None] * n
        for c in cycles(R):
            for k, v in enumerate(c):
                seq[v] = tuple(colors[j] for j in c[k:] + c[:k])
        colors = identifiers(seq)
        first = {}
        equations = []
        for i, col in enumerate(colors):
            j = first.setdefault(col, i)
            if i != j:
                for A, B in zip(forms(i), forms(j)):
                    equations.append(bits(A + B))
        basis = null(
            [bits(k for k, e in enumerate(equations) if (e >> j) & 1) for j in range(n)]
        )
        refinements = [
            bits(k for k, v in enumerate(basis) if (v >> i) & 1) for i in range(n)
        ]
        colors = identifiers(zip(colors, refinements))
        partitions.append(colors)
        if count(colors) == old:
            break
    return partitions


def check(data, rng, stats):
    T, m, R, anchors = prepare(data, rng)
    n = len(T)
    row = blocks(T, m)
    candidates = {tuple(h) for h in alignments(T, m, R, anchors, rng)}
    stats["other alignments"] += len(candidates) - 1
    stats["bridges"] += len(anchors)
    for h in candidates:
        check_identity(T, m, R, h, [rng.randrange(8) for i in range(n)])
        labels = [rng.randrange(8) for i in range(n)]
        check_identity(T, m, R, h, [labels[i] for i in row])
    for levels in [1, 2, 3]:
        colors = [rng.randrange(levels) for _ in T]
        admissible = [
            h
            for h in candidates
            if all(colors[i] == colors[j] for i, j in enumerate(h))
        ]
        parts = stabilize(T, m, R, colors)
        stats["extra rounds"] += max(0, len(parts) - 2)
        for p in parts:
            assert all(all(p[i] == p[j] for i, j in enumerate(h)) for h in admissible)


def main():
    rng = Random(4382421)
    stats = Counter()
    for n in range(1, 6):
        got = 0
        for _ in range(10000):
            data = action(n, rng)
            if data:
                check(data, rng, stats)
                got += 1
                if got == 32:
                    break
        assert got
        print(n, got)
    print(stats)
    assert all(stats[x] for x in ["bridges", "other alignments", "extra rounds"])


if __name__ == "__main__":
    main()
