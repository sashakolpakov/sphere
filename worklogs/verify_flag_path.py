"""Independent checks for the path reduction. Standard library only."""

from itertools import permutations, product
from random import Random


def mul(*p):
    q = p[-1]
    for a in reversed(p[:-1]):
        q = tuple(a[i] for i in q)
    return q


def inv(p):
    q = [None] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def count(p):
    return len(parts(p))


def parts(*perms):
    n = len(perms[0])
    v = list(range(n))
    for p in perms:
        for i, j in enumerate(p):
            x, y = v[i], v[j]
            if x != y:
                v = [x if t == y else t for t in v]
    return {frozenset(j for j in range(n) if v[j] == x) for x in set(v)}


def plane(x, y):
    return (
        len(parts(x, y)) == 1
        and count(x) + count(y) + count(mul(inv(x), y)) == len(x) + 2
    )


def centralizer(a):
    pairs = [(i, j) for i, j in enumerate(a) if i < j]
    for targets in permutations(pairs):
        for flip in product(range(2), repeat=len(pairs)):
            p = list(a)
            for (i, j), t, f in zip(pairs, targets, flip, strict=True):
                p[i], p[j] = t[f], t[1 - f]
            yield tuple(p)


def binary_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            if (bit := row.bit_length()) not in pivots:
                pivots[bit] = row
                break
            row ^= pivots[bit]
    return len(pivots)


def binary(A, B, H, R):
    n = len(A)
    rows = []
    for i in range(n):
        rows.append((1 << i) ^ (1 << H[i]) ^ (1 << (n + i)) ^ (1 << (n + R[i])))
        for shift, p in ((0, A), (n, B)):
            rows.append((1 << (shift + i)) | (1 << (shift + p[i])))
    return binary_rank(rows) == 2 * n


def check_s3(A, B, H, R, s, X, Y):
    n = len(A)
    G = list(permutations(range(3)))
    one = G[0]
    C = mul(R, inv(H))
    observed = set()
    for tail in product(G, repeat=n - 1):
        u = (one, *tail)
        T = [mul(inv(u[j]), u[i]) for i, j in enumerate(A)]
        L = [mul(inv(u[j]), u[i]) for i, j in enumerate(s)]
        O = mul(s, X, s)
        b = T
        a = [L[s[X[i]]] for i in range(n)]
        signed = tuple(b + a)
        assert signed not in observed
        observed.add(signed)
        for letters, p in [(a, B), (b, A)]:
            for i in range(n):
                assert letters[i] == inv(letters[p[i]])
                if p[i] == i:
                    assert letters[i] == one
        old = all(
            mul(L[s[X[i]]], inv(L[s[inv(O)[X[i]]]])) == mul(inv(T[i]), T[H[i]])
            for i in range(n)
        )
        new = all(mul(b[i], a[i]) == mul(b[H[i]], a[R[i]]) for i in range(n))
        assert old == new
        if not new:
            continue
        x, z = [None] * n, [None] * n
        x[0] = one
        while True:
            before = x.count(None) + z.count(None)
            for i in range(n):
                if x[i] is not None:
                    x[H[i]] = x[i]
                    z[i] = mul(x[i], b[i], a[i])
                if z[i] is not None:
                    z[R[i]] = z[i]
                    x[i] = mul(z[i], inv(a[i]), inv(b[i]))
            if before == x.count(None) + z.count(None):
                break
        assert before == 0
        y = [mul(x[i], b[i]) for i in range(n)]
        for i in range(n):
            assert x[H[i]] == x[i] and y[C[i]] == y[i] and z[R[i]] == z[i]
            assert a[i] == mul(inv(y[i]), z[i])
    assert len(observed) == 6 ** (n - 1)


def det(m):
    a = [row[:] for row in m]
    n = len(a)
    prev = 1
    sign = 1
    for i in range(n):
        j = next((j for j in range(i, n) if a[j][i]), None)
        if j is None:
            return 0
        if i != j:
            a[i], a[j] = a[j], a[i]
            sign = -sign
        q = a[i][i]
        for j in range(i + 1, n):
            for k in range(i + 1, n):
                v = a[j][k] * q - a[j][i] * a[i][k]
                assert not v % prev
                a[j][k] = v // prev
        prev = q
    return sign * prev


def matrices(A, B, H, R, s, X, O):
    n = len(A)
    e = tuple(range(n))
    rows = []
    for p, q in ((A, H), (B, R)):
        for i, j in enumerate(p):
            if i < j:
                v = [int(t == i) - int(t == j) for t in e]
                rows.append([v[t] - v[q[t]] for t in e])
    old = [[0] * n for _ in e]
    # (s-I)(I-O^-1)X+(A-I)(H-I)
    for sign, p in (
        (1, mul(s, X)),
        (-1, mul(s, inv(O), X)),
        (-1, X),
        (1, mul(inv(O), X)),
        (1, mul(A, H)),
        (-1, A),
        (-1, H),
        (1, e),
    ):
        for i, j in enumerate(p):
            old[j][i] += sign
    assert all(sum(row) == 0 for row in rows)
    d = abs(det([row[1:] for row in rows]))
    assert d == abs(det([row[1:] for row in old[1:]]))
    return d


