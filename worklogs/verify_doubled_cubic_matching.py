"""Check a single matching applied on both positive blocks of Z * C3."""

from verify_free_cubic_trees import labels
from verify_residue_complements import from_cycles, inv, mul
from verify_three_letter_square_root import c, orbits


def plus(a, b):
    return a + tuple(i + len(a) for i in b)


def exchange(n, i):
    p = list(range(2 * n))
    p[i], p[n + i] = p[n + i], p[i]
    return tuple(p)


def check(f, pi, s=None):
    n = len(pi)
    q = n // 2
    assert sorted(f) == list(range(2 * n))
    assert all(pi[i] != i and pi[pi[i]] == i for i in range(n))
    m = mul(f, plus(pi, pi))
    if c(m) != q + 1:
        return None
    x = from_cycles([(2 * n + i, i, n + i) for i in range(n)])
    ext = f + tuple(range(2 * n, 3 * n))
    y = mul(ext, x, inv(ext))
    d = mul(x, inv(y))
    if c(d) != n:
        return None
    mark = labels(d)
    possible = [j for j in range(2 * n) if mark[j] == mark[x[j]]]
    if not possible:
        return None
    lab = labels(m)
    if s is not None:
        assert s in possible
    names = [lab[i] for i in range(2 * n)]
    for i, j in enumerate(pi):
        assert (names[f[i]], names[f[n + i]]) == (names[j], names[n + j])
    # Use only forced cancellations in arbitrary groups.
    while True:
        old = names[:]
        for i, j in enumerate(pi):
            a, b, c1, d1 = names[i], names[i + n], names[j], names[j + n]
            if a == c1:
                names = [b if x == d1 else x for x in names]
            elif b == d1:
                names = [a if x == c1 else x for x in names]
        if old == names:
            break
    if len(set(names)) != 1:
        return None
    k = plus(m, pi)
    v = mul(x, k, inv(x))
    assert mul(k, x, inv(k)) == y and mul(v, inv(k)) == d
    assert len(orbits(x, y)) == len(orbits(k, v)) == 1
    assert c(k) + c(v) + c(d) == 3 * n + 2
    assert len(orbits(f, plus(pi, pi))) == 1
    assert c(f) <= q + 1 and (q + 1 - c(f)) % 2 == 0
    return (q + 1 - c(f)) // 2


def run():
    for q in range(1, 27):
        n = 2 * q
        pi = tuple(i ^ 1 for i in range(n))
        a = tuple((i + 1) % n for i in range(n))
        b = tuple(2 * ((i // 2 + 1) % q) if i % 2 == 0 else i for i in range(n))
        # A full cycle and one cycle through the even endpoints.
        p, t = mul(a, pi), mul(b, pi)
        for j in {0, n - 1, n // 2}:
            f = mul(exchange(n, j), plus(p, t))
            assert check(f, pi, j) == 0
    # Explicit mixed examples at nonzero deficit.
    for f in [(3, 6, 4, 2, 7, 0, 5, 1), (7, 9, 3, 4, 10, 5, 0, 8, 1, 2, 11, 6)]:
        assert check(f, tuple(i ^ 1 for i in range(len(f) // 2))) == 1
    print("Both one-exchange and mixed coefficients passed")


if __name__ == "__main__":
    run()
