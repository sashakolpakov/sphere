"""Check transport and the reciprocal seam identities."""

from itertools import product

from verify_residue_complements import clock, inv, length
from verify_signed_dual_pair import mul


def base(seq):
    n = len(seq[0])
    g = clock(n)
    p = seq + (mul(g, seq[0]),)
    rho = [tuple(range(n))]
    for u in seq:
        rho.append(mul(u, rho[-1]))
    assert rho[-1] == g
    e = [mul(inv(rho[j + 1]), p[j + 1], rho[j]) for j in range(len(seq))]
    assert sum(length(v) for v in e) == n - 1
    assert mul(*reversed(e)) == mul(seq[0], g, inv(seq[0]))
    return p, rho


def transport():
    pi = (0, 1, 3, 2)
    q = (1, 2, 0, 3)
    seq = (pi,) + (q,) * 4
    p, rho = base(seq)
    r = ((0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1))
    assert mul(r[0], r[1]) != mul(r[1], r[0])
    b = [[(0, 1, 2)] * 4]
    for u in p:
        b.append([mul(b[-1][i], r[i]) for i in inv(u)])
    assert b[-2] == b[0]
    for j, path in enumerate(rho):
        for z, i in enumerate(path):
            assert mul(b[j + 1][i], inv(b[j][i])) == r[inv(pi)[z]]
            if j < len(seq):
                assert b[j + 2][p[j][i]] == b[j + 2][p[j + 1][i]]


def rank(rows, prime):
    basis = {}
    for row in rows:
        v = [x % prime for x in row]
        for i in range(len(v)):
            if not v[i]:
                continue
            if i not in basis:
                b = pow(v[i], -1, prime)
                basis[i] = [x * b % prime for x in v]
                break
            v = [(x - v[i] * y) % prime for x, y in zip(v, basis[i])]
    return len(basis)


def centralizer(seq, eta, s, lam):
    p, rho = base(seq)
    n, k = len(seq[0]), len(seq)
    delta = clock(len(eta[0]))
    one = tuple(range(len(delta)))
    b = [[one] * n]
    for j, u in enumerate(p):
        b.append(
            [
                mul(delta if j > s and i == lam else one, eta[i], b[-1][i])
                for i in inv(u)
            ]
        )
    assert all(b[k][rho[k][i]] == (delta if i == p[0][lam] else one) for i in range(n))
    y = b[s + 2][p[s + 1][lam]]
    assert mul(y, delta) == mul(delta, y)


def affine(seq, prime):
    p, rho = base(seq)
    k, n = len(seq), len(seq[0])
    found = False
    for r in product(range(1, prime), repeat=n):
        if all(x * x % prime == 1 for x in r):
            continue
        b = [[1] * n]
        for u in p:
            b.append([b[-1][i] * r[i] % prime for i in inv(u)])
        if b[k] != b[0]:
            continue
        for s, lam in product(range(k), range(n)):
            matrices = {}
            for h in (-1, 1):
                a = [[0] * n for _ in range(n)]
                v = [0] * n
                v[p[0][lam]] = 1
                left = [1 - pow(r[i], h, prime) for i in inv(p[0])]
                for j in range(k):
                    for z, i in enumerate(rho[j]):
                        a[z][i] += pow(b[j][i], h, prime)
                        if j > s and i == lam:
                            v[z] -= pow(b[j + 1][p[j][i]], h, prime)
                assert all(
                    sum(x * y for x, y in zip(left, col)) % prime == 0
                    for col in zip(*a)
                )
                assert (
                    sum(x * y for x, y in zip(left, v))
                    - 1
                    + pow(b[s + 2][p[s + 1][lam]], h, prime)
                ) % prime == 0
                matrices[h] = (a, v)
            if b[s + 2][p[s + 1][lam]] != 1:
                continue
            a, v = matrices[-1]
            for tail in product(range(prime), repeat=n - 1):
                w = (0,) + tail
                if any(
                    (
                        sum(a[z][i] * w[i] * pow(r[i], -1, prime) for i in range(n))
                        - v[z]
                    )
                    % prime
                    for z in range(n)
                ):
                    continue
                centralizer(
                    seq,
                    [
                        tuple((a0 * t + b0) % prime for t in range(prime))
                        for a0, b0 in zip(r, w, strict=True)
                    ],
                    s,
                    lam,
                )
                rows = []
                for z, t in product(range(n), range(prime)):
                    y = t
                    row = [0] * (n * prime)
                    for j in range(k):
                        i = rho[j][z]
                        row[i * prime + y] += 1
                        y = (r[i] * y + w[i] + (j > s and i == lam)) % prime
                    assert y == (t + (z == p[0][lam])) % prime
                    rows.append(row)
                assert rank(rows, prime) <= n * prime - 2
                found = True
    assert found


if __name__ == "__main__":
    transport()
    pi = (0, 3, 1, 2)
    seq = (pi, mul((1, 0, 2, 3), pi), mul(clock(4), pi), mul(clock(4), pi))
    for d in [5, 6, 11]:
        x = tuple(-i % d for i in range(d))
        y = tuple((1 - i) % d for i in range(d))
        centralizer(seq, (x, y, y, y), 0, 0)
    affine(((0, 2, 1),) + ((1, 0, 2),) * 3, 7)
    print("Verified noncommutative transport, reciprocal weights and affine nullity.")
