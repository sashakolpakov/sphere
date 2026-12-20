"""Direct checks of variable signed words and the two degree bounds."""

from random import Random

from verify_neutral_letter_orders import build
from verify_positive_three_letter_return import cycles, inv, mul, orbits, perm
from verify_single_group_walks import single
from verify_three_occurrence_transfer import canonical, noncrossing


def advance(p, i, n):
    for _ in range(n):
        i = p[i]
    return i


def check(f, g, A, r, s):
    m = len(f)
    I = range(m)
    L = mul(f, g)
    assert L == tuple((i + 1) % m for i in I)
    F = tuple(advance(f, i, s[i] + 1) for i in I)
    G = tuple(advance(g, i, r[i] + 1) for i in I)
    B = mul(F, g, inv(A), inv(g), G)
    q0, q1 = mul(L, inv(A)), mul(B, inv(L))
    assert cycles(A) + cycles(q0) == cycles(B) + cycles(q1) == m + 1
    assert all(r[g[i]] == r[i] and s[f[i]] == s[i] for i in I)
    V = lambda i, t: (0, i, t)
    R = lambda i, t: (1, i, t)
    pages = {}
    links = {}

    def link(x, y):
        assert x != y and x not in links and y not in links
        links[x] = y
        links[y] = x

    for i in I:
        p = r[inv(L)[i]]
        pages[2 * i] = [
            [V(i, j) for j in range(p, 0, -1)] + [V(i, -j) for j in range(1, s[i] + 1)],
            [],
        ]
        pages[2 * i + 1] = [
            [R(i, j) for j in range(1 - s[i], 0)] + [R(i, j) for j in range(1, r[i])],
            [R(i, -s[i]), R(i, r[i])],
        ]
        for j in range(1, r[i]):
            link(R(i, j), V(L[i], j + 1))
        for j in range(2, s[i] + 1):
            link(V(i, -j), R(i, 1 - j))
        link(R(i, r[i]), R(q0[i], -s[q0[i]]))
        link(V(i, 1), V(q1[i], -1))
    for side in [0, 1]:
        noncrossing([t for v in pages.values() for t in v[side]], links)
    d = sum(r) + sum(s)
    rows = []
    occ = [{} for _ in I]
    for i in I:
        parts = [(advance(g, i, j), j) for j in range(1, r[i] + 1)]
        parts.extend((advance(inv(f), B[i], j), -j) for j in range(s[B[i]], 0, -1))
        row = []
        for h, (v, t) in enumerate(parts):
            assert t not in occ[v]
            occ[v][t] = len(occ[v])
            row.append((v + 1) if t > 0 else -v - 1)
            end = R(v, t) if t > 0 else V(f[v], t)
            w, j = parts[(h + 1) % len(parts)]
            assert links[end] == (V(f[w], j) if j > 0 else R(w, j))
        rows.append(row)
    if min(r + s) >= 2:
        orders = [[occ[i][t] for _, _, t in pages[2 * f[i]][0]] for i in I]
        tab = single(rows, orders)
        assert len(tab[0]) == 2 * d
        # One rooted port propagates the R,V names independently of q0,q1.
        pos = R(0, 1)
        for i in I:
            assert pos == R(i, 1)
            x = links[pos]
            assert x == V(L[i], 2)
            assert links[V(x[1], -2)] == R(L[i], -1)
            pos = R(L[i], 1)

    if F == G == tuple(I):
        for part in orbits(B, mul(L, A, inv(L))):
            x = [int(i in part) for i in I]
            y = [x[i] - x[f[i]] for i in I]
            for b in orbits(g):
                for i in b:
                    rhs = (r[i] + 1) // len(b) * sum(x[t] - x[L[t]] for t in b)
                    assert (
                        sum((1 if v > 0 else -1) * y[abs(v) - 1] for v in rows[i])
                        == rhs
                    )

    # Each move inserts a neutral pair at the same gap on both pages.
    gaps = [[] for _ in pages]
    for i in I:
        h = 2 * i + 1
        for j in range(r[i] + s[i]):
            source = 1 if j == r[i] + s[i] - 2 else 0
            back = not source
            gap = (h + back) % (2 * m)
            port = pages[h][source].pop(-1 if back else 0)
            other = links.pop(port)
            del links[other]
            w = (2, i, j)
            if back:
                gaps[gap].insert(0, w)
                pages[h][1 - source].append(port)
            else:
                gaps[gap].append(w)
                pages[h][1 - source].insert(0, port)
            link((*w, source), other)
            link((*w, 1 - source), port)
    extra = [len(z) for z in gaps] + [r[i] + s[i] for i in I]
    assert sum(extra) == 2 * d
    a, b = [], []
    slots = {}
    labels = []
    for h in pages:
        for w in gaps[h]:
            for p in (0, 1):
                slots[(*w, p)] = len(labels)
            labels.append(0)
        a.append([2 * m + inv(f)[h // 2]] if h % 2 == 0 else [])
        b.append([2 * m + h // 2] if h % 2 else [])
    for i in I:
        for y, z in zip(pages[2 * f[i]][0], pages[2 * i + 1][1], strict=True):
            assert y[2] == z[2]
            slots[y] = slots[z] = len(labels)
            labels.append(i + 1)
    pairs = []
    for p in (0, 1):
        order = [v for h in pages for v in [(*w, p) for w in gaps[h]] + pages[h][p]]
        noncrossing(order, links)
        pairs.append(
            [(slots[v], slots[links[v]]) for v in order if slots[v] < slots[links[v]]]
        )
    t, p, q, *_ = build(a, b, extra, *pairs)
    assert len(t) == 10 * m + 2 * d
    seen = set()
    got = []
    for i in range(2 * d):
        if i in seen:
            continue
        row = []
        v = i
        sign = 1
        while v not in seen:
            seen.add(v)
            if labels[v]:
                row.append(sign * labels[v])
            v = (q if sign > 0 else p)[v + 10 * m] - 10 * m
            sign = -sign
        assert v == i
        got.append(canonical(row))
    assert sorted(got) == sorted(map(canonical, rows))


def main():
    rng = Random(971)
    for m in [1, 2, 3, 5, 8, 13]:
        L = tuple((i + 1) % m for i in range(m))
        for _ in range(5):
            f = tuple(rng.sample(range(m), m))
            g = mul(inv(f), L)
            A = perm(m, tuple(rng.sample(range(m), 2))) if m > 1 else (0,)
            lengths = []
            for p in (g, f):
                z = [0] * m
                for part in orbits(p):
                    k = rng.randint(1, 3) * len(part)
                    for i in part:
                        z[i] = max(k, 2) - 1
                lengths.append(z)
            check(f, g, A, *lengths)
        f = mul(inv(L), inv(L))
        g = mul(inv(f), L)
        for A in [tuple(range(m)), L, perm(m, tuple(range(0, m, 2)))]:
            check(f, g, A, [2] * m, [3] * m)
        for j in [0, 1]:
            f = tuple((i + j) % m for i in range(m))
            g = mul(inv(f), L)
            check(
                f, g, inv(mul(tuple((-i) % m for i in range(m)), L)), [2] * m, [3] * m
            )
    print("Variable powers, both orders, turn words and cycle sums verified.")


if __name__ == "__main__":
    main()
