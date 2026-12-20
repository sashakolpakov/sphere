"""Compare the wheel, its interval projections and the two lists of products."""

import functools
import operator
from itertools import permutations

from verify_all_commuting_registers import based, invariants
from verify_five_directed_returns import parts
from verify_single_group_walks import normalize
from verify_uniform_eight_cycle import (
    cycles,
    eliminate,
    inv,
    inverse,
    mul,
    perm,
    reduce_word,
)


def below(r, l):
    return cycles(r) + cycles(mul(l, inv(r))) == len(l) + 1


def data(ls, rs):
    n = len(ls[0])
    assert all(
        cycles(l) == 1 and below(rs[i - 1], l) and below(rs[i], l)
        for i, l in enumerate(ls)
    )
    cs = [mul(l, inv(r)) for l, r in zip(ls, rs)]
    bs = [perm(n)]
    for c in cs:
        bs.append(mul(inv(c), bs[-1]))
    assert bs.pop() == perm(n)
    aa = [mul(inv(l), b) for l, b in zip(ls, bs)]
    assert all(mul(bs[(i + 1) % len(bs)], inv(a)) == rs[i] for i, a in enumerate(aa))
    groups = parts(*cs)
    assert sum(n - cycles(c) for c in cs) == 2 * (n - len(groups))
    return cs, bs, aa, groups


