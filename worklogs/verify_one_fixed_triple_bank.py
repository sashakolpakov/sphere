"""Check the one-bank cubic reduction, group rows and reflection quotient."""

from itertools import permutations
from random import Random

from verify_commuting_matching_expansion import reduce_word, shift
from verify_five_directed_returns import parts
from verify_full_cycle_isometries import mat, minus, plus, transpose
from verify_uniform_eight_cycle import cycles, inv, inverse, mul, perm


def rank3(rows):
    pivots = {}
    for row in rows:
        row = [x % 3 for x in row]
        for i in range(len(row)):
            if not row[i]:
                continue
            if i not in pivots:
                pivots[i] = [x * row[i] % 3 for x in row]
                break
            c = row[i]
            row = [(x - c * y) % 3 for x, y in zip(row, pivots[i], strict=True)]
    return len(pivots)


def collapsed(l, n):
    m = len(l)
    rels = (mul(l, l), mul(n, n, n), mul(l, n, inv(l), n))
    parent = list(range(m))
    queue = [(i, g[i]) for i in range(m) for g in rels]
    for i, j in queue:
        if parent[i] == parent[j]:
            continue
        x, y = parent[i], parent[j]
        parent = [x if v == y else v for v in parent]
        queue.extend((g[i], g[j]) for g in (l, n))
    return len(set(parent)) == len(parts(l, n))


def check(l, p, reflection=False):
    m = len(l)
    s = shift(m, 1)
    q = mul(inv(l), inv(p), l)
    u = mul(q, p)
    r = inv(u)
    f = mul(l, u)
    n = mul(l, f)
    v = mul(l, u, inv(l))
    t = mul(inv(v), q)
    b = mul(l, p, inv(l), r)
    h = mul(inv(s), t)
    y = mul(inv(l), t, l, inv(t), l)
    assert mul(n, n) == mul(l, n, y)
    assert p == mul(inv(t), inv(v), u)
    assert b == mul(inv(t), inv(v), u, v, inv(u))
    c = shift(3 * m, 1)
    sigma = tuple(3 * l[i // 3] + i % 3 for i in range(3 * m))
    R = tuple(3 * (p, r, q)[i % 3][i // 3] + (i - 1) % 3 for i in range(3 * m))
    F = mul(inv(c), sigma, R, inv(sigma))
    delta = mul(F, R)
    tau = mul(F, sigma)
    assert mul(R, R, R) == perm(3 * m)
    assert delta == tuple(
        3 * (perm(m), b, h)[i % 3][i // 3] + i % 3 for i in range(3 * m)
    )
    assert cycles(F) == cycles(mul(inv(s), inv(u), p, u, inv(p)))
    numerical = cycles(b) + cycles(h) == m + 1
    assert numerical == (cycles(R) + cycles(delta) == 3 * m + 1)

    X = mul(inv(u), b, u)
    Z = mul(u, inv(p), h, p, inv(u))
    x = {i: k + 1 for k, o in enumerate(parts(X)) for i in o}
    z = {i: k + 1 + cycles(X) for k, o in enumerate(parts(Z)) for i in o}
    size = cycles(X) + cycles(Z)
    letters = [None] * (3 * m)
    for i in range(m):
        letters[3 * i] = [x[i], z[f[i]], -x[l[i]]]
        letters[3 * u[i] + 1] = [x[i]]
        letters[3 * p[inv(u)[i]] + 2] = [z[i]]
    assert all(letters[i] == letters[delta[i]] for i in range(3 * m))
    rows = []
    for i in range(m):
        j = 3 * i
        a, b1, b2 = [
            reduce_word(letters[w] + letters[tau[w]]) for w in (j, R[j], R[R[j]])
        ]
        assert a == b2 == [x[i], z[f[i]]]
        word = reduce_word(b2 + inverse(b1))
        expected = [x[i], z[f[i]], x[l[f[i]]], -z[f[f[i]]], -x[f[i]], -z[u[i]]]
        assert word == reduce_word(expected)
        rows.append([word.count(k) - word.count(-k) for k in range(1, size + 1)])
    K = minus(plus(transpose(mat(f)), mat(l)), mat(perm(m)))
    assert rank3(K + transpose(K)) >= rank3(rows)
    left = transpose(K)
    for i in range(m):
        line = [0] * size
        for j in range(m):
            line[x[j] - 1] += left[f[i]][j]
            line[z[j] - 1] -= K[f[i]][j]
        assert line == rows[i]
    if rank3(K + transpose(K)) == m:
        assert collapsed(l, n)

    if not reflection:
        return
    assert mul(t, t) == perm(m) and mul(t, s, t) == inv(s)
    assert mul(l, n, inv(l)) == mul(n, n)
    w = mul(t, b)
    assert mul(w, w, w, w, n, n, n) == perm(m)
    assert p == mul(t, inv(n))
    assert mul(l, w, inv(l)) == mul(w, w)
    if numerical:
        for block in parts(t, w):
            sub = [a for a in parts(w) if a[0] in block]
            fixed = sum(t[i] == i for i in block)
            assert 2 - len(sub) == fixed
        if rank3(rows) == m:
            assert n == perm(m) and len(parts(l)[0]) % 2


def main():
    rng = Random(1991)
    for m in range(1, 6):
        for j in range(m):
            for p in permutations(range(m)):
                check(shift(m, j), p)
    for m in (6, 9, 10, 15):
        for _ in range(10):
            check(shift(m, rng.randrange(m)), tuple(rng.sample(range(m), m)))
    for d, w in [
        (1, 1),
        (3, 1),
        (4, 1),
        (2, 3),
        (4, 3),
        (6, 3),
        (3, 7),
        (4, 5),
        (6, 9),
    ]:
        for _ in range(3):
            m = d * w
            l = shift(m, w)
            origin = rng.randrange(m)
            t = tuple((origin - i) % m for i in range(m))
            bank = [i + w * rng.randrange(d) for i in range(w)]
            rng.shuffle(bank)
            n = [None] * m
            for k in range(d):
                for a, i in enumerate(bank):
                    y = bank[(a + pow(2, -k, w)) % w]
                    n[(i + k * w) % m] = (y + k * w) % m
            assert mul(l, n, inv(l)) == mul(n, n)
            check(l, mul(t, inv(n)), True)
    print(
        "Cubic return, word substitution, common kernel and reflection tests verified."
    )


if __name__ == "__main__":
    main()
