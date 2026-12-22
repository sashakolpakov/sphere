"""Check the two orderings and the binary kernel at eight layers."""

from itertools import permutations, product
from random import Random

from verify_three_letter_square_root import c, inv, mul, rank2


def dist(a, b):
    return len(a) - c(mul(inv(a), b))


def nullity(x, y, m):
    n = len(x[0])
    rows = [[] for _ in range(4 * n)]
    X = Y = tuple(range(n))
    for i, (a, b, u) in enumerate(zip(x, y, m, strict=True)):
        for j in range(n):
            for k, t in enumerate((j, u[j], X[j], Y[u[j]])):
                rows[k * n + t].append(i * n + j + 1)
        X, Y = mul(X, a), mul(Y, b)
    assert X == Y == m[0]
    return rank2(4 * n, rows)


def check(A, B, m, alternating, edits=None):
    one, p, h, t = m
    n = len(A)
    s = inv(t)
    if alternating:
        x = [A, one, inv(A), one]
        y = [one, B, one, inv(B)]
        r = mul(s, h)
        q = mul(p, inv(h))
        C = mul(r, inv(p))
        assert C == mul(s, inv(q))
        assert m == (one, p, mul(inv(q), p), inv(s))
        prefixes = (p, q, r, s)
        targets = (A, B, A, B)
    else:
        x = [A, inv(A), one, one]
        y = [one, one, B, inv(B)]
        r = mul(inv(h), p)
        q = mul(h, s)
        C = mul(p, inv(r))
        assert C == mul(q, inv(s))
        assert m == (one, p, mul(q, inv(s)), inv(s))
        prefixes = (p, r, q, s)
        targets = (A, A, B, B)
    assert nullity(x, y, m) == c(C) + 2
    a, b = edits or (x, y)
    E = 0
    local = True
    for i in range(4):
        e = dist(a[i], x[i]) + dist(b[i], y[i])
        E += e
        u, v = m[i], m[(i + 1) % 4]
        L = dist(mul(u, a[i]), v) + dist(mul(b[i], v), u)
        T = dist(prefixes[i], one) + dist(prefixes[i], targets[i])
        assert abs(L - T) <= e
        local &= L == n - 1
    if edits:
        assert abs(nullity(a, b, m) - c(C) - 2) <= 3 * E
    return local and c(C) == 1


def main():
    total = passed = 0
    for n in range(2, 4):
        perms = list(permutations(range(n)))
        full = [p for p in perms if c(p) == 1]
        for m in product(perms, repeat=3):
            for A, B, k in product(full, full, range(2)):
                total += 1
                passed += check(A, B, (perms[0], *m), k)
    rng = Random(91871)
    trials = 0
    for n in range(4, 21):
        one = tuple(range(n))

        def draw(one=one, n=n):
            return tuple(rng.sample(one, n))

        def cycle(one=one, draw=draw):
            t = draw()
            return mul(t, one[1:] + one[:1], inv(t))

        for k in range(2):
            for _ in range(10):
                A, B = cycle(), cycle()
                m = (one, draw(), draw(), draw())
                a = [A, one, one, one]
                a[1 + k] = inv(A)
                b = [one, one, one, inv(B)]
                b[2 - k] = B
                for _ in range(1 + rng.randrange(3)):
                    w = rng.choice((a, b))
                    j = rng.randrange(4)
                    z = list(one)
                    i, l = rng.sample(one, 2)
                    z[i], z[l] = l, i
                    w[j] = mul(w[j], z)
                    w[(j + 1) % 4] = mul(z, w[(j + 1) % 4])
                check(A, B, m, k, (a, b))
                trials += 1
    assert passed
    print(
        f"{total} order pairs and identifications, {passed} local passes with one common cycle, {trials} rank perturbations"
    )


if __name__ == "__main__":
    main()
