"""A strict chain of compatible balanced actions, products rightmost first."""

from itertools import combinations

from verify_wheel_six import cyc, inv, mul, perm, rank

A = perm(12, [(0, 1, 2, 3), (4, 5, 6), (7, 8, 9), (10, 11)])
B = perm(12, [(0, 6), (1, 7, 11, 5), (2, 9), (3, 4, 10, 8)])
C = perm(12, [(0, 4), (1, 9), (2, 10), (3, 11), (5, 8), (6, 7)])
SEAMS = ((1, 0, 4), (4, 9, 1))


def blocks(p):
    label = [0] * len(p)
    for j, orbit in enumerate(cyc(p)):
        for i in orbit:
            label[i] = j
    return tuple(label)


def copies(p, m):
    return tuple(12 * v + i for v in range(m) for i in p)


def chain(m, start):
    n = 12 * m
    join, cross = [], []
    for i in range(m - 1):
        r, j, _ = SEAMS[(i + start) % 2]
        join.append((12 * i + r, 12 * i + r + 12))
        cross.append((12 * i + j, 12 * i + j + 12))
    u, v = perm(n, join), perm(n, cross)
    return mul(copies(A, m), u), mul(copies(B, m), u), mul(v, copies(C, m), v)


def plane(a, b):
    parts = list(blocks(a))
    for i, j in enumerate(b):
        if parts[i] != parts[j]:
            parts = [parts[i] if k == parts[j] else k for k in parts]
    assert len(set(parts)) == 1
    assert len(cyc(a)) + len(cyc(b)) + len(cyc(mul(a, inv(b)))) == len(a) + 2


def check(m, start):
    a, b, c = chain(m, start)
    n = 12 * m
    assert len(cyc(a)) == len(cyc(b)) == 3 * m + 1
    for p, q in combinations([a, b, c], 2):
        plane(p, q)
    r, j, k = (n - 12 + i for i in SEAMS[(m - 1 + start) % 2])
    for p in (a, b):
        h = blocks(mul(p, c))
        assert h[c[r]] == h[j] != h[k]
    assert c[j] == k
    x, y = blocks(a), blocks(b)
    w = [(x[i], 3 * m + 1 + y[i]) for i in range(n)]
    assert all(w[i][s] != w[c[i]][s] for i in range(n) for s in (0, 1))
    edges = cyc(c)
    assert rank([w[i] + w[j] for i, j in edges]) == n // 2
    # Given d4=d9 within each copy, check all original equalities are restored.
    d = list(blocks(c))
    equality = [(i + 4, i + 9) for i in range(0, n, 12)]
    first = {}
    for i, pair in enumerate(w):
        equality.append((i, first.setdefault(pair, i)))
    for i, j in equality:
        l, r = d[i], d[j]
        d = [l if k == r else k for k in d]
    assert all(d[i] == d[j] for i, j in enumerate(copies(C, m)))
    if m > 2:
        return
    # Check strict sparsity on all proper nonempty subsets.
    rows = [[(w[i][s], w[j][s]) for i, j in edges] for s in (0, 1)]
    for size in range(1, len(edges)):
        value = min(
            sum(rank([side[i] for i in sub]) for side in rows)
            for sub in combinations(range(len(edges)), size)
        )
        assert value > size
        if m == 1:
            assert value == size + 1


def window():
    a, b, c = chain(3, 0)
    labels = [blocks(a), blocks(b)]
    edges = set(cyc(c))
    edges.remove((1, 9))
    edges.remove((24, 28))
    assert len(edges) == 16
    ordinary = {(2, 10), (3, 11), (5, 8), (6, 7)}
    left = ordinary
    right = {(i + 24, j + 24) for i, j in ordinary}
    single = {(4, 12)}

    def possibilities(start, seam):
        ports = [start + i for i in SEAMS[seam]]
        return [
            (s, i, j)
            for s in (0, 1)
            for i, j in combinations(ports, 2)
            if labels[s][i] != labels[s][j]
        ]

    def local(d, i, j):
        h = blocks((A, B)[d])
        return (d, min(h[i % 12], h[j % 12]), max(h[i % 12], h[j % 12]))

    def closure(l, r):
        parts = list(labels)

        def join(d, i, j):
            u, v = parts[d][i], parts[d][j]
            parts[d] = [u if k == v else k for k in parts[d]]

        join(*l)
        join(*r)
        pending = set(edges)
        while True:
            before = len(pending)
            for i, j in sorted(pending):
                for d in (0, 1):
                    if parts[d][i] == parts[d][j]:
                        join(1 - d, i, j)
                        pending.remove((i, j))
                        break
            if len(pending) == before:
                return edges - pending

    total = 0
    for l in possibilities(0, 1):
        for r in possibilities(24, 0):
            expect = set()
            if local(*l) in {(0, 1, 2), (1, 2, 3), (1, 1, 3)}:
                expect.update(left)
            if local(*l) == (0, 0, 1):
                expect.update(single)
            if local(*r) in {(1, 0, 1), (1, 1, 3)}:
                expect.update(right)
            assert closure(l, r) == expect
            total += 1
    assert total == 30
    print("All 30 window closures agree with the table.")


def main():
    window()
    assert len(set(zip(blocks(A), blocks(B), strict=True))) == 12
    for start in (0, 1):
        for m in (*range(1, 12), 23, 41):
            check(m, start)
    print("Both alternating seam orders passed, up to 41 copies.")


if __name__ == "__main__":
    main()
