"""Test dihedral compatibility, independent label dimensions and the deletion code."""

from math import gcd
from random import Random

from verify_perfect_cubic_clock import (
    combine,
    construct,
    cycles,
    flag_matchings,
    inverse,
    join,
    regina,
    replace,
)
from verify_three_moved_letters import orbit_labels


def rank(rows):
    leading = {}
    for r in rows:
        while r:
            p = r.bit_length()
            if p not in leading:
                leading[p] = r
                break
            r ^= leading[p]
    return len(leading)


def xor_all(words):
    total = 0
    for word in words:
        total ^= word
    return total


def forest(owner, edges):
    labels = list(owner)
    retained = set()
    for i, j in edges:
        a, b = labels[i], labels[j]
        if a != b:
            retained.add(i)
            labels = [a if c == b else c for c in labels]
    return retained


def test_deletion(m, w, b, t, q):
    n = len(m)
    edges = [(i, j) for i, j in enumerate(m) if i < j]
    corners = [0] * (2 * n)
    across = [0] * (2 * n)
    for i, j in enumerate(w):
        corners[2 * i + 1] = 2 * j
        corners[2 * j] = 2 * i + 1
        across[2 * i] = 2 * m[i]
        across[2 * i + 1] = 2 * m[i] + 1
    faces, count = orbit_labels(corners, across)
    assert count == t
    tree = forest(orbit_labels(w)[0], edges)
    deleted = forest(faces, [(2 * i, 2 * i + 1) for i, _ in edges if i not in tree])
    assert len(deleted) == t - b
    assert len(edges) - len(tree) - len(deleted) == q
    marks = {}
    for i in deleted:
        for u in (i, across[i]):
            marks[u // 2] = i
            across[u] = u + 1
            across[u + 1] = u
    owner, after = orbit_labels(corners, across)
    assert after == b
    visited = set()
    for start in range(2 * n):
        if start in visited:
            continue
        stack = []
        i = start
        while True:
            visited.update((i, across[i]))
            if i // 2 in marks:
                label = marks[i // 2]
                assert owner[i] == owner[label]
                if stack and stack[-1] == label:
                    stack.pop()
                else:
                    stack.append(label)
            i = corners[across[i]]
            if i == start:
                break
        assert not stack


def ternary_rank(columns):
    pivots = {}
    for col in columns:
        cur = {i: x % 3 for i, x in col.items() if x % 3}
        while cur:
            i = max(cur)
            if i not in pivots:
                pivots[i] = {j: x * cur[i] % 3 for j, x in cur.items()}
                break
            coeff = cur[i]
            for j, x in pivots[i].items():
                new = (cur.get(j, 0) - coeff * x) % 3
                if new:
                    cur[j] = new
                else:
                    cur.pop(j, None)
    return len(pivots)


def test_periods(m, y, w, e, passing):
    u, b = orbit_labels(m, w)
    j, t = orbit_labels(m, e)
    _, h = orbit_labels(m, y)
    signs = [0] * len(m)
    periods = []
    for c in cycles(combine(y, m)):
        if signs[c[0]]:
            continue
        for i in c:
            signs[i], signs[m[i]] = 1, -1
        incident = {j[i] for i in c}
        assert len(incident) == gcd(3, len(c))
        periods.append({s: 3 // len(incident) for s in incident})
    assert len(periods) == h
    h3 = sum(len(c) == 3 for c in periods)
    columns = []
    for i, mi in enumerate(m):
        if i < mi:
            col = {j[i]: signs[i]}
            target = j[w[i]]
            col[target] = col.get(target, 0) - signs[w[i]]
            columns.append(col)
    doubled_m = tuple(2 * m[i // 2] + 1 - i % 2 for i in range(2 * len(m)))
    doubled_w = tuple(2 * w[i // 2] + i % 2 for i in range(2 * len(m)))
    lifted, _ = orbit_labels(doubled_m, doubled_w)
    bipartite = {u[i] for i in range(len(m)) if lifted[2 * i] != lifted[2 * i + 1]}
    assert ternary_rank(columns) == t - len(bipartite)
    face_counts = [0] * b
    for c in cycles(w):
        face_counts[u[c[0]]] += 1
    parts = [
        u.count(i) // 2
        - face_counts[i]
        - len({j[a] for a, g in enumerate(u) if g == i})
        + 2
        for i in range(b)
    ]
    assert all(x >= int(i not in bipartite) for i, x in enumerate(parts))
    if passing:
        assert ternary_rank(columns + periods) == t
        assert len(bipartite) <= h3


def check(m, l, passing=False):
    n = len(l)
    k = n // 2
    assert len(cycles(l)) == 1
    z = combine(m, l)
    y = combine(l, m, inverse(l))
    w = combine(y, z)
    e = combine(w, m, inverse(w))
    assert e == combine(y, m, y, m, y)
    _, b = orbit_labels(m, w)
    v, h = orbit_labels(m, y)
    _, t = orbit_labels(m, e)
    assert t == sum(gcd(3, v.count(i) // 2) for i in range(h))
    q = k - len(cycles(w)) - t + 2 * b
    d = t - b - h + 1
    assert min(q, d) >= 0
    test_deletion(m, w, b, t, q)
    test_periods(m, y, w, e, passing)
    mu = [0] * n
    for i, j in enumerate(m):
        if i < j:
            mu[i] = mu[j] = 1 << (n + i)
    f = [1 << i for i in range(n)]
    wi = inverse(w)
    constraints = [f[i] ^ f[j] ^ mu[i] for i, j in enumerate(m) if i < j]
    constraints.extend(f[i] ^ f[j] ^ mu[wi[i]] for i, j in enumerate(e) if i < j)
    quotient = n + k - h - len(cycles(w)) + 1
    assert quotient - rank(constraints) == q + d
    extra = [xor_all(f[w[i]] ^ f[z[i]] for i in c) for c in cycles(z)]
    assert xor_all(extra) == 0
    if passing:
        assert len(cycles(z)) + len(cycles(w)) == k + 2
        assert rank(constraints + extra) == quotient
        assert b <= h and q + d <= len(extra) - 1
        print(f"Degree {n}: r={len(cycles(w)) - 1}, q={q}, d={d}, b={b}, h={h}.")


def main():
    rng = Random(638)
    for n in range(2, 58, 2):
        for _ in range(3):
            order = rng.sample(range(n), n)
            m = [0] * n
            for i, j in zip(order[::2], order[1::2]):
                m[i], m[j] = j, i
            check(tuple(m), tuple(range(1, n)) + (0,))
    for example in (regina.Example3.threeSphere(), regina.Example3.simplicialSphere()):
        rows = flag_matchings(example)
        rows = (tuple(range(len(rows[0]))), *rows)
        m, y, z, _, _ = construct(tuple(rows[i] for i in (3, 0, 2, 1)))
        check(*replace(*join(m, y, z)), passing=True)
    print(
        "Verified the compatibility rank, dihedral orbits and noncrossing reconstruction."
    )


if __name__ == "__main__":
    main()
