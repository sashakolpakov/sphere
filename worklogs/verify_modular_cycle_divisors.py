"""Check the trace identity and close the four finite projective tables."""

from fractions import Fraction


def mul(*args, modulus=None):
    a, b, c, d = 1, 0, 0, 1
    for e, f, g, h in args:
        a, b, c, d = a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h
    result = (a, b, c, d)
    return result if modulus is None else tuple(x % modulus for x in result)


def inverse(m):
    a, b, c, d = m
    assert a * d - b * c == 1
    return d, -b, -c, a


def trace():
    rho = (0, -1, 1, 1)
    # After clearing a^-5, degree <= 10 in a, degree <= 5 in z.
    for j in range(1, 12):
        a = Fraction(j)
        t = a + 1 / a
        for z in range(6):
            x = (a, a - z, 0, 1 / a)
            x1 = mul(rho, x, inverse(rho))
            x2 = mul(inverse(rho), x, rho)
            r0 = mul(x, x2, x1, inverse(x2), inverse(x))
            h = mul(r0, rho)
            assert (
                h[0] + h[3]
                == -(z**5)
                + t * z**4
                + (4 - t * t) * z**3
                - t * z * z
                + (t * t - 4) * z
                + t
            )


def closure(gens, prod):
    seen = {mul()}
    todo = [mul()]
    edges = []
    for g in todo:
        for j, x in enumerate(gens):
            h = prod(g, x)
            if h not in seen:
                seen.add(h)
                todo.append(h)
                edges.append((g, j, h))
    return todo, edges


def finite(m):
    p = 61

    def product(*args):
        return mul(*args, modulus=p)

    def proj(*args):
        g = product(*args)
        scale = pow(next(a for a in g if a), -1, p)
        return tuple(x * scale % p for x in g)

    z = next(
        a
        for a in range(2, p)
        if pow(a, m, p) == 1 and all(pow(a, j, p) != 1 for j in range(1, m))
    )
    A = (z, 1, 0, 1)
    B = (1, 0, p - z, z)
    assert product(*([A] * m)) == product(*([B] * m)) == mul()
    assert product(A, B, A) == product(B, A, B)
    group, _ = closure([A, B], product)
    U, V = proj(A, B, A), proj(A, B)
    V_inv = proj(V, V)
    assert proj(U, U) == proj(V, V, V) == proj(*([V_inv, U] * m)) == mul()
    names, tree = closure([U, V], proj)
    n = 12 * m // (6 - m)
    assert len(group) == n * n // 6 and len(names) == n

    # A flag marks an edge whose product is proved in the abstract group.
    def step(g, j):
        if j == 0:
            h = proj(g, U)
            return h, (0, min(g, h))
        if j == 1:
            return proj(g, V), (1, g)
        h = proj(g, V_inv)
        return h, (1, h)

    marked = set()
    for g, j, h in tree:
        k, key = step(g, j)
        assert k == h
        marked.add(key)
    assert len(marked) == n - 1
    while True:
        old = len(marked)
        for root in names:
            for relator in ([1, 1, 1], [-1, 0] * m):
                h = root
                absent = []
                for j in relator:
                    h, key = step(h, j)
                    if key not in marked:
                        absent.append(key)
                assert h == root
                if len(absent) == 1:
                    marked.add(absent[0])
        if old == len(marked):
            break
    assert all(step(g, j)[1] in marked for g in names for j in (0, 1, -1))
    return n, len(group)


if __name__ == "__main__":
    trace()
    counts = [finite(m) for m in range(2, 6)]
    assert counts == [(6, 6), (12, 24), (24, 96), (60, 600)]
    print("Trace identity and all four tables verified", counts)
