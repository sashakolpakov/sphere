"""Check the third-permutation bijection using exact integer arithmetic."""

from collections import Counter
from itertools import combinations, permutations, product
from random import Random

from verify_two_hub_rotations import c, eye, inv, invert, mul, o, orbs, plane


def det(a):
    a = [list(row) for row in a]
    sign, last = 1, 1
    for j in range(len(a)):
        r = next((i for i in range(j, len(a)) if a[i][j]), None)
        if r is None:
            return 0
        if r != j:
            a[r], a[j] = a[j], a[r]
            sign = -sign
        for i in range(j + 1, len(a)):
            for k in range(j + 1, len(a)):
                v = a[j][j] * a[i][k] - a[i][j] * a[j][k]
                assert v % last == 0
                a[i][k] = v // last
        last = a[j][j]
    return sign * last


def tr(a):
    return [list(row) for row in zip(*a)]


def dot(x, y):
    return sum(i * j for i, j in zip(x, y))


def times(a, b):
    cols = tr(b)
    return [[dot(row, col) for col in cols] for row in a]


def plus(a, b, k=1):
    return [[u + k * v for u, v in zip(x, y)] for x, y in zip(a, b)]


def slots(P):
    return [[int(i in orb) for i in range(len(P))] for orb in orbs(P)[:-1]]


def graph(P, vec):
    return vec + [vec[i] for i in inv(P)]


def pairing(x, y):
    n = len(x) // 2
    return dot(x[:n], y[:n]) - dot(x[n:], y[n:])


def pair(a, b):
    return [[pairing(x, y) for y in b] for x in a]


def project(rows, bank=0):
    if not rows:
        return []
    n = len(rows[0]) // 2
    return tr(
        [[x[bank * n + i] - x[bank * n + n - 1] for i in range(n - 1)] for x in rows]
    )


def integral(A, B, C):
    n = len(A)
    return (
        all(o(p, C) == 1 and plane(p, C) for p in (A, B))
        and c(A) + c(B) + c(C) == n + 2
        and abs(det(slots(A) + slots(B) + slots(C) + [[1] * n])) == 1
    )


def basis(A, B):
    n = len(A)
    m = n - 1
    p = [tuple(range(n)), A, B]
    M, N, blocks = [], [], []
    for i in range(3):
        j, k = sorted({0, 1, 2} - {i})
        H = [graph(p[j], v) for v in slots(mul(inv(p[j]), p[k]))]
        L = [graph(p[i], v) for v in eye(n)]
        for S in combinations(L, len(H)):
            T = invert(pair(S, H))
            if T is not None:
                break
        assert T is not None
        Y = times(T, S)
        Y = plus(Y, times(pair(Y, N), M), -1) if M else Y
        M += H
        N += Y
        blocks += [i] * len(H)
    assert pair(M, N) == eye(m)
    assert pair(M, M) == pair(N, N) == [[0] * m for _ in range(m)]
    return M, N, blocks


def recover(columns, n):
    U = project(columns)
    ui = invert(U)
    assert ui is not None
    images = times(tr(ui), columns)
    ans = []
    for i, row in enumerate(images):
        first = [z - row[n - 1] for z in row[:n]]
        second = [z - row[n - 1] for z in row[n:]]
        assert first == eye(n)[i] and second in eye(n)
        ans.append(second.index(1))
    assert len(set(ans)) == n - 1
    return tuple(ans + list(set(range(n)) - set(ans)))


def scaled_inverse(U):
    m = len(U)
    return [
        [
            (-1) ** (i + j)
            * det([row[:i] + row[i + 1 :] for k, row in enumerate(U) if j != k])
            for j in range(m)
        ]
        for i in range(m)
    ]


def lookup(M, N, C):
    H = [graph(C, v) for v in eye(len(C))[:-1]]
    P = pair(M, H)
    assert abs(det(P)) == 1
    return times(pair(N, H), invert(P))


def check(A, B, all_perms, stats, rng):
    n = len(A)
    m = n - 1
    M, N, blocks = basis(A, B)
    U, V = project(M), project(N)
    u = det(U)
    assert 0 < u * u <= n * 3**m
    # g=nG and t=det(U)T, where G,T use the notation of the proof.
    g = times(
        times(tr(U), [[n * int(i == j) - 1 for j in range(m)] for i in range(m)]), U
    )
    assert n * det(g) == n**m * u * u
    t = times(scaled_inverse(U), V)
    assert times(g, plus(t, tr(t))) == [[n * u * z for z in row] for row in eye(m)]
    coords = [(i, j) for i, j in combinations(range(m), 2) if blocks[i] != blocks[j]]
    known = set()
    tests = set()
    for C in all_perms:
        if not integral(A, B, C):
            continue
        K = lookup(M, N, C)
        assert all(
            K[i][j] == -K[j][i] and (blocks[i] != blocks[j] or K[i][j] == 0)
            for i, j in product(range(m), repeat=2)
        )
        w = tuple(K[i][j] for i, j in coords)
        assert w not in known
        known.add(w)
        tests.add(w)
        H = plus(N, times(tr(K), M))
        assert recover(H, n) == C
        stats["integral"] += 1
    if n <= 4:
        tests.update(product(range(-2, 3), repeat=len(coords)))
    else:
        tests.update(tuple(rng.randrange(-4, 5) for _ in coords) for _ in range(12))
    for w in tests:
        K = [[0] * m for _ in range(m)]
        for (i, j), val in zip(coords, w):
            K[i][j], K[j][i] = val, -val
        value = det(plus(V, times(U, K)))
        assert value and value * det(V) > 0
        # Clear n*det(U) from I+2G(skew(T)+K).
        skew = plus(plus(t, tr(t), -1), K, 2 * u)
        scaled = plus(times(g, skew), eye(m), n * u)
        assert n * det(scaled) == (n * u) ** m * 2**m * abs(u * value)
        assert (abs(value) == 1) == (w in known)
        if abs(value) == 1:
            C = recover(plus(N, times(tr(K), M)), n)
            assert integral(A, B, C)
        stats["matrices"] += 1
    stats["pairs"] += 1


def main():
    stats = Counter()
    rng = Random(1717)
    for n in range(1, 6):
        all_perms = list(permutations(range(n)))
        types = set()
        for A in all_perms:
            shape = tuple(sorted(map(len, orbs(A))))
            if shape in types:
                continue
            types.add(shape)
            for B in all_perms:
                if o(A, B) == 1 and plane(A, B):
                    check(A, B, all_perms, stats, rng)
    print(dict(stats))


if __name__ == "__main__":
    main()
