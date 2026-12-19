"""One Schreier order, interval words and a simultaneous two-colouring."""

from fractions import Fraction
from itertools import product
from random import Random

from verify_interval_crossing_components import rank
from verify_modular_interval_words import free
from verify_uniform_eight_cycle import cycles, mul, perm


def matmul(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def echelon(a):
    m = len(a)
    b = [
        [Fraction(x) for x in row] + [Fraction(i == j) for j in range(m)]
        for i, row in enumerate(a)
    ]
    r = 0
    for i in range(m):
        k = next((j for j in range(r, m) if b[j][i]), None)
        if k is None:
            continue
        b[r], b[k] = b[k], b[r]
        b[r] = [x / b[r][i] for x in b[r]]
        for j in range(m):
            if j != r and b[j][i]:
                b[j] = [x - b[j][i] * y for x, y in zip(b[j], b[r])]
        r += 1
    return r, [row[m:] for row in b]


def binary(x):
    assert x.denominator % 2
    return x.numerator % 2


def rank2(a):
    return rank([sum(binary(x) << i for i, x in enumerate(row)) for row in a])


def pairings(n, rng):
    p = rng.sample(range(2 * n), 2 * n)
    return [tuple(sorted(p[2 * i : 2 * i + 2])) for i in range(n)]


def block(a, I):
    return [[a[i][j] for j in I] for i in I]


def check(x, y, rng):
    m = len(x)
    n = 2 * m
    b = perm(n, list(range(n)))
    Y = perm(n, *y)
    t = [(2 * i, 2 * j) for i, j in x] + [(2 * i + 1, 2 * j + 1) for i, j in y]
    t = [(v, u) if rng.randrange(2) else (u, v) for u, v in t]

    def gap(i, j, k):
        return 0 < (k - i) % (2 * n) < (j - i) % (2 * n)

    a = [[int(gap(i, j, k)) - int(gap(i, j, l)) for k, l in t] for i, j in t]
    L = [row[:m] for row in a[:m]]
    M = [row[m:] for row in a[:m]]
    N = [row[m:] for row in a[m:]]
    assert all(a[i][j] == -a[j][i] for i in range(n) for j in range(n))
    letters = [None] * n
    for k, (i, j) in enumerate(t[m:], 1):
        letters[i // 2], letters[j // 2] = k, -k
    for v, (i, j) in enumerate(t[:m]):
        interval = [letters[(i // 2 + k) % n] for k in range(((j - i) % (2 * n)) // 2)]
        assert M[v] == [interval.count(k) - interval.count(-k) for k in range(1, m + 1)]
    # Formal X potentials. The signed W and all intervals telescope.
    z = {i: k for k, pair in enumerate(x, 1) for i in pair}
    diff = [[z[i], -z[b[i]]] for i in range(n)]
    assert not free([v for row in diff for v in row])
    assert all(not free([v for row in diff[i:j] for v in row]) for i, j in x)
    if rank2(M) < m:
        return False
    r, U = echelon(M)
    assert r == m
    H = matmul(matmul(list(zip(*U)), N), U)
    passed = False
    for colours in product(range(2), repeat=m):
        parts = [[i for i, c in enumerate(colours) if c == v] for v in (0, 1)]
        switches = [perm(n, *(x[i] for i in I)) for I in parts]
        first, second = (
            [cycles(mul(s, b)) for s in switches],
            [cycles(mul(s, b, Y)) for s in switches],
        )
        assert sum(second) <= m + 2
        for i, I in enumerate(parts):
            assert first[i] == 1 + len(I) - rank2(block(L, I))
        for i, j in y:
            for s in switches:
                row = diff[i] + diff[j]
                assert free(row) == free([z[i], -z[s[b[i]]], z[j], -z[s[b[j]]]])
        ok = sum(first + second) == 2 * m + 4
        assert ok == all(
            colours[i] != colours[j] or (not L[i][j] and not binary(H[i][j]))
            for i in range(m)
            for j in range(i)
        )
        if sum(first) == m + 2:
            for i, I in enumerate(parts):
                a = block(H, I)
                assert (
                    second[1 - i] == 1 + len(I) - rank2(a) == 1 + len(I) - echelon(a)[0]
                )
                if ok:
                    assert not any(map(any, a))
        passed |= ok
    return passed


def main():
    rng = Random(1926)
    for m in range(1, 8):
        x = [(2 * i, 2 * i + 1) for i in range(m)]
        assert check(x, x, rng)
        for _ in range(45):
            check(pairings(m, rng), pairings(m, rng), rng)
    print("Single-order substitution, signed ranks and two-colour equivalence checked")


if __name__ == "__main__":
    main()
