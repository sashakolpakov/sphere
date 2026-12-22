"""Test both graphs and both eliminations without using a group simplifier."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_bank_exchange import cycles
from verify_binary_four_return_rank import rank
from verify_two_hub_rotations import c, inv, mul, o


def tree(p, e, f):
    rows = [list(w) for w in cycles(e)]
    ei = {i: j for j, w in enumerate(rows) for i in w}
    rows = [[inv(f)[i] for i in w] for w in rows]
    pn = {i: j for j, w in enumerate(cycles(p), len(rows)) for i in w}
    rows.extend(list(w) for w in cycles(p))
    pairs = [(pn[i], ei[f[i]]) for i in range(len(p))]
    root = next((i for i, w in enumerate(cycles(e)) if len(w) % 2), 0)
    parent = {root: None}
    order = [root]
    for v in order:
        for i in rows[v]:
            j, k = pairs[i]
            other = j + k - v
            if other not in parent:
                parent[other] = i
                order.append(other)
    assert len(order) == len(rows)
    off = sorted(set(p) - set(parent.values()))
    return [(v, rows[v], parent[v]) for v in reversed(order)], off


def binary(p, e, f, plan, off):
    n = len(p)
    d = {i: 1 << j for j, i in enumerate(off)}
    for _, row, i in plan:
        val = 0
        for j in row:
            if j != i:
                val ^= d[j]
        if i is None:
            assert val == 0
        else:
            d[i] = val
    # The two lists refer to distinct copies even for coincident edges.
    edges = [[] for _ in p]
    for g, b in [(p, tuple(range(n))), (e, inv(f))]:
        for row in cycles(g):
            for u in row[1:]:
                v = g[u]
                edges[u].append((v, d[b[u]]))
                edges[v].append((u, d[b[u]]))
    queue = [0]
    x = {0: 0}
    checks = []
    for i in queue:
        for j, v in edges[i]:
            if j not in x:
                queue.append(j)
                x[j] = x[i] ^ v
            checks.append(x[i] ^ x[j] ^ v)
    assert len(x) == n
    return len(off) - rank(checks)


def decode(p, e, f, plan, off, inputs):
    d = dict(zip(off, inputs[: len(off)], strict=True))
    x = {}
    ok = True
    anchors = iter(inputs[len(off) :])
    for v, row, i in plan:
        if i is not None:
            j = row.index(i)
            row = row[j + 1 :] + row[: j + 1]
        if v >= c(e):
            d[i] = inv(mul(*(d[j] for j in row[:-1]))) if len(row) > 1 else (0, 1, 2)
            continue
        start = f[row[0]]
        x[start] = next(anchors)
        for j in row[:-1]:
            u = f[j]
            x[e[u]] = mul(inv(x[u]), d[j])
        u = f[row[-1]]
        val = mul(x[u], x[e[u]])
        if i is None:
            ok &= d[row[-1]] == val
        else:
            d[i] = val
    for v, row, i in plan:
        if v >= c(e):
            ok &= all(mul(x[j], d[j]) == x[p[j]] for j in row if j != i)
    return ok, tuple(x[i] for i in range(len(p)))


def relabel(p, e, q, r):
    n = len(p)
    pi = mul(q, e, p, inv(e), inv(q))
    V = mul(inv(mul(q, r)), pi)
    B = mul(inv(q), pi, q)
    pairs = [(p, B), (B, mul(V, p, inv(V))), (V, V)]
    queue = [0]
    images = {0: e[0]}
    for i in queue:
        for a, b in pairs:
            j = a[i]
            if j not in images:
                images[j] = b[images[i]]
                queue.append(j)
    assert len(images) == n and tuple(images[i] for i in range(n)) == e
    assert n + o(V, pi) - c(V) - c(p) <= n + 1 - c(p) - c(e)


def test(p, e, q, rng, stats):
    n = len(p)
    f = mul(q, e)
    r = mul(e, p, inv(f), inv(e), inv(e))
    assert mul(e, e, q, e) == mul(inv(r), e, p)
    corank = n - rank(
        [(1 << i) ^ (1 << p[i]) ^ (1 << f[i]) ^ (1 << e[f[i]]) for i in range(n)]
    )
    components = o(p, e), o(mul(f, p, inv(f)), e)
    assert corank >= max(components)
    if components != (1, 1):
        return
    plan, off = tree(p, e, f)
    assert len(off) == n + 1 - c(p) - c(e)
    assert binary(p, e, f, plan, off) == corank - 1
    stats["reduced"] += 1
    if corank == 1 and n % 2:
        relabel(p, e, q, r)
        stats["decoded"] += 1
    if n > 4:
        return
    group = list(permutations(range(3)))

    def valid(x):
        return all(mul(x[i], x[f[i]], x[e[f[i]]]) == x[p[i]] for i in range(n))

    if n <= 3:
        raw = {x for x in product(group, repeat=n) if valid(x)}
        recovered = []
        for inp in product(group, repeat=c(e) + len(off)):
            ok, x = decode(p, e, f, plan, off, inp)
            if ok:
                recovered.append(x)
        assert raw == set(recovered) and len(raw) == len(recovered)
        if not off and sum(len(row) % 2 for row in cycles(e)) == 1:
            assert len(raw) == 4
            stats["tree group"] += 1
        stats["exact S3"] += 1
    else:
        for _ in range(3):
            ok, x = decode(p, e, f, plan, off, rng.choices(group, k=c(e) + len(off)))
            assert ok == valid(x)


def main():
    rng = Random(497)
    stats = Counter()
    for n in [1, 2, 3, 4, 5, 7, 9, 13]:
        if n <= 3:
            for p, e, q in product(permutations(range(n)), repeat=3):
                test(p, e, q, rng, stats)
        else:
            for _ in range(220):
                p, e, q = [tuple(rng.sample(range(n), n)) for j in range(3)]
                test(p, e, q, rng, stats)
    print(stats)


if __name__ == "__main__":
    main()
