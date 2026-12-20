"""Check the deformed two Latin squares, all six line systems and the common quotient."""

from itertools import product

from verify_dihedral_hamilton_tables import add, cycles, neg, seed

BASE = 23


def plus(a, b):
    return add(a, b, BASE)


def minus(a):
    return neg(a, BASE)


def sub(a, b):
    return plus(a, minus(b))


def shift(a, s):
    return ((a[0] + s) % BASE,) + a[1:]


def tables(depth):
    H, old = seed(BASE, depth)
    cells = list(product(H, repeat=2))
    z = (0,) * depth
    axes = [tuple(int(i == j) for i in range(depth)) for j in range(depth)]
    # Reserve disjoint direction squares by greedy placement.
    fibre = list(product(range(3), repeat=depth))
    g = {}
    for e in axes:
        for u, v in product(fibre, repeat=2):
            square = set(
                product((u, add(u, e), add(u, neg(e))), (v, add(v, e), add(v, neg(e))))
            )
            if square.isdisjoint(g):
                g.update(dict.fromkeys(square, e))
                break
        else:
            raise ValueError("no space left for the chosen directions")

    def phi(x, y):
        a, u = x[0], x[1:]
        b, v = y[0], y[1:]
        if a > BASE // 2:
            a, u = (1 - a) % BASE, neg(u)
        if b > BASE // 2:
            b, v = (1 - b) % BASE, neg(v)
        if a > b:
            a, b, u, v = b, a, v, u
        if a in (3, 4) and b in (7, 8):
            d = g.get((u, v), z)
            return (0,) + (neg(d) if (a + b) % 2 else d)
        return (0,) + z

    def lam(x, y):
        return sub(phi(x, shift(y, 1)), phi(shift(x, 1), y))

    def mu(x, y):
        return sub(phi(x, y), phi(shift(x, 1), shift(y, 1)))

    def change(x, y):
        return sub(lam(x, y), lam(shift(x, 1), shift(y, 1)))

    Z, W, r, c, d = {}, {}, {}, {}, {}
    for u, v in cells:
        t = (u, v)
        f = old[u, minus(v)]
        delta = change(u, v)
        assert delta == sub(mu(u, shift(v, 1)), mu(shift(u, 1), v))
        # In characteristic three the half of delta is -delta.
        p = plus(u, sub(f, delta))
        q = plus(v, plus(f, delta))
        Z[t] = plus(sub(u, v), lam(u, v))
        W[t] = plus(plus(u, v), mu(u, v))
        r[t] = u, q
        c[t] = p, v
        d[t] = p, q
    return H, cells, Z, W, r, c, d


def check(depth):
    H, cells, Z, W, r, c, d = tables(depth)
    n = len(H)
    for table in (Z, W):
        for k in (0, 1):
            assert len({(t[k], table[t]) for t in cells}) == n * n
    for t in cells:
        assert Z[t] == Z[d[t]] and W[r[t]] == W[c[t]]
        assert all(t != g[t] for g in (r, c, d))
    R = {c[t]: d[t] for t in cells}
    C = {r[t]: d[t] for t in cells}
    D = {r[t]: c[t] for t in cells}
    for g, at in [
        (r, lambda t: t[0]),
        (R, lambda t: t[0]),
        (c, lambda t: t[1]),
        (C, lambda t: t[1]),
        (d, Z.get),
        (D, W.get),
    ]:
        assert sorted(map(len, cycles(g))) == [n] * n
        assert all(at(t) == at(g[t]) for t in cells)

    def E(t):
        return t[1], t[0]

    def F(t):
        return minus(t[1]), minus(t[0])

    def inv(p):
        return {v: k for k, v in p.items()}

    for a, b, e in [(r, c, E), (inv(r), C, F), (R, inv(c), F), (inv(R), inv(C), E)]:
        assert all(e(a[e(t)]) == b[t] for t in cells)
    assert all(W[E(t)] == W[t] and Z[F(t)] == Z[t] for t in cells)
    zero = (0,) * (depth + 1)
    for u, v in cells:
        if u[0] in (0, 1) or v[0] == 0 or u == v:
            assert W[u, v] == plus(u, v) and Z[u, v] == sub(u, v)
    errors = {sub(Z[u, v], sub(u, v)) for u, v in cells} | {
        sub(W[u, v], plus(u, v)) for u, v in cells
    }
    assert all(e[0] == 0 for e in errors)
    span = {zero}
    for e in errors:
        span.update(plus(t, e) for t in list(span))
        span.update(plus(t, e) for t in list(span))
    assert len(span) == 3**depth
    print(f"n={n}, six line systems, four conjugacies, quotient order {n // len(span)}")


if __name__ == "__main__":
    for j in [1, 3]:
        check(j)
