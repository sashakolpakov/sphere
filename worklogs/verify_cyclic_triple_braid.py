"""Three-bank permutations and a rank bound on braid actions."""

from itertools import permutations
from random import Random

from verify_all_commuting_registers import invariants
from verify_five_directed_returns import parts
from verify_uniform_eight_cycle import cycles, inv, mul, perm


def three(s, p, a):
    def shift(g):
        return mul(p, g, inv(p))

    m = len(p)
    b = mul(inv(p), inv(a), p)
    c = shift(inv(a))
    w = mul(inv(s), shift(c), b)
    theta = mul(inv(b), shift(a), shift(b))
    r = mul(c, b, a)
    assert theta == mul(a, inv(r), inv(a))
    sigma = tuple(3 * p[i // 3] + i % 3 for i in range(3 * m))
    R = tuple(3 * (a, c, b)[i % 3][i // 3] + (i - 1) % 3 for i in range(3 * m))
    C = tuple((i + 1) % (3 * m) for i in range(3 * m))
    f = mul(inv(C), sigma, R, inv(sigma))
    t = mul(f, sigma)
    delta = mul(f, R)
    assert cycles(R) == cycles(r)
    assert delta == tuple(i if i % 3 != 2 else 3 * w[i // 3] + 2 for i in range(3 * m))
    assert cycles(f) == cycles(mul(w, theta))
    for i in range(m):
        h = 3 * i
        j = R[h]
        v = R[j]
        assert R[v] == 3 * r[i]
        assert t[h] == 3 * p[a[i]] + 1 and t[j] == 3 * p[b[a[i]]]
        assert t[v] == 3 * inv(s)[shift(c)[p[b[a[i]]]]] + 2
    y = mul(p, p, a, inv(p))
    assert (cycles(r) == m) == (mul(p, y, p) == mul(y, p, y))
    if cycles(r) == m:
        assert mul(p, b, a) == y
        braid(p, y)


def braid(p, y):
    m = len(p)
    q = mul(p, y)
    v = mul(q, p)
    z = mul(v, v)
    assert z == mul(q, q, q) and mul(q, p) == mul(y, q)
    rows = [[i + 1, -y[i] - 1, y[p[i]] + 1] for i in range(m)]
    if invariants(m, rows)[0]:
        return
    assert len(parts(p, y)) == cycles(p), (p, y)
    for block in parts(p):
        orbs = [seq for seq in parts(z) if seq[0] in block]

        def quotient(x, orbs=orbs):
            names = {j: i for i, o in enumerate(orbs) for j in o}
            return tuple(names[x[o[0]]] for o in orbs)

        assert cycles(quotient(p)) == 1
        assert cycles(quotient(q)) + cycles(quotient(v)) == len(orbs) + 1


def main():
    rng = Random(184)
    for n in range(1, 6):
        for p in permutations(range(n)):
            for y in permutations(range(n)):
                if mul(p, y, p) == mul(y, p, y):
                    braid(p, y)
    for m in (1, 2, 3, 4, 5, 6, 9, 12, 24):
        s = perm(m, list(range(m)))
        for t in range(m):
            p = tuple((i + t) % m for i in range(m))
            three(s, p, perm(m))
            for _ in range(3):
                three(s, p, tuple(rng.sample(range(m), m)))
        if m % 6 == 0:
            g = m // 6
            p = tuple((i + 3 * g) % m for i in range(m))
            for _ in range(3):
                sh = rng.sample(range(g), g)
                a = perm(m)
                for i, j in enumerate(sh):
                    o = [i, g + j, m - 1 - j]
                    a = mul(a, perm(m, o, [p[v] for v in reversed(o)]))
                assert mul(p, a, p) == inv(a)
                three(s, p, a)
    print(
        "Triple returns, full row tests, braid equations and central quotient trees verified."
    )


if __name__ == "__main__":
    main()
