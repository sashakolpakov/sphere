"""Trees of RM orbits, based words, gauges, and joining the local blocks."""

from collections import Counter
from random import Random

from verify_positive_cycle_forms import crosses, rank
from verify_residue_complements import cycles
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def labels(sets):
    return {x: i for i, z in enumerate(sets) for x in z}


def parts(C, E):
    order = labels([[x] for x in cycles(C)[0]])
    edges = cycles(E)
    ids = list(range(len(edges)))
    for i, (x, y) in enumerate(edges):
        for j, (u, v) in enumerate(edges[:i]):
            if crosses((order[x], order[y]), (order[u], order[v])):
                ids = [ids[i] if a == ids[j] else a for a in ids]
    return [
        [x for x in cycles(C)[0] if ids[labels(edges)[x]] == t]
        for t in sorted(set(ids))
    ]


def incidence(P, edge):
    rows = []
    for z in cycles(P):
        row = 0
        for x in z:
            row ^= 1 << edge[x]
        rows.append(row)
    return rank(rows)


def evaluate(z, words, edge):
    out = (0, 1, 2)
    for x in z:
        u = words[edge[x]]
        out = mul(out, u if x % 2 else inv(u))
    return out


def factors(Q):
    out = [(z[0], i) for z in cycles(Q) for i in z[1:]]
    W = tuple(range(len(Q)))
    for pair in out:
        W = mul(cyc(len(Q), pair), W)
    assert W == Q
    return out


def arcs(E, M):
    data = []
    for z in orbs(E, M):
        x = next(x for x in z if x % 2)
        data.append((x, M[x]))
    return data


def check(C, E, M, R, rng, stats):
    n = len(C)
    m = n // 4
    b = c(R)
    assert all(i % 2 != R[i] % 2 for i in R)
    assert all(i % 2 == E[i] % 2 for i in E)
    assert all(i % 2 != M[i] % 2 for i in M)
    assert mul(E, M) == mul(M, E)
    S = mul(R, M)
    Q = mul(C, inv(R))
    edge = labels(orbs(E, M))
    u, v, s = o(R, M), o(Q, S), c(S)
    assert n - c(Q) == b - 1
    assert incidence(S, edge) <= m - b + u
    if incidence(mul(C, M), edge) != m:
        stats["subrank"] += 1
        return
    assert incidence(S, edge) == m - b + u
    assert s == u + v - 1 and c(Q) + s + c(mul(Q, S)) == n + 2 * v
    assert o(R, M, Q) == 1

    # Start with noncommuting vertex potentials and impose each split by a gauge.
    vertex = labels(cycles(R))
    clusters = list(range(b))
    ends = [(vertex[x], vertex[y]) for x, y in arcs(E, M)]
    assert all(vertex[i] == vertex[E[i]] for i in E)
    potentials = [tuple(rng.sample(range(3), 3)) for _ in range(b)]
    words = [mul(inv(potentials[x]), potentials[y]) for x, y in ends]
    W = S
    joins = 0
    unit = (0, 1, 2)
    for x, y in factors(Q):
        old = cycles(W)
        assert all(evaluate(z, words, edge) == unit for z in old)
        a, t = clusters[vertex[x]], clusters[vertex[y]]
        assert a != t
        nxt = mul(cyc(n, (x, y)), W)
        if c(nxt) < c(W):
            joins += 1
        else:
            z = [x]
            while W[z[-1]] != y:
                z.append(W[z[-1]])
            value = evaluate(z, words, edge)
            gauge = [value if h == a else unit for h in clusters]
            words = [mul(inv(gauge[i]), w, gauge[j]) for (i, j), w in zip(ends, words)]
            stats["gauges"] += int(value != unit)
        assert all(evaluate(z, words, edge) == unit for z in cycles(nxt))
        clusters = [a if z == t else z for z in clusters]
        W = nxt
    assert joins == u - 1 and W == mul(C, M)
    assert all(w == unit for w in words)
    stats["trees"] += 1
    stats["joins"] += joins
    stats["single_crossings"] += b == m
    stats["coarser"] += int(b < len(parts(C, E)))


def join(R, E, M, rng, stats):
    n = len(R)
    S = mul(R, M)
    W = tuple(range(n))
    adj = arcs(E, M)
    rng.shuffle(adj)
    pins = []
    for x, _ in adj:
        if rng.randrange(2):
            x = E[x]
        y = W[S[x]]
        old = mul(W, R)
        comps = labels(cycles(old))
        if comps[x] == comps[y]:
            continue
        assert x % 2 == y % 2 == 1
        U = mul(W, S)
        W = mul(cyc(n, (x, y)), W)
        assert c(mul(W, R)) == c(old) - 1
        assert c(mul(W, S)) == c(U) + 1
        pins.append(x)
        assert all(W[S[z]] == z for z in pins)
    C = mul(W, R)
    assert c(C) == 1 and len(pins) == c(R) - 1
    assert cyc(n, *parts(C, E)) == R
    assert all(i % 2 != C[i] % 2 for i in C)
    check(C, E, M, R, rng, stats)
    stats["restored"] += 1
    return C


def sample(blocks, rng):
    """Mix three crossing-connected shapes with two colours on their shores."""
    cells = {
        1: ([(0, 2)], [(1, 3)]),
        3: ([(0, 2), (4, 10), (6, 8)], [(1, 7), (3, 5), (9, 11)]),
        4: ([(0, 2), (4, 14), (6, 12), (8, 10)], [(1, 7), (3, 5), (9, 15), (11, 13)]),
    }
    rotations, pairs = [], []
    H, P = [[], []], [[], []]
    n = 0
    for k, side in blocks:
        rotations.append(list(range(n, n + 4 * k)))
        white, black = cells[k]
        for i in range(k):
            e = tuple(n + a for a in white[i])
            f = tuple(n + a for a in black[i])
            H[side].append(e)
            P[1 - side].append(f)
            pairs.extend([e, f])
        n += 4 * k
    matching = []
    for X, Y in zip(H, P):
        assert len(X) == len(Y)
        rng.shuffle(X)
        for e, f in zip(X, Y):
            matching.extend(zip(e, f if rng.randrange(2) else f[::-1]))
    return cyc(n, *rotations), cyc(n, *pairs), cyc(n, *matching)


def main():
    rng = Random(4485)
    stats = Counter()
    for counts in ([1], [1, 1], [1, 1, 1], [3], [1, 3], [4, 4], [1, 4, 3]):
        blocks = [(k, side) for k in counts for side in (0, 1)]
        for _ in range(20):
            R, E, M = sample(blocks, rng)
            if o(R, M) == 1:
                join(R, E, M, rng, stats)
            C = cyc(len(R), tuple(range(len(R))))
            check(C, E, M, R, rng, stats)
    for t in range(2, 9):
        R = cyc(8 * t, *[tuple(range(x, x + 4)) for x in range(0, 8 * t, 4)])
        E = mul(R, R)
        M = tuple((i // 8) * 8 + 7 - i % 8 for i in range(8 * t))
        C = cyc(8 * t, tuple(range(8 * t)))
        check(C, E, M, R, rng, stats)
        check(C, E, M, C, rng, stats)
    print("Positive cycle blocks", stats)
    assert all(stats[k] for k in ("trees", "restored", "joins", "gauges", "coarser"))


if __name__ == "__main__":
    main()
