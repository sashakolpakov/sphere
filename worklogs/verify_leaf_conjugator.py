"""Test recovery of the missing pair assignment from restricted returns."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_bank_exchange import bank_rows, cycles, labels, matchings
from verify_binary_four_return_rank import rank
from verify_two_hub_rotations import c, inv, mul, o, plane


def test(p, e, u, stats):
    n = len(p)
    m = n // 2
    f = mul(inv(u), e, u)
    w = mul(inv(p), f)
    v = mul(w, inv(u))
    if c(w) != m + 1 or not plane(u, w) or o(u, w) != o(u, mul(e, v, e)):
        return
    core = {x for x in range(n) if w[x] != x}
    assert core
    J = {}
    for x in core:
        y = u[x]
        while y not in core:
            y = u[y]
        J[x] = y
    masks = [
        sum(1 << x for x in row) for a in bank_rows(p, e, u, v) for row in cycles(a)
    ]
    beta = 2 * n - rank(masks)
    inputs = {i: f[i] for i in core if f[i] not in core or i < f[i]}
    assert len(inputs) == m
    out = {(u[i], u[j]) for i, j in inputs.items()}
    assert {frozenset(pair) for pair in out} == {frozenset(pair) for pair in cycles(e)}
    known, B, a, root_square = recover(core, inputs, J, out)
    for i, (s, t) in known.items():
        assert (s, t) == (u[i], u[inputs[i]])
    order = sorted(set(inputs) - set(known))
    actual = {x: (u[x], u[inputs[x]]) for x in order}
    assert set(actual.values()) == B
    root = {x: a[actual[x]] for x in order}
    assert {x: root[root[x]] for x in order} == root_square
    h = c(tuple(order.index(root[x]) for x in order))
    assert h <= beta
    stat = labels(w)
    rows = [
        (1 << stat[i]) ^ (1 << stat[j]) ^ (1 << stat[u[i]]) ^ (1 << stat[u[j]])
        for i, j in inputs.items()
    ]
    leaves = sum(1 << stat[i] for i in range(n) if i not in core)
    free = leaves.bit_count() - rank([r & leaves for r in rows])
    right = sum(1 for orb in cycles(u) if core.isdisjoint(orb))
    assert h == free - right
    stats["checked"] += 1
    stats["nonempty square"] += int(bool(root))
    stats["all right cycles"] += right
    stats["even square-root cycle"] += int(
        h < c(tuple(order.index(root_square[x]) for x in order))
    )


def recover(core, inputs, J, out):
    ends = {x: x for x in core}
    from_end = {t: i for i, t in J.items()}
    known = {}
    todo = out.copy()
    parent = {v: k for k, v in inputs.items()}
    while True:
        ready = [(x, y) for x, y in todo if x in ends and y in ends]
        if not ready:
            break
        for x, y in ready:
            i = from_end[ends[x]]
            assert i not in known
            known[i] = (x, y)
            todo.remove((x, y))
            if inputs[i] not in core:
                ends[inputs[i]] = ends[y]
    B = set()
    for x, y in todo:
        assert (x in ends) != (y in ends)
        if x in ends:
            known[from_end[ends[x]]] = (x, y)
        else:
            B.add((x, y))
    a = {}
    for x, y in B:
        i = parent[x]
        while i in known:
            i = parent[known[i][1]]
        a[x, y] = i
    assert set(a.values()) == inputs.keys() - known.keys()
    Yinv = {ends[y]: (x, y) for x, y in B}
    assert len(Yinv) == len(B)
    square = {i: a[Yinv[J[i]]] for i in a.values()}
    return known, B, a, square


def main():
    stats = Counter()
    rng = Random(2508)
    for m in (2, 3, 4, 5):
        n = 2 * m
        p = tuple(range(1, n)) + (0,)
        for e in matchings(n):
            if c(mul(e, p)) != m + 1:
                continue
            sample = (
                permutations(range(n))
                if m <= 3
                else (tuple(rng.sample(range(n), n)) for _ in range(250))
            )
            for u in sample:
                test(p, e, u, stats)
    assert all(stats.values())
    print(stats)


if __name__ == "__main__":
    main()
