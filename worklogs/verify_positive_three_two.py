"""Parallel child arrows, the simultaneous split, words and inverse."""

from collections import Counter
from itertools import combinations
from random import Random

from verify_residue_complements import cycles, prefix
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs, plane


def cubics(points, pin=True):
    if not points:
        yield ()
        return
    if pin:
        for rest in cubics(points[1:], False):
            yield ((points[0],), *rest)
    for x, y in combinations(points[1:], 2):
        left = [i for i in points[1:] if i not in (x, y)]
        for rest in cubics(left, pin):
            yield ((points[0], x, y), *rest)
            yield ((points[0], y, x), *rest)


def trees(u, v, rng):
    m = len(u)
    root = next(i for i in u if u[i] == i)
    neg = inv(v)
    # Before or after in the unreversed old order.
    edges = [
        (shore, names[i], names[u[i]])
        for shore, names in enumerate((tuple(range(m)), neg))
        for i in u
        if u[i] != i
    ]
    if m <= 4:
        for chosen in combinations(edges, m - 1):
            seen = {root}
            tree = []
            for _ in range(m - 1):
                for shore, s, t in chosen:
                    if (s in seen) != (t in seen):
                        if t in seen:
                            tree.append((s, t, shore, False))
                            seen.add(s)
                        else:
                            tree.append((t, s, shore, True))
                            seen.add(t)
                        break
            if len(seen) == m:
                yield tree
    else:
        seen = {root}
        tree = []
        while len(seen) < m:
            shore, s, t = rng.choice(
                [edge for edge in edges if (edge[1] in seen) != (edge[2] in seen)]
            )
            if t in seen:
                tree.append((s, t, shore, False))
                seen.add(s)
            else:
                tree.append((t, s, shore, True))
                seen.add(t)
        yield tree


def parallel(u, v, tree, rng, counts):
    m = len(u)
    k = (m - 1) // 3
    n = 4 * m - 3
    before = inv(u)
    insert = [[[] for _ in u] for _ in (0, 1)]
    fresh = []
    for j, (t, s, shore, prior) in enumerate(tree):
        a = m + 3 * j
        fresh.append((a, a + 1, a + 2))
        for end, pos in enumerate((t, v[t])):
            left = before[pos] if prior else pos
            right = u[left]
            attached = (s, v[s])[end] if shore == end else pos
            assert attached in (left, right)
            insert[end][left].append((prior, attached, a + end))
    gaps = []
    for i in range(m):
        lists = []
        for bank in insert:
            row = sorted(bank[i])
            assert len(row) <= 2
            assert [t[1] != i for t in row] == sorted(t[1] != i for t in row)
            lists.append(row)
        gap = []
        while any(lists):
            # Random merge respecting attachment and both separate orders.
            live = [r for r in lists if r]
            early = [r for r in live if r[0][1] == i]
            gap.append(rng.choice(early or live).pop(0))
        counts["longest gap"] = max(counts["longest gap"], len(gap))
        gaps.append(gap)
    blocks = []
    old = []
    for row in cycles(u):
        old.append(tuple(j for i in row for j in [i] + [x[2] for x in gaps[i]]))
        for i in row:
            blocks.append(
                tuple(
                    [i]
                    + [x[2] for x in gaps[i] if x[1] == i]
                    + [x[2] for x in gaps[before[i]] if x[1] == i and i != before[i]]
                )
            )
    U = cyc(n, *old)
    V = cyc(n, *cycles(v), *fresh)
    P = cyc(n, *blocks)
    Q = mul(inv(V), inv(P), V)
    W = mul(inv(V), U, V)
    assert o(U, W) == 1 and plane(U, W)
    assert sorted(map(len, cycles(U))) == [1] * (3 * k) + [2, 8] + [9] * (k - 1)
    assert prefix(P, U) and prefix(Q, inv(W))
    assert c(P) + c(Q) == n + 1 and c(mul(P, Q)) == 1
    return U, V, W, P, Q


def reduced(word):
    stack = []
    for j in word:
        if stack and stack[-1] == -j:
            stack.pop()
        else:
            stack.append(j)
    while stack and stack[0] == -stack[-1]:
        stack = stack[1:-1]
    w = tuple(stack)
    return min((w[i:] + w[:i] for i in range(len(w))), default=())


