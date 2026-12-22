"""Bound both generator orders. Right actions, with a second five-slot lift."""

from itertools import islice, pairwise

from verify_cubic_commutator_padding import chain
from verify_positive_to_three import first, labels
from verify_positive_to_two import (
    cases,
    check,
    choose_intervals,
    conjugate,
    face,
    lift,
    many,
    realize,
)
from verify_residue_complements import cycles, inv, length


def second(p, t, b, s):
    d = len(p)
    e = tuple(range(d))
    g = conjugate(s, b)
    assert many((p, b)) == many((conjugate(t, p), g))
    P = inv(lift(d, (0, 1, 3, 4, 2), {2: inv(p)}))
    T = lift(d, (4, 3, 2, 1, 0), {2: t})
    B = lift(d, (1, 2, 0, 3, 4), {3: b})
    S = lift(d, (0, 4, 3, 2, 1), {2: s, 1: e})
    L = lift(
        d,
        (0, 1, 2, 3, 4),
        {
            0: many((inv(t), p, b)),
            1: many((p, inv(t), g)),
            3: p,
            4: many((p, b)),
        },
    )
    for a, h in ((P, p), (T, t)):
        for i in range(d):
            j = a[2 * d + i]
            while j // d != 2:
                j = a[j]
            assert j == 2 * d + h[i]
    return P, T, conjugate(L, B), conjugate(L, S)


def connected(p, t):
    queue = [0]
    seen = {0}
    for i in queue:
        for j in (p[i], t[i]):
            if j not in seen:
                seen.add(j)
                queue.append(j)
    assert len(seen) == len(p)


