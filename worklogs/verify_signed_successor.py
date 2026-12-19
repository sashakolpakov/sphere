"""Verify the two interlacement ranks and the inverse identity on full cubic clocks."""

from random import Random

from verify_three_moved_letters import cycles, inverse, mul


def tr(a):
    return [list(r) for r in zip(*a)]


def add(a, b, t=1):
    return [[v + t * w for v, w in zip(r, s)] for r, s in zip(a, b)]


def matmul(a, b):
    return [[sum(x * y for x, y in zip(r, c)) for c in tr(b)] for r in a]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def reduce_matrix(a, p):
    n = len(a)
    b = [row + e for row, e in zip(a, identity(n))]
    k = 0
    for j in range(n):
        pivot = next((i for i in range(k, n) if b[i][j] % p), None)
        if pivot is None:
            continue
        b[k], b[pivot] = b[pivot], b[k]
        v = pow(b[k][j], -1, p)
        b[k] = [x * v % p for x in b[k]]
        for i in range(n):
            if i != k and b[i][j] % p:
                b[i] = [(x - b[i][j] * y) % p for x, y in zip(b[i], b[k])]
        k += 1
    return k, [row[n:] for row in b] if k == n else None


def interlace(n, pairs):
    def inside(i, a, b):
        return int(0 < (i - a) % n < (b - a) % n)

    return [[inside(c, a, b) - inside(d, a, b) for c, d in pairs] for a, b in pairs]


def check_basis(j, skew, rank, p):
    indices = []
    while len(indices) < rank:
        for u in range(len(j)):
            for v in range(u):
                trial = indices + [v, u]
                block = [[j[i][w] for w in trial] for i in trial]
                _, inv = reduce_matrix(block, p)
                if inv is not None:
                    break
            else:
                continue
            break
        else:
            raise AssertionError("no principal extension")
        indices = trial
    if rank == 0:
        return
    v = matmul([[row[u] for u in indices] for row in j], inv)
    assert all(entry % p in {0, 1, p - 1} for row in v + inv for entry in row)
    diff = add(matmul(matmul(tr(v), skew), v), inv, -1)
    assert all(x % p == 0 for row in diff for x in row)


def check(m):
    n = len(m)
    pairs = [(i, j) for i, j in enumerate(m) if i < j]
    k = len(pairs)
    orient = {v: (a, s) for a, (i, j) in enumerate(pairs) for v, s in ((i, 1), (j, -1))}
    h = identity(k)
    for i, (a, s) in orient.items():
        u = (i + 1) % n
        if u in orient:
            b, t = orient[u]
            h[a][b] += s * t
    j = interlace(n, pairs)
    doubled = [(2 * a, 2 * b) for a, b in pairs] + [
        ((2 * a + 3) % (2 * n), (2 * b + 3) % (2 * n)) for a, b in pairs
    ]
    both = interlace(2 * n, doubled)
    assert [row[k:] for row in both[:k]] == add(j, tr(h))
    assert [row[k:] for row in both[k:]] == j
    l = tuple(range(1, n)) + (0,)
    z = mul(m, l)
    y = mul(l, mul(m, inverse(l)))
    w = mul(y, z)
    equality = len(cycles(z)) + len(cycles(w)) == k + 2
    for p in (2, 3, 101):
        rank = reduce_matrix(j, p)[0]
        total = reduce_matrix(both, p)[0]
        assert rank == k + 1 - len(cycles(z))
        assert total == 2 * k + 1 - len(cycles(w))
        _, u = reduce_matrix(h, p)
        if u is None:
            continue
        skew = add(u, tr(u), -1)
        defect = add(j, matmul(matmul(j, skew), j), -1)
        assert reduce_matrix(defect, p)[0] == total + rank - 2 * k
        assert equality == all(x % p == 0 for row in defect for x in row)
        if equality:
            check_basis(j, skew, rank, p)
            if n == 2 * k and p == 2:
                assert sum(len(c) % 2 for c in cycles(z)) >= 2


def main():
    rng = Random(318)
    for k in range(1, 11):
        for extra in range(4):
            n = 2 * k + extra
            for _ in range(5):
                sites = rng.sample(range(n), 2 * k)
                m = list(range(n))
                for i, j in zip(sites[::2], sites[1::2]):
                    m[i], m[j] = j, i
                check(tuple(m))
    print(
        "Verified the signed cross block and the exact rank defect over three fields."
    )


if __name__ == "__main__":
    main()
