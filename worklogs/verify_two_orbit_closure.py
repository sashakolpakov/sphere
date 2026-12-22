"""Check both orbit rules, the bridge obstruction and decoding on renamed slots."""

from collections import Counter
from itertools import product
from random import Random

from verify_acyclic_tree_bijections import chain, vertices
from verify_residue_complements import cycles
from verify_tight_chains import describe, path, recover, swap
from verify_tree_return_bijection import paths
from verify_two_hub_rotations import inv, mul, o, plane


def analyze(P, R, Q):
    n = len(P)
    E = cycles(Q)
    D = vertices(mul(R, inv(P)))
    graphs = []
    for U, V in ((P, R), (mul(P, Q), mul(R, Q))):
        assert plane(U, V) and o(U, V) == 1
        x, y = vertices(U), vertices(V)
        graph = [(x[i], n + y[i]) for i in range(n)]
        dual = [(D[i], D[U[i]]) for i in range(n)]
        graphs.append((graph, dual))
    move = {}
    for mask in range(1 << len(E)):
        marks = {x for j, p in enumerate(E) if mask >> j & 1 for x in p}
        step = {}
        for s, (graph, dual) in enumerate(graphs):
            known = [(*graph[i], i) for i in marks]
            rest = [(*z, i) for i, z in enumerate(dual) if i not in marks]
            for j, pair in enumerate(E):
                if mask >> j & 1:
                    continue
                for i in pair:
                    ok = path(known, *graph[i]) is not None
                    assert ok == (
                        path([z for z in rest if z[2] != i], *dual[i]) is None
                    )
                    if ok:
                        step.setdefault(j, []).append((s, i))
        move[mask] = step
    return graphs, move


def closure(move, mask, bank=None):
    while True:
        add = sum(
            1 << j
            for j, opts in move[mask].items()
            if bank is None or any(s == bank for s, _ in opts)
        )
        if not add:
            return mask
        mask |= add


def decode(P, R, Q, move, mask, rng, stats):
    n = len(P)
    E = cycles(Q)
    b = tuple(rng.sample(range(n), n))
    W = mul(b, R, inv(b))
    J = mul(b, Q, inv(b))
    active = [
        X + tuple(n + i for i in inv(Y)) for X, Y in ((P, W), (mul(P, Q), mul(W, J)))
    ]
    got = {}

    def apply(x, y):
        if x >= n:
            x, y = y, x
        assert x < n <= y
        for i, j in ((x, y), (Q[x], n + J[y - n])):
            assert i not in got
            got[i] = j - n
            for s in range(2):
                active[s] = swap(active[s], (i, j))

    for j, (a, _) in enumerate(E):
        if mask >> j & 1:
            apply(a, n + b[a])
    marks = set(range(2 * n))
    used = set()
    while move[mask]:
        chosen = [[], []]
        for j, options in move[mask].items():
            s, i = rng.choice(options)
            used.add(s)
            chosen[s].append((i, n + b[i]))
            mask |= 1 << j
        decoded = []
        for perm, edges in zip(active, chosen, strict=True):
            for z in cycles(perm):
                local = [e for e in edges if e[0] in z]
                assert all(y in z for x, y in local)
                if not set(z) & marks:
                    assert not local
                    continue
                record = describe(z, local, marks, stats)
                decoded.extend(recover(z, record))
        assert len(decoded) == sum(map(len, chosen))
        marks = set()
        for x, y in decoded:
            if x >= n:
                x, y = y, x
            marks.update((x, y, Q[x], n + J[y - n]))
            apply(x, y)
    assert tuple(map(got.get, range(n))) == b
    stats["decoded"] += 1
    stats["both"] += len(used) == 2


def check(P, R, Q, rng, stats):
    E = cycles(Q)
    m = len(E)
    top = (1 << m) - 1
    graphs, move = analyze(P, R, Q)
    seeds = [mask for mask in range(top + 1) if closure(move, mask) == top]
    assert all(
        any(z & mask == mask for mask in seeds) == (z in seeds) for z in range(top + 1)
    )
    best = min(seeds, key=int.bit_count)
    stats["joint_gain"] += all(closure(move, best, s) != top for s in range(2))
    stats["multi_seed"] += best.bit_count() > 1
    decode(P, R, Q, move, best, rng, stats)
    skip = rng.randrange(m)
    for t in product(*(p for j, p in enumerate(E) if j != skip)):
        w = paths(m, graphs[0][1], t)
        if w is None:
            continue
        f = tuple(i for i in range(2 * m) if i not in t)
        v = paths(m + 2, [(x, y - 2 * m + len(cycles(P))) for x, y in graphs[0][0]], f)
        assert v is not None
        for a, i in enumerate(t):
            for j in t:
                assert (a + 1 in map(abs, w[Q[j]])) == (
                    f.index(Q[j]) + 1 in map(abs, v[i])
                )
        live = set(range(m - 1))
        holes = 1 << skip
        while live:
            nxt = {a for a in live if any(abs(k) - 1 in live for k in w[Q[t[a]]])}
            if nxt == live:
                a = rng.choice(sorted(live))
                holes |= 1 << next(j for j, p in enumerate(E) if t[a] in p)
                nxt.remove(a)
            live = nxt
        assert closure(move, holes, 0) == top
        stats["trees"] += 1


def join_blocks(t):
    q = (2, 4, 0, 5, 1, 3)
    u, v = (1, 3, 2, 4, 0, 5), (4, 2, 3, 1, 5, 0)

    def copies(x, y):
        return tuple(6 * i + j for i in range(2 * t) for j in (x if i < t else y))

    cycle = tuple((i + 6) % (12 * t) if i % 6 == 0 else i for i in range(12 * t))
    P, R = [mul(copies(x, mul(x, q)), cycle) for x in (u, v)]
    return P, R, copies(q, q)


def main():
    stats = Counter()
    rng = Random(624160)
    P, R, Q = join_blocks(1)
    check(P, R, Q, rng, stats)
    _, move = analyze(P, R, Q)
    assert [
        min(mask.bit_count() for mask in move if closure(move, mask, s) == 63)
        for s in (None, 0, 1)
    ] == [1, 2, 2]
    assert stats["joint_gain"]
    for m in range(2, 9):
        check(*chain(m), rng, stats)
        n = 2 * m
        for _ in range(1500):
            P = list(range(1, n)) + [0]
            R = P.copy()
            free = list(range(n))
            for _ in range(m):
                j = rng.randrange(len(free) - 1)
                x, y = free[j : j + 2]
                del free[j : j + 2]
                p = rng.choice([P, R])
                p[x], p[y] = p[y], p[x]
            Q = list(range(n))
            seq = rng.sample(Q, n)
            for a, b in zip(seq[::2], seq[1::2], strict=True):
                Q[a], Q[b] = b, a
            P, R, Q = map(tuple, (P, R, Q))
            if all(
                plane(x, y) and o(x, y) == 1
                for x, y in ((P, Q), (R, Q), (mul(P, Q), mul(R, Q)))
            ):
                check(P, R, Q, rng, stats)
    assert stats["both"] and stats["multi_seed"] and stats["trees"]
    print("Two orbit closure", stats)


if __name__ == "__main__":
    main()
