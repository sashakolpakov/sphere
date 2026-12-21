"""Verify paired row multipliers and path gluing in the four-permutation test."""

from itertools import pairwise, permutations, product
from random import Random

from verify_four_commutator import charts, difference, matmul, mul, ok, plus
from verify_simultaneous_forest import cycles, inv


def match(xs):
    if not xs:
        yield ()
        return
    for i in range(1, len(xs)):
        for rest in match(xs[1:i] + xs[i + 1 :]):
            yield ((xs[0], xs[i]), *rest)


def half(tau, m):
    k = 4 * len(tau)
    n = k * m + 1
    s = [*range(n)]
    x = s.copy()
    p = s.copy()
    for i in range(k):
        off = i * m
        for j in range(m):
            s[off + j] = off + (j + 1) % m
        for j in range(1, m - 1, 2):
            p[off + j], p[off + j + 1] = off + j + 1, off + j
        lo = off + m - 1
        p[lo], p[lo + 1] = lo + 1, lo
    for a, b in tau:
        for h in range(2):
            for j in range(m):
                lo, hi = (2 * a + h) * m + j, (2 * b + h) * m + (j + 1) % m
                x[lo], x[hi] = hi, lo
    path = [n - 1]
    while len(path) < n:
        path.append((p if len(path) % 2 else x)[path[-1]])
    assert path[-1] == 0 and len(set(path)) == n
    return tuple(s), tuple(p), tuple(x), path


def rank_mod_two(matrix):
    basis = {}
    for row in matrix:
        x = sum((v & 1) << i for i, v in enumerate(row))
        while x:
            i = x.bit_length() - 1
            if i not in basis:
                basis[i] = x
                break
            x ^= basis[i]
    return len(basis)


def check(half1, half2, rng):
    s, p, x, path = half1
    sh, ph, xh, pathh = half2
    n = len(s)
    e = tuple(range(n))
    j = list(e)
    for a, b in zip(pathh, reversed(path), strict=True):
        j[a] = b
    j = tuple(j)
    y = mul(j, sh, inv(j))
    assert mul(p, j) == mul(j, xh) and mul(x, j) == mul(j, ph)
    assert mul(s, x) == mul(x, s) and mul(p, y) == mul(y, p)
    assert ok(s, p) and ok(x, inv(y)) and ok(x, mul(x, y))
    a, b, c = charts(s, p, x, y)
    assert ok(a, b) and ok(a, c) and ok(b, c)
    m = plus(
        matmul(difference(inv(s), e), difference(x, e)),
        matmul(difference(p, e), difference(y, e)),
    )
    k = len(cycles(s)) - 1
    assert rank_mod_two(m) == n - 1 - k
    group = list(permutations(range(3)))

    def multipliers(r, f):
        vals = [None] * n
        count = 0
        for cyc in cycles(r):
            if vals[cyc[0]] is not None:
                continue
            if f[cyc[0]] == cyc[0]:
                vals[cyc[0]] = group[0]
                continue
            count += 1
            letter = rng.choice(group)
            for t in cyc:
                vals[t] = letter
                vals[f[t]] = inv(letter)
        assert count == k // 2
        return vals

    alpha = multipliers(s, x)
    beta = multipliers(y, p)
    u = [None] * n
    u[path[0]] = group[0]
    for i, l in pairwise(path):
        u[l] = mul(alpha[i], u[i]) if l == x[i] else mul(u[i], beta[i])
    left = [mul(inv(u[s[i]]), u[i]) for i in e]
    right = [mul(inv(u[p[i]]), u[i]) for i in e]
    si = inv(s)
    for i in e:
        assert mul(u[x[i]], inv(u[i])) == alpha[i]
        assert mul(inv(u[i]), u[p[i]]) == beta[i]
        assert mul(left[si[x[i]]], inv(left[si[i]])) == mul(inv(right[i]), right[y[i]])
    return s, p, x, y


if __name__ == "__main__":
    rng = Random(17)
    tested = 0
    for k, m in [(4, 2), (8, 2), (8, 4), (8, 6), (12, 2), (16, 4), (32, 6)]:
        pairs = match(tuple(range(k // 2)))
        if k <= 12:
            tasks = list(product(pairs, repeat=2))
        else:
            tasks = [(next(pairs), next(pairs)) for _ in range(3)]
        seen = set()
        for p, q in tasks:
            seen.add(check(half(p, m), half(q, m), rng))
        assert len(seen) == len(tasks)
        tested += len(seen)
    print(
        f"Verified {tested} gluings, pinned binary ranks and nonabelian substitutions."
    )
