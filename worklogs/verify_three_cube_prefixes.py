"""Check the prefix construction by direct labelled matching products."""

from random import Random

from verify_paired_period_six import inv, mul
from verify_period_six_wiring import count, inverse, reduce_word


def labelled_product(*factors):
    n = len(factors[0][0])
    sites = list(range(n))
    labels = [() for _ in sites]
    for p, w in reversed(factors):
        labels = [reduce_word(v + w[i]) for i, v in zip(sites, labels)]
        sites = mul(p, sites)
    return sites, labels


def check(s, u, t):
    n = len(s)
    ident = list(range(n))
    g = mul(s, u)
    assert count(g) == 1 and mul(u, u, u) == ident
    assert count(t) + count(mul(inv(t), g)) == n + 1

    def match(v):
        return [n + j for j in v] + inv(v)

    b = match(g)
    q = match(ident)
    y = match(s)
    d = [n + j for j in t] + mul(t, inv(g))
    assert count(d) == 1 and mul(d, b, inv(d)) == q
    c = mul(d, b)
    x = mul(y, b, y)
    z = mul(y, c, y)
    a = mul(z, x, inv(z))
    assert mul(x, y, x) == b and mul(y, z, y) == c
    assert a == match(mul(s, s))
    w = mul(a, b, inv(c))
    assert count(c) == n + 1
    assert count(w) == count(mul(inv(t), s, s)) + count(mul(t, inv(u), s))
    assert count(w) == n + 1

    # Use independent letters on X and read A through the other two coefficients.
    empty = [()] * (2 * n)
    xl = empty[:]
    for i in range(n):
        xl[b[i]], xl[x[b[i]]] = (i + 1,), (-i - 1,)
    tx = x, xl
    tb = b, empty
    tc = c, empty
    ty = labelled_product(tx, tb, tx)
    tz = labelled_product(ty, tc, ty)
    assert ty[0] == y and tz[0] == z
    yy = [(-u[i] - 1, -inv(u)[i] - 1) for i in range(n)]
    assert ty[1][:n] == yy
    rhs = labelled_product(tz, tx, (inv(z), [inverse(tz[1][i]) for i in inv(z)]))
    assert rhs[0] == a
    left = labelled_product(ty, (a, empty), ty)
    right = labelled_product(ty, rhs, ty)
    assert left[0] == right[0] == q
    for i in range(n):
        j = d[i]
        assert left[1][j] == reduce_word(inverse(yy[inv(s)[t[i]]]) + inverse(yy[t[i]]))
        assert right[1][j] == reduce_word((i + 1,) + inverse(yy[i]))
        assert left[1][q[j]] == inverse(left[1][j])
        assert right[1][q[j]] == inverse(right[1][j])


def cyclic(w):
    return min(z[i:] + z[:i] for z in (w, inverse(w)) for i in range(len(w)))


def layers(sigma, beta, pi, colors):
    n = len(pi)
    rho = mul(beta, pi)
    omega = mul(sigma, pi)
    m = 4 * n
    g = [(i + 1) % m if i % 4 != 3 else 4 * sigma[i // 4] for i in range(m)]
    s = [None] * m
    t = list(range(m))
    labels = [None] * m
    for i in range(n):
        # e and o each have two adjacent positions, a followed by b.
        s[4 * i] = 4 * rho[i] + 1
        s[4 * i + 2] = 4 * pi[i] + 3
        s[4 * rho[i] + 1] = 4 * i + 2
        s[4 * pi[i] + 3] = 4 * i
        labels[4 * i], labels[4 * i + 2] = i + 1, i + 1
        labels[4 * rho[i] + 1], labels[4 * pi[i] + 3] = -i - 1, -i - 1
        j = beta[i]
        l, r = (4 * i + 3, 4 * j + 1) if colors[j] else (4 * j, 4 * j + 2)
        t[l], t[r] = r, l
    u = mul(inv(s), g)
    check(s, u, t)
    assert all(labels[s[i]] == -labels[i] for i in range(m))
    actual = {cyclic((labels[i], labels[u[u[i]]], labels[u[i]])) for i in range(m)}
    expected = {
        cyclic((i + 1, w[i] + 1, w[w[i]] + 1))
        for w in (pi, rho, omega)
        for i in range(n)
    }
    assert actual == expected
    return s, u, t


def check_colors(length, cross):
    # This checks the numerical splitting even without a solution of the cube equations.
    n = length
    beta = [i ^ 2 for i in range(n)] if cross else [(i - 1) % n for i in range(n)]
    red = list(range(4 * n))
    blue = red[:]
    for i, j in enumerate(beta):
        for color, (a, b) in enumerate([(4 * i + 3, 4 * j + 1), (4 * j, 4 * j + 2)]):
            t = red if j % 2 == color else blue
            t[a], t[b] = b, a
    g = list(range(1, 4 * n)) + [0]
    for t in (red, blue):
        assert count(t) + count(mul(inv(t), g)) == 4 * n + 1


def main():
    rng = Random(243)
    for n in range(1, 34, 3):
        ident = list(range(n))
        u, s = ident[:], ident[:]
        for j in range(0, n - 1, 3):
            u[j], u[j + 1], u[j + 2] = j + 1, j + 2, j
            s[j + 2], s[j + 3] = j + 3, j + 2
        check(s, u, ident)
        check(s, u, mul(s, u))
    for n in range(2, 42, 2):
        check_colors(n, False)
        if n % 4 == 0:
            check_colors(n, True)
    for n in range(1, 40, 2):
        # pi and omega share alternate endpoints in a chain of triples.
        pi = list(range(n))
        omega = pi[:]
        for i in range(0, n - 2, 2):
            v = pi if i % 4 == 0 else omega
            v[i], v[i + 1], v[i + 2] = i + 1, i + 2, i
        sigma = mul(omega, inv(pi))
        assert count(sigma) == 1
        for _ in range(2):
            layers(sigma, list(range(n)), pi, [rng.randrange(2) for _ in range(n)])
            layers(sigma, sigma, pi, [rng.randrange(2) for _ in range(n)])
    print(
        "Three-conjugation labels, prefix conditions and oriented cube words verified."
    )


if __name__ == "__main__":
    main()