def bounded(p, t, b, s):
    n = len(p)
    d = n // 5
    k = n // 20
    z = many((p, b))
    c = conjugate(s, inv(b))
    assert d * 5 == n >= 25
    assert length(z) == length(p) + length(b) == n - 1
    assert face(p, t) == many((b, c))
    assert length(face(p, t)) == 2 * length(b)
    assert all(len(u) <= 3 for u in cycles(b))
    order = [4 * d]
    for _ in range(n - 1):
        order.append(z[order[-1]])
    assert [j // d for j in order] == [4, 3, 0, 1, 2] * d
    anchors = {
        l: [order[j * 20 + a] for j in range(k)]
        for l, a in enumerate((0, 3, 6, 10, 13), 1)
    }
    w = order[17]
    P = list(p) + [i * n + z[j] for i in range(1, 6) for j in range(n)]
    T = list(range(n, 6 * n)) + list(t)
    expected = (
        list(b)
        + list(range(n, 5 * n))
        + [5 * n + j for j in c]
        + list(range(6 * n, 6 * n + 5 * k))
    )
    zi = inv(z)
    for l, A in anchors.items():
        fresh = []
        for h in A:
            u = l * n + h
            v = u - n
            f = len(P)
            fresh.append(f)
            chain(P, l * n + zi[h], f)
            T.append(f)
            assert expected[u] == u and expected[v] == v
            expected[u], expected[v], expected[f] = v, f, u
        for j, f in enumerate(fresh):
            P[f] = l * n + A[j - 1]
    base = len(P)
    assert face(tuple(P), tuple(T)) == tuple(expected)
    assert len(cycles(P)) == len(cycles(T)) == len(cycles(p)) + 5 * k

    def circuit(level, bypasses):
        row = {j: h for i, h in bypasses for j in anchors[i]}
        points = []
        for j in order:
            h = row.get(j, level)
            if h == level:
                points.append(n * level + j)
                continue
            delta = 1 if level < h else -1
            points.extend(n * i + zi[j] for i in range(level + delta, h + delta, delta))
            points.append(n * h + j)
            points.extend(n * i + z[j] for i in range(h, level, -delta))
        assert len(set(points)) == len(points) == n + 6 * k
        assert all(expected[x] == x for x in points)
        for x, y in pairwise(points + [points[0]]):
            assert P[x] == y or T[x] == y or T[y] == x
        return points

    low = circuit(1, [(1, 2), (2, 3)])
    high = circuit(4, [(5, 3), (4, 2)])
    assert not set(low).intersection(high)
    H, V = set(), set()
    for a, l, path, ph in ((b, 1, low, 3), (c, 4, high, 2)):
        ends = set()
        for pair in cycles(a):
            if len(pair) != 2:
                continue
            assert all(j // d == ph for j in pair)
            u = n * l + pair[0]
            ends.add(u)
            V.add(u if l == 1 else u + n)
        if l == 1:
            num = len(ends)
        else:
            assert len(ends) == num
        if num % 2:
            ends.add(n * l + w)
        assert ends <= set(path)
        inside = False
        for x, y in pairwise(path + [path[0]]):
            inside ^= x in ends
            if inside:
                if P[x] == y:
                    H.add(x)
                else:
                    V.add(max(x, y))
        assert not inside
    if num % 2:
        V.update(i * n + w for i in (2, 3, 4))
    assert len(H) + len(V) <= 3 * n + 12 * k + 3
    deg = [0] * base
    for u in H:
        deg[u] += 1
        deg[P[u]] += 1
    for u in V:
        deg[u] += 1
        deg[u - n] += 1
    assert all(sum(1 + deg[i] for i in r) in (1, 3) for r in cycles(expected))

    prev = list(inv(P))
    for l in range(5, 0, -1):
        for u in range(l * n, (l + 1) * n):
            if u in H:
                assert P[u] == n * l + z[u % n]
                x = len(P)
                P.extend((x + 1, x))
                prev.extend((x + 1, x))
                chain(T, u, x)
                T.append(x + 1)
        for u in range(l * n, (l + 1) * n):
            if u in V:
                assert T[u - n] == u
                x = len(P)
                chain(P, prev[u], x)
                prev.extend((prev[u], x + 1))
                prev[u] = x
                P.append(x + 1)
                T.extend((x + 1, x))
    assert len(P) <= 14 * n and inv(P) == tuple(prev)
    connected(P, T)
    g = face(tuple(P), tuple(T))
    assert first(g, base) == tuple(expected)
    assert first(P, n) == p and first(T, n) == t
    assert all(len(r) in (1, 3) for r in cycles(g))
    assert length(g) == 2 * (len(cycles(P)) - 1)
    assert len(cycles(P)) == len(cycles(T))
    maxima = [max(map(len, cycles(a))) for a in (P, T)]
    assert maxima[0] <= 71 and maxima[1] <= 144

    # Every extra letter dies by a singleton or is a private leaf of one row.
    label = labels(P)
    private = {label[r[0]] for r in cycles(P) if len(r) == 1 and r[0] >= base}
    pinned = {label[r[0]] for r in cycles(T) if len(r) == 1 and r[0] >= 6 * n}
    assert len(private) == len(V) and len(pinned) == len(H) + 5 * k
    assert private.isdisjoint(pinned)
    old = labels(p)
    assert label[:n] == old
    words = {r[0]: [old[j] for j in r] for r in cycles(t)}
    for r in cycles(T):
        if r[0] < n:
            assert [label[j] for j in r if label[j] not in pinned] == words[r[0]]
        elif len(r) > 1:
            assert len(r) == 2 and sum(label[j] in private for j in r) == 1
    print("bounded", n, "to", len(P), "blocks", k, "ends", num, "maxima", maxima)


if __name__ == "__main__":
    for u, v in islice(cases(), 3):
        p, t, b, s = check(*realize(u, v, choose_intervals(u, v), True, return_action=True))
        bounded(*second(p, t, b, s))

    # Three-site input with one transposition in b. The two lifts preserve parity.
    a, f, h = (1, 0, 2), (0, 2, 1), (2, 1, 0)
    bounded(*second(*second(a, f, h, a)))
