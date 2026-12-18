"""Check the small native group, auxiliary clock, and modular character witnesses."""

from random import Random

from verify_opposite_quartic_conjugations import chain, clock, inv, reduced
from verify_schreier_fibre_forests import ct

P0 = [2, 3, 4, 1, 0]
Q0 = [1, 2, 3, 0, 4]
U0 = [4, 3, 2, 1, 0]


def row(p, q, u, i):
    return [i + 1, p[i] + 1, -q[u[i]] - 1, -u[i] - 1]


def check_smaller(d):
    m = len(d)
    t = clock(m)
    e = chain(d, inv(t))
    assert e[-1] == m - 1
    beta = chain(d, d, inv(e), inv(e))
    p = [5 * d[i] + P0[r] for i in range(m) for r in range(5)]
    q = [5 * (e if r == 4 else d)[i] + Q0[r] for i in range(m) for r in range(5)]
    u = [5 * (beta[i] if r == 0 else i) + U0[r] for i in range(m) for r in range(5)]
    big_t = clock(5 * m)
    assert chain(q, big_t) == p and chain(p, p, inv(q), inv(q)) == u
    big_omitted = chain(inv(p), inv(p))[-1]
    small_omitted = chain(inv(d), inv(d))[-1]
    assert big_omitted == 5 * small_omitted
    for i in range(5 * m):
        if i == big_omitted:
            continue
        tied = [
            (1 if a > 0 else -1) * ((abs(a) - 1) // 5 + 1)
            for a in row(p, q, u, i)
        ]
        expected = row(d, e, beta, i // 5) if i % 5 == 0 else []
        assert reduced(tied) == reduced(expected)
    dest = chain(inv(p), u, p)
    extra = chain(u, dest, inv(big_t), inv(dest))
    complete = chain(extra, extra, extra, extra, extra)
    assert [complete[5 * i] for i in range(m)] == [5 * h for h in chain(beta, inv(t))]


def rank_mod(rows, p):
    pivots = {}
    for row in rows:
        a = [x % p for x in row]
        for i in range(len(a)):
            if a[i] and i in pivots:
                u = a[i]
                a = [(v - u * z) % p for v, z in zip(a, pivots[i])]
            if a[i]:
                u = pow(a[i], -1, p)
                pivots[i] = [u * z % p for z in a]
                break
    return len(pivots)


def check_modular(delta, j, field):
    n = len(j)
    d = chain(inv(delta), j, j)
    assert ct(d) == 1
    rows = []
    for i in range(n):
        for w in (
            (i + 1, delta[i] + 1),
            (n + i + 1, n + j[i] + 1, n + j[j[i]] + 1),
            (-delta[i] - 1, n + delta[i] + 1, n + j[delta[i]] + 1),
        ):
            rows.append([w.count(g) - w.count(-g) for g in range(1, 2 * n + 1)])
    assert rank_mod(rows, field) < 2 * n


if __name__ == "__main__":
    rng = Random(506729)
    for m in range(1, 34):
        for _ in range(5):
            d = rng.sample(range(1, m), m - 1) + [0]
            check_smaller(d)
    check_modular([1, 0], [0, 1], 3)
    check_modular([3, 1, 2, 0], [1, 2, 0, 3], 2)
    # The nine-sheet modular permutations from the distinct 45-site certificate.
    delta = [2, 4, 0, 6, 1, 7, 3, 5, 8]
    j = [7, 3, 5, 8, 2, 4, 0, 6, 1]
    check_modular(delta, j, 7)
    print("Checked the based quotient rows and clock, and all three modular character mechanisms.")
