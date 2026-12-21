"""Test integral cycle bases and run differences in two-block free mother actions."""

from itertools import pairwise
from random import Random

from verify_all_commuting_registers import invariants
from verify_binary_runs import runq
from verify_cross_cycle_label_exchanges import smith
from verify_residue_complements import cycles, inv, mul
from verify_three_forests import det


def basis(d, x):
    m = len(d)
    h = mul(x, d, x, inv(d), inv(d))
    hc = cycles(h)
    xc = cycles(x)
    if len(hc) + len(xc) != m + 1:
        return False
    a = [[int(i in c) + int(d[i] in c) - int(x[i] in c) for c in hc] for i in range(m)]
    for cycle in xc:
        for j in range(len(hc)):
            assert sum(a[i][j] - a[d[i]][j] for i in cycle) == 0
    if smith(a) != [1] * len(hc):
        return False
    # Project off a spanning tree of the incidence equations.
    parent = {i: c[0] for c in xc for i in c}
    cotree = []
    for i in range(m):
        s, t = parent[inv(d)[i]], parent[i]
        if s == t:
            cotree.append(a[i])
        else:
            parent = {k: (s if v == t else v) for k, v in parent.items()}
    assert len(cotree) == len(hc) and abs(det(cotree)) == 1
    return True


def directions(runs, x, stats):
    """Verify all universal differences by membership in the relation lattice."""
    n = len(x)
    cs = cycles(x)
    u = {i: n + j for j, c in enumerate(cs) for i in c}
    m = n + len(cs)

    def row(*positive, negative=()):
        return [positive.count(j) - negative.count(j) for j in range(m)]

    rel = [row(*c) for c in cs]
    edges = []
    for run in runs:
        for k, i in enumerate(run):
            rel.append(row(*run[max(0, k - 1) : k + 2], negative=(u[i],)))
        for p, i in pairwise(run):
            edges.append((p, i, row(u[i], negative=(p,))))
    edges.extend((i, x[i], row(x[i])) for i in x)
    angle = {0: [0] * m}
    while len(angle) < n:
        old = len(angle)
        for i, j, v in edges:
            if i in angle and j not in angle:
                angle[j] = [a + b for a, b in zip(angle[i], v, strict=True)]
            if j in angle and i not in angle:
                angle[i] = [a - b for a, b in zip(angle[j], v, strict=True)]
        assert len(angle) > old
    residual = [
        [b - a - c for a, b, c in zip(angle[i], angle[j], v, strict=True)]
        for i, j, v in edges
    ]
    diag = smith(rel)
    assert smith(rel + residual) == diag
    if len(cs) > 1 and diag != [1] * m:
        stats.add("several")
    if len(cs) == 1:
        marks = {i for r in runs for i in r[(0 if len(r) % 3 else 1) :: 3]}
        if len(marks) <= 1:
            return
        stats.add("one")
        for r in runs:
            for i, j in pairwise(r):
                k = i
                ct = int(k in marks)
                while k != j:
                    k = x[k]
                    ct += int(k in marks)
                assert ct == 1


def check(runs, x, stats):
    p, h, o, rows, _ = runq(runs, x)
    n = len(x)
    if o != 1 or len(cycles(p)) != 1 or h != n - len(runs) - len(cycles(x)) + 1:
        return
    if invariants(n, rows) != (0, []):
        return
    q = inv(p)
    order = []
    u = 0
    for _ in runs:
        order += runs[u] + [n + u]
        u = q[u]
    d = tuple(order[(order.index(i) + 1) % len(order)] for i in range(len(order)))
    assert basis(d, x + tuple(range(n, len(order))))
    directions(runs, x, stats)


def main():
    stats = set()
    rng = Random(202634)
    for n in range(2, 14):
        for _ in range(120):
            x = tuple(rng.sample(range(n), n))
            cuts = [0] + sorted(rng.sample(range(1, n), rng.randrange(n))) + [n]
            runs = [list(range(i, j)) for i, j in pairwise(cuts)]
            check(runs, x, stats)
    for k in range(3, 24, 2):
        n = 3 * k
        runs = [list(range(i, i + 3)) for i in range(0, n, 3)]
        check(runs, tuple(range(1, n)) + (0,), stats)
    assert stats == {"one", "several"}
    print("Verified integral errors, universal congruences and closed mark intervals.")


if __name__ == "__main__":
    main()