def incidence(a, b):
    v = parts(b)
    return binary_rank(
        [sum((len(t & u) % 2) << i for i, u in enumerate(v)) for t in parts(a)]
    )


def general(A, B, K, H, R, C, F, J):
    n = len(A)
    d, p, u = len(parts(A, C)), len(parts(A, F)), len(parts(R, J))
    w = (n - 1) // 2 - count(C) + d
    g2 = n + 2 * u - 2 * count(R) - count(J)
    assert g2 >= 0 and g2 % 2 == 0
    assert u - 1 <= p - d <= w and count(J) == 2 * p - 1
    assert w + g2 // 2 + (p - d) - (u - 1) == count(H) - 1
    assert incidence(A, H) == count(H)
    assert incidence(B, R) == count(R)
    beta = count(K) - 1
    delta1 = (n - count(K)) // 2 + 1 - count(R)
    delta2 = (n - count(K)) // 2 + 1 - count(H)
    assert delta1 >= 0 and delta2 >= 0 and beta + delta1 + delta2 == count(C) - 1
    assert d <= delta1 + (count(K) + 1) // 2
    # The map on A,F components lands in the cycle space on A pairs.
    flow = []
    for group in parts(A, F):
        v = [(i in group) ^ (C[i] in group) for i in range(n)]
        assert all(v[i] == v[A[i]] and (A[i] != i or not v[i]) for i in range(n))
        assert all(sum(v[i] for i in part) % 2 == 0 for part in parts(C))
        flow.append(sum(int(v[i]) << i for i in range(n)))
    assert binary_rank(flow) == p - d


def check(A, B, D, E, K, N, nonabelian=False):
    n = len(A)
    r = (n - 1) // 2
    H, R = mul(D, K), mul(E, K)
    X, Y = mul(B, inv(R), B), mul(A, H, A)
    s = mul(X, B, inv(X))
    O = mul(s, X, s)
    U, V = mul(inv(H), A, H), mul(inv(R), B, R)
    assert mul(U, V) == mul(A, B)
    assert mul(A, s) == mul(U, B) == N
    assert mul(inv(X), inv(O), X) == R
    assert mul(s, inv(X), s, X) == mul(inv(Y), A, Y, A)
    assert plane(s, A) and plane(H, R) == plane(O, mul(X, Y))
    if not plane(H, R):
        return None
    if nonabelian:
        check_s3(A, B, H, R, s, X, Y)
    assert bool(matrices(A, B, H, R, s, X, O) % 2) == binary(A, B, H, R)
    if not binary(A, B, H, R):
        return False
    assert plane(X, inv(Y))
    assert len(parts(A, H)) == len(parts(B, R)) == 1
    C = mul(R, inv(H))
    F = mul(C, A, inv(C))
    J, M = mul(A, F), mul(F, B)
    assert mul(B, R, B) == mul(F, R, A)
    assert mul(M, R, inv(M)) == mul(R, J)
    assert len(parts(R, mul(F, R, A))) == 1
    assert mul(inv(Y), A, Y, A) == mul(K, K)
    general(A, B, K, H, R, C, F, J)
    p, d = len(parts(A, F)), len(parts(A, C))
    assert len(parts(A, C, B)) == 1
    assert len(parts(A, F, B)) <= 1 + p - d
    assert len(parts(M, J)) <= 1 + 2 * (p - d)
    assert 2 * (n - count(C)) - (n - count(J)) <= 4 * (count(H) - 1)
    if count(H) != 1:
        return True
    alpha = len(parts(A, C))
    assert alpha == count(C) - r
    assert parts(A, C) == parts(A, F)
    assert count(J) == 2 * alpha - 1
    assert plane(R, inv(J))
    return alpha, count(C)


def main():
    rng = Random(713)
    signs = {"S3": 0, "forests": 0, "mixed": 0, "several": 0}
    for n in (1, 3, 5, 7, 9, 13):
        B = tuple((-i) % n for i in range(n))
        N = tuple((i + 1) % n for i in range(n))
        for ell in range(n):
            A = tuple((ell - i) % n for i in range(n))
            t = (ell - 1) * ((n + 1) // 2) % n
            K = tuple((i + t) % n for i in range(n))
            if n <= 7:
                trials = product(centralizer(A), centralizer(B))
            else:
                pool = [list(centralizer(a)) for a in (A, B)]
                trials = [(tuple(range(n)), tuple(range(n)))] + [
                    (rng.choice(pool[0]), rng.choice(pool[1])) for _ in range(70)
                ]
            for D, E in trials:
                test_words = n <= 5 and rng.randrange(10) == 0
                result = check(A, B, D, E, K, N, test_words)
                if result is not None and test_words:
                    signs["S3"] += 1
                if result is True:
                    signs["several"] += 1
                if isinstance(result, tuple):
                    signs["forests"] += 1
                    if 1 < result[0] < (n + 1) // 2:
                        signs["mixed"] += 1
    print(signs)
    assert min(signs.values()) > 0


if __name__ == "__main__":
    main()
