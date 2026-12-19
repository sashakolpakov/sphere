"""Direct Schreier checks for the closed packet construction."""

from itertools import pairwise
from math import gcd
from random import Random

from verify_five_directed_returns import parts, plane
from verify_individual_cycle_thinning import rotations, signed_test
from verify_two_stem_rotation_transfers import rank
from verify_uniform_eight_cycle import cycles, eliminate, inv, mul, transitive


def path_test(visits, tree):
    arcs = []
    for row in visits:
        walk = [tree[i - 1] for i in row]
        assert all(a[1] == b[0] for a, b in pairwise(walk))
        arcs.append((walk[0][0], walk[-1][1]) if walk else (0, 0))
    heights = {0: 0}
    todo = [0]
    d = 0
    for v in todo:
        for a, b in arcs:
            if v not in (a, b):
                continue
            w = a + b - v
            h = heights[v] + (1 if v == a else -1)
            if w in heights:
                d = gcd(d, h - heights[w])
            else:
                todo.append(w)
                heights[w] = h
    return len(heights) == len(visits), d


def canonical(row):
    k = row.index(min(row))
    return tuple(row[k:] + row[:k])


def decode(p, q, root):
    names = {}
    x = root
    for s in range(cycles(p)):
        y = x
        while y not in names:
            names[y] = s
            y = p[y]
        x = q[x]
    assert x == root and len(names) == len(p)
    words = [canonical([names[i] for i in c]) for c in parts(q)]
    (full,) = [word for word in words if len(word) == cycles(p)]
    assert tuple(range(cycles(p))) == full
    who = {i: w for c, w in zip(parts(q), words) for i in c}
    before = {w: set() for w in words}
    for i in range(len(p)):
        if who[p[i]] != full:
            before[who[p[i]]].add(who[i])
    order = []
    while before:
        ready = [w for w, r in before.items() if not r]
        if len(ready) != 1:
            break
        w = ready[0]
        order.append(w)
        del before[w]
        for r in before.values():
            r.discard(w)
    return set(words), order


def verify(packets, orders, expected, tree=None):
    n = len(packets) + 1
    start = list(range(n))
    assert len(orders) == n - 1 and orders[-1] == start
    prev = start
    for b, after in zip(packets, orders):
        assert 0 < len(b) < n and len(set(b)) == len(b)
        rest = [s for s in prev if s not in b]
        split = rotations([b, rest])
        for state in (prev, after):
            assert cycles(mul(split, inv(rotations([state])))) == n - 1
        prev = after
    rows = [start, *packets]
    visits = [[i for i, b in enumerate(rows) if i and s in b] for s in start]
    if tree is None:
        tree = [(i, i + 1) for i in range(n - 1)]
    connected, d = path_test(visits, tree)
    assert (connected and d == 1) == expected
    assert (rank(sum(1 << s for s in b) for b in rows) == n) == (
        connected and d % 2 == 1
    )
    if not expected:
        return
    eliminate([[s + 1 for s in b] for b in rows], n)
    eliminate([[-n] + v for v in visits], n)
    sites = [(i, s) for i, b in enumerate(rows) for s in b]
    index = {e: k for k, e in enumerate(sites)}
    m = len(sites)
    p = rotations([[index[i, s] for i in [0] + visits[s]] for s in start])
    q = rotations([[index[i, s] for s in b] for i, b in enumerate(rows)])
    for x, y in ((p, q), (q, p)):
        h = mul(inv(y), x, y)
        assert transitive(x, h) and plane(x, h)
        signed_test(x, y)
    rho = tuple(Random(m).sample(range(m), m))
    records, order = decode(mul(rho, p, inv(rho)), mul(rho, q, inv(rho)), rho[0])
    assert records == set(map(canonical, rows))
    if all(set(a) & set(b) for a, b in pairwise(rows)):
        assert order == list(map(canonical, rows))
    return m


def main():
    packets = [[0, 1, 2], [1, 2, 6, 3], [6, 3, 1], [5, 3, 1], [4, 5, 3, 1], [4, 5, 3]]
    orders = [
        [int(i) for i in v]
        for v in ("0126345", "0631245", "0245316", "0245316", "0453126", "0123456")
    ]
    assert verify(packets, orders, True) == 27
    for n in range(3, 14):
        verify(
            [[i, i + 1] for i in range(n - 1)], [list(range(n))] * (n - 1), bool(n % 2)
        )
    verify([[0], [1], [2]], [list(range(4))] * 3, True, [(0, i) for i in (1, 2, 3)])
    print(
        "Closed moves, directed paths, transposed signed returns and decoding checked."
    )


if __name__ == "__main__":
    main()