def wheel(bs, aa, groups):
    k, n = len(bs), len(bs[0])
    w = k + len(groups)
    root = {x: k + i for i, g in enumerate(groups) for x in g}
    edges = [
        (root[x % n] if a == -1 else a, w + x)
        for a in range(-1, k)
        for x in range(2 * n)
    ]

    def edge(a, x):
        return (a + 1) * (2 * n) + x

    rows = []
    orders = [{} for _ in edges]
    for j, p in enumerate(bs + aa):
        a, b = (-1, j) if j < k else (j - k, (j + 1) % k)
        for x, y in enumerate(p):
            row = [edge(a, x + n), edge(b, x + n), edge(b, y), edge(a, y)]
            for i, e in enumerate(row):
                orders[e][j] = 4 * len(rows) + i
            rows.append(row)
    seq = [list(range(k))] + [[i, k + (i - 1) % k, k + i] for i in range(k)]
    slots = [
        [idx[j] for j in seq[e // (2 * n)][:: 1 if e % (2 * n) < n else -1]]
        for e, idx in enumerate(orders)
    ]
    return normalize(w + 2 * n, edges, rows, slots)


def interval(l, x, y):
    w = []
    while x != y:
        w.append(x)
        x = l[x]
    return w


def project(l, r, z):
    return [
        reduce_word(
            functools.reduce(operator.iadd, (z[j] for j in interval(l, x, y)), [])
        )
        for x, y in enumerate(r)
    ]


def fixed(ls, rs):
    n = len(ls[0])
    z = [[i + 1] for i in range(n)]
    system = [functools.reduce(operator.iadd, (z[i] for i in parts(ls[-1])[0]), [])]
    for i in range(len(ls) - 1, -1, -1):
        z = project(ls[i], rs[i - 1], z)
    return system + [w + [-i - 1] for i, w in enumerate(z)]


def two_lists(rs, bs):
    _k, n = len(rs), len(bs[0])
    j = 0
    nums = []
    for r in rs:
        row = [None] * n
        for c in parts(r):
            if 0 not in c:
                j += 1
            for x in c:
                row[x] = [] if 0 in c else [j]
        nums.append(row)
    words = []
    for x in range(n):
        words.append(functools.reduce(operator.iadd, (v[x] for v in nums), []))
        words.append(
            functools.reduce(
                operator.iadd, (v[b[x]] for v, b in zip(nums, bs[1:] + bs[:1])), []
            )
        )
    return j, words


def compare(ls, rs, full=True):
    _cs, bs, aa, groups = data(ls, rs)
    n = len(ls[0])
    f, t = invariants(n, fixed(ls, rs))
    expected = f - len(groups) + 1, t
    size, paths_in = paths(ls, rs)
    assert invariants(size, paths_in) == (f, t)
    rank, rows = two_lists(rs, bs)
    assert rank == 2 * (n - len(groups)) and invariants(rank, rows) == expected
    if full:
        t, p, q = wheel(bs, aa, groups)
        walks = based((t, p, q), [(1,), (2,), (3,), (1, 2), (1, 3), (-2, 3)])
        assert invariants(3 * len(t), walks) == expected
    return expected


def paths(ls, rs):
    cs, _, _, _ = data(ls, rs)
    _k, n = len(ls), len(ls[0])
    j = 0
    steps = []
    for r in rs:
        d = {}
        for c in parts(r):
            for x in c[:-1]:
                j += 1
                d[x] = j
        steps.append(d)
    words = []
    for i, c in enumerate(cs):
        root = {x: b[0] for b in parts(c) for x in b}
        adj = {a: [] for a in root.values()}
        z = [[] for _ in range(n)]
        for x, id_ in steps[i].items():
            a, b = root[x], root[rs[i][x]]
            adj[a].append((b, id_))
            adj[b].append((a, -id_))
        queue = [root[0]]
        u = {root[0]: []}
        for a in queue:
            for b, id_ in adj[a]:
                if b not in u:
                    queue.append(b)
                    u[b] = u[a] + [id_]
        assert set(u) == set(adj)
        for x, y in enumerate(rs[i]):
            z[x] = reduce_word(inverse(u[root[x]]) + u[root[y]])
            if x in steps[i]:
                assert z[x] == [steps[i][x]]
        assert project(ls[i], rs[i], z) == z
        out = project(ls[i], rs[i - 1], z)
        for x, id_ in steps[i - 1].items():
            y = rs[i - 1][x]
            assert out[x] == reduce_word(inverse(u[root[x]]) + u[root[y]])
            words.append([-id_] + out[x])
    return j, words


def dependencies(n, words):
    live = set(range(1, n + 1))
    while True:
        after = {-w[0] for w in words if any(abs(x) in live for x in w[1:])}
        if after == live:
            return live
        live = after


def main():
    for n in range(1, 8):
        l = tuple(list(range(1, n)) + [0])
        z = [[j + 1] for j in range(n - 1)] + [list(range(1 - n, 0))]
        for r in permutations(range(n)):
            if below(r, l):
                y = project(l, r, z)
                assert all(
                    not reduce_word(
                        functools.reduce(operator.iadd, (y[x] for x in c), [])
                    )
                    for c in parts(r)
                )
                assert project(l, r, y) == y
    print("Cycle products and idempotence verified through size seven.")
    l = (1, 2, 0)
    f = (1, 2, 3, 0)
    g = (1, 3, 0, 2)
    checks = [
        ([l, l, l, inv(l)], [(0, 2, 1), (0, 2, 1), (1, 0, 2), (0, 2, 1)], (1, [])),
        (
            [f, f, f, g],
            [(0, 2, 1, 3), (1, 0, 3, 2), (2, 1, 0, 3), (1, 2, 0, 3)],
            (0, [2]),
        ),
        (
            [f, f, f, inv(f)],
            [(0, 3, 2, 1), (2, 1, 0, 3), (3, 2, 1, 0), (3, 2, 1, 0)],
            (0, [3]),
        ),
        ([f] * 4, [(0, 2, 3, 1), (0, 2, 3, 1), (1, 0, 3, 2), (1, 0, 3, 2)], (0, [])),
        (
            [f, f, f, g],
            [(0, 1, 3, 2), (1, 2, 0, 3), (0, 2, 1, 3), (1, 3, 2, 0)],
            (0, []),
        ),
    ]
    for ls, rs, expected in checks:
        assert compare(ls, rs) == expected
    n, rows = paths(*checks[-1][:2])
    assert rows == [[-5], [-6, 1], [-1, -3, -2], [-2], [-3, 4], [-4, -5]]
    assert not dependencies(n, rows)
    eliminate(rows, n)
    eliminate(fixed(*checks[-1][:2]), 4)
    print(
        "Original returns, both product lists, interval equations and tree paths agree."
    )
    print(
        "Tested a split hub, free rank, torsion of orders two and three, and acyclic elimination."
    )


if __name__ == "__main__":
    main()
