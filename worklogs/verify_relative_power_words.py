"""Relative first returns and the determinant factors for two words."""

from random import Random

from verify_fifth_order_orbits import det
from verify_positive_three_letter_return import cycles, inv, mul, orbits, perm


def path(p, i, length, offset=0):
    step = p if length > 0 else inv(p)
    word = []
    for _ in range(abs(length)):
        j = step[i]
        word.append(offset + i + 1 if length > 0 else -offset - j - 1)
        i = j
    return i, word


def power(p, a):
    return tuple(path(p, i, a[i])[0] for i in range(len(p)))


def exponents(word, n):
    row = [0] * n
    for v in word:
        row[abs(v) - 1] += 1 if v > 0 else -1
    return row


def tree(h, k):
    parts = list(orbits(h)) + list(orbits(k))
    roots = list(range(len(parts)))
    keep = []
    for i in range(len(h)):
        a, b = [roots[j] for j, t in enumerate(parts) if i in t]
        if a != b:
            keep.append(i)
            roots = [a if t == b else t for t in roots]
    assert len(keep) == len(parts) - 1
    return keep


def check(h, k, s, r):
    n = len(h)
    I = range(n)
    X, Y = power(h, s), power(h, [1 - j for j in s])
    Z, W = power(k, r), power(k, [1 - j for j in r])
    B, N = mul(Z, X), mul(Y, W)
    L = mul(N, B)
    if len(list(orbits(B, N))) != 1 or cycles(L) + cycles(B) + cycles(N) != n + 2:
        return False
    g = mul(inv(X), k, X)
    assert L == mul(h, g)
    assert mul(X, power(g, [r[X[i]] for i in I])) == B
    U, V = list(orbits(X, Z)), list(orbits(Y, W))
    columns = [(part, a[part[0]]) for p, a in [(h, s), (k, r)] for part in orbits(p)]
    q = len(columns)
    assert sum(map(cycles, (X, Y, Z, W))) <= n - 2 + cycles(L) + 2 * (len(U) + len(V))

    D = []
    for i in I:
        j, w = path(h, i, s[i])
        end, v = path(k, j, r[j], n)
        assert end == B[i]
        D.append(exponents(w + v, 2 * n))
    for i in I:
        j, w = path(k, i, 1 - r[i], n)
        end, v = path(h, j, 1 - s[j])
        assert end == N[i]
        D.append(exponents(w + v, 2 * n))

    M = []
    for groups, offset in [(U, 0), (V, n)]:
        for group in groups:
            z = []
            agg = [sum(D[offset + i][j] for i in group) for j in range(2 * n)]
            for j, (t, a) in enumerate(columns):
                mult = (a if offset == 0 else 1 - a) * len(set(t) & set(group))
                val, rest = divmod(mult, len(t))
                assert not rest
                assert all(agg[i + n * (j >= cycles(h))] == val for i in t)
                z.append(val)
            M.append(z)

    # Formal free reductions after the original cycle products are killed.
    # p_i has index i+1 and d_i has index i+n+1, t_i=d_i^-1 p_i.
    pinned = set(tree(h, k))
    reduced = []
    for groups, P in [(U, B), (V, N)]:
        for part in groups:
            first = True
            for cycle in orbits(P):
                if cycle[0] not in part:
                    continue
                seq = []
                for i in cycle:
                    j = P[i]
                    if groups is U:
                        a, b = X[i], j
                        original = [
                            -i - 1,
                            X[i] + 1,
                            -X[i] - 1,
                            n + X[i] + 1,
                            -n - j - 1,
                            j + 1,
                        ]
                    else:
                        a, b = i, W[i]
                        original = [
                            -i - 1,
                            n + i + 1,
                            -n - W[i] - 1,
                            W[i] + 1,
                            -W[i] - 1,
                            j + 1,
                        ]
                    assert free([i + 1] + original + [-j - 1]) == free(
                        [n + a + 1, -n - b - 1]
                    )
                    seq.extend([a + 1, -b - 1])
                if not first:
                    row = exponents(seq, n)
                    reduced.append([row[i] for i in I if i not in pinned])
                first = False
    for cycle in list(orbits(L))[1:]:
        seq = []
        for i in cycle:
            assert W[B[i]] == k[X[i]]
            seq.extend([X[i] + 1, -k[X[i]] - 1])
        row = exponents(seq, n)
        reduced.append([row[i] for i in I if i not in pinned])
    if len(M) > q:
        assert det(D) == 0
    if len(M) == q:
        assert abs(det(D)) == abs(det(M) * det(reduced))
        return True
    return False


def free(w):
    stack = []
    for z in w:
        if stack and stack[-1] == -z:
            stack.pop()
        else:
            stack.append(z)
    return stack


def main():
    rng = Random(431)
    balanced = 0
    for m in range(1, 12):
        h = tuple((i + 1) % m for i in range(m))
        ident = tuple(range(m))
        for a in [1, 2, 3]:
            balanced += check(ident, h, [a] * m, [1] * m)
            balanced += check(h, ident, [1] * m, [a] * m)
        if m % 2:
            balanced += check(h, h, [(m + 1) // 2] * m, [(m - 1) // 2 or 1] * m)
        for _ in range(65):
            p = tuple(rng.sample(h, m))
            q = tuple(rng.sample(h, m))
            s, r = [0] * m, [0] * m
            for tab, sizes in [(p, s), (q, r)]:
                for part in orbits(tab):
                    a = rng.randint(1, len(part) + 2)
                    for i in part:
                        sizes[i] = a
            balanced += check(p, q, s, r)
    assert balanced >= 10
    h = perm(5, (0, 1, 2))
    k = perm(5, (0, 3), (1, 4))
    assert mul(k, k, h, h, h) == tuple(range(5))
    assert cycles(mul(k, h, h)) == 1
    assert mul(h, k) != mul(k, h)
    print(
        "Relative words, projected cycle sums, determinants and the five-name quotient verified."
    )


if __name__ == "__main__":
    main()