def expand(u, v, U, V, W, P, Q):
    check_path(U, V, P, Q)
    n = len(U)
    k = (n - 1) // 12
    size = 4 * n
    a, b, r, d = [tuple(range(i, size, 4)) for i in range(4)]
    E = cyc(size, *zip(d, mul(a, U)), *zip(r, mul(b, inv(W))))
    F = cyc(size, *zip(d, a), *zip(r, b))
    B = cyc(size, *zip(r, mul(a, V)), *zip(b, mul(d, V)))
    D = tuple(t for i in range(n) for t in (r[i], d[i], b[Q[i]], a[P[i]]))
    assert c(D) == 1
    A = mul(B, D)
    assert Counter(map(len, cycles(A))) == {1: 2, 2: n, 3: 8 * k}
    assert Counter(map(len, cycles(B))) == {2: 2 * n}
    h0, h1 = cyc(size, *zip(d, mul(a, U))), cyc(size, *zip(r, b))
    h = mul(h0, h1)
    for hj, J in ((h0, E), (h1, F)):
        pj = mul(inv(A), hj, A)
        assert mul(B, J, B) == J and mul(hj, D, pj, inv(D)) == J
        assert c(mul(pj, hj, D)) == 2 * n + 1 and c(mul(D, J)) == 2 * n + 1
    assert sorted(map(len, orbs(h, B))) == [4] * (3 * k) + [8, 32] + [36] * (k - 1)
    assert {frozenset(part) for part in orbs(mul(E, D), mul(F, E))} == (
        {frozenset((*a, *b))}
        | {frozenset(r[i] for i in row) for row in cycles(W)}
        | {frozenset(d[i] for i in row) for row in cycles(U)}
    )

    # Propagate signed labels using the h and B equations only.
    signed = {}
    for j, row in enumerate(cycles(U), 1):
        todo = [a[row[0]]]
        signed[todo[0]] = j
        for i in todo:
            for t, sign in ((h[i], 1), (B[i], -1)):
                if t not in signed:
                    signed[t] = sign * signed[i]
                    todo.append(t)
                assert signed[t] == sign * signed[i]
        for i in row:
            assert signed[d[i]] == signed[a[i]] == j
    assert len(signed) == size
    # Substitute the private letter solved from each fresh triangle.
    value = {}
    for row in cycles(V):
        for i in row:
            if i == U[i]:
                val = (-signed[a[V[V[i]]]], -signed[a[V[i]]])
                value[signed[a[i]]] = val
                value[-signed[a[i]]] = tuple(-x for x in reversed(val))
    new = Counter(
        reduced(t for j in row for t in value.get(signed[j], (signed[j],)))
        for row in cycles(A)
    )
    assert new.pop(()) == n + 6 * k
    old = [tuple(signed[a[i]] for i in row) for row in cycles(v)]
    assert len({signed[a[i]] for i in u}) == c(u)
    assert all(signed[a[i]] == signed[a[u[i]]] for i in u)
    target = Counter(reduced(w) for w in old)
    target.update(reduced(-t for t in reversed(w)) for w in old)
    assert new == target

    # Read back from the odd A sites in the support of h0, no extra marks.
    base = {i for row in cycles(A) if len(row) % 2 for i in row if h0[i] != i}
    assert base == set(a)
    uu = {i: h[D[h[D[i]]]] for i in base}
    vv = {i: A[i] for i in base}
    original = {i for i in base if all(uu[j] != j for j in (i, vv[i], vv[vv[i]]))}
    assert original == set(a[: len(u)])
    for i in u:
        j = uu[a[i]]
        while j not in original:
            j = uu[j]
        assert j == a[u[i]] and vv[a[i]] == a[v[i]]


def check_path(U, V, P, Q):
    n = len(U)
    N = 2 * n - 1
    j = next(i for i in V if V[i] == i)
    prime = {i: n + t for t, i in enumerate(x for x in range(n) if x != j)}
    ustar = cyc(
        N,
        *(
            tuple(x for i in row for x in ([i] if i == j else [i, prime[i]]))
            for row in cycles(U)
        ),
    )
    vstar = cyc(
        N,
        *cycles(V),
        *(tuple(prime[i] for i in row) for row in cycles(V) if len(row) > 1),
    )
    wstar = mul(inv(vstar), ustar, vstar)
    p = cyc(N, *((prime[i], P[i]) for i in prime))
    q = mul(inv(vstar), p, vstar)
    assert q == cyc(N, *((prime[i], inv(Q)[i]) for i in prime))
    assert prefix(p, ustar) and prefix(q, inv(wstar))
    assert plane(ustar, wstar) and o(ustar, wstar) == 1
    path = [P[j]]
    while len(path) < N:
        path.append((q if len(path) % 2 else p)[path[-1]])
    assert len(set(path)) == N and path[-1] == inv(Q)[j]
    assert set(path[::2]) == set(U)
    pos = inv(tuple(path))
    a = [pos[vstar[i]] // 2 for i in path[::2]]
    b = [pos[vstar[i]] // 2 for i in path[1::2]] + [n - 1]
    assert a == [(i + 1) % n for i in b]
    assert all(Counter(map(len, cycles(h))) == {1: 1, 3: (n - 1) // 3} for h in (a, b))
    assert all(ustar[i] == U[i] if i == j else ustar[ustar[i]] == U[i] for i in U)
    z = {i: j + 1 for j, row in enumerate(cycles(ustar)) for i in row}
    actual = Counter(reduced(z[i] for i in row) for row in cycles(vstar))
    expected = Counter(
        reduced(z[i] for i in row) for row in cycles(V) for _ in range(min(len(row), 2))
    )
    assert actual == expected


def main():
    rng = Random(101)
    counts = Counter()
    for k in (1, 2, 3):
        m = 3 * k + 1
        u = cyc(m, *(tuple(range(i, i + 3)) for i in range(0, m - 1, 3)))
        for parts in cubics(list(range(m))):
            v = cyc(m, *parts)
            w = mul(inv(v), u, v)
            if o(u, w) != 1 or not plane(u, w):
                continue
            counts["inputs"] += 1
            for tree in trees(u, v, rng):
                expand(u, v, *parallel(u, v, tree, rng, counts))
                counts["outputs"] += 1
    print("Perfect second bank and first cycles through three", counts)


if __name__ == "__main__":
    main()
