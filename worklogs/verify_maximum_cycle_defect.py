"""Tree differences, signed face rows, normalization and the primitive word."""

from itertools import product
from random import Random

from verify_all_commuting_registers import invariants
from verify_commuting_tree_slope import ONE, S3, compose, word
from verify_five_directed_returns import orbits, parts
from verify_three_coefficients_free_mother import positive, power
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


def fold(edges, root):
    # Each tuple (a,b,h,r) has h=f_a^-1 f_b if r, else h=f_a f_b^-1.
    slots = {v for a, b, _, _ in edges for v in (a, b)}
    known = {root: ONE}
    while len(known) < len(slots):
        start = len(known)
        for a, b, h, right in edges:
            if a in known:
                known[b] = compose(known[a], h) if right else compose(inv(h), known[a])
            if b in known:
                known[a] = compose(known[b], inv(h)) if right else compose(h, known[b])
        assert len(known) > start
    assert known[root] == ONE
    for a, b, h, right in edges:
        actual = (
            compose(inv(known[a]), known[b])
            if right
            else compose(known[a], inv(known[b]))
        )
        assert h == actual
    return known


def cycles_one(w, values):
    return all(word(values[i] for i in o) == ONE for o in parts(w))


def graph_rows(w, h, z):
    return [[i + 1 for i in cycle] for cycle in parts(w)] + [
        [v for i in cycle for v in (i + 1, -1 - z[i])] for cycle in parts(h)
    ]


def evaluate(values, row):
    return word(values[i - 1] if i > 0 else inv(values[-i - 1]) for i in row)


def on_w(w):
    blocks = parts(w)
    for values in product(S3, repeat=len(w) - len(blocks)):
        it = iter(values)
        y = [ONE] * len(w)
        for seq in blocks:
            for i in seq[:-1]:
                y[i] = next(it)
            y[seq[-1]] = inv(word(y[i] for i in seq))
        yield y


def recover_f(w, zv, k, e, lam):
    assert cycles_one(inv(w), e)
    assert cycles_one(w, lam)
    base = orbits(k)
    prev = inv(w)
    h = inv(zv)
    edges = [(base[i], base[prev[i]], e[i], True) for i in range(len(w))]
    edges.extend((base[h[i]], base[h[w[i]]], lam[i], False) for i in range(len(w)))
    values = fold(edges, 0)
    return [values[base[i]] for i in range(len(w))]


def recover_ac(j, z, y):
    left = orbits(j)
    right = orbits(z)
    edges = [((0, left[i]), (1, right[i]), v, True) for i, v in enumerate(y)]
    f = fold(edges, (1, 0))
    return [f[(1, right[i])] for i in range(len(j))], [
        f[(0, left[i])] for i in range(len(j))
    ]


def check(j, z, l, ell, rng):
    m = len(j)
    sites = range(m)
    h = mul(j, z)
    k = cycles(h) - 1
    assert transitive(j, z) and cycles(j) + cycles(z) + cycles(h) == m + 2
    u = mul(h, l)
    assert cycles(u) == 1 and m - cycles(l) == k
    w = mul(z, l, inv(z))
    v = power(u, ell)
    yperm = mul(v, w, inv(v))
    d = mul(inv(yperm), h)
    assert cycles(d) == 2 * k + 1
    assert mul(j, w, z) == u
    zv = mul(z, v)
    a = mul(inv(u), j, u)
    b = mul(inv(v), l, v)
    kk = mul(inv(v), d, v)
    assert kk == mul(z, a, inv(b))
    assert transitive(w, b, kk)
    assert mul(inv(w), j, w) == mul(z, a, inv(z))
    names = {i: rng.choice(S3) for i in orbits(kk).values()}
    names[0] = ONE
    f = [names[orbits(kk)[i]] for i in sites]
    e = [compose(inv(f[i]), f[inv(w)[i]]) for i in sites]
    lam = [compose(f[inv(zv)[i]], inv(f[inv(zv)[w[i]]])) for i in sites]
    assert recover_f(w, zv, kk, e, lam) == f

    graph = graph_rows(w, h, z)
    windows, raw = positive(j, z, u, ell)
    if not transitive(z, a, b):
        assert invariants(m, raw)[0] > 0
        labels = {i: min(o) for o in parts(z, a, b) for i in o}
        f = [ONE if labels[i] == labels[0] else S3[1] for i in sites]
        y = [compose(inv(f[inv(w)[i]]), f[i]) for i in sites]
        assert any(x != ONE for x in y)
        assert all(evaluate(y, row) == ONE for row in graph)
        return
    assert invariants(m, graph) == invariants(m, raw)
    solutions = set()
    for y in on_w(w):
        if not all(evaluate(y, row) == ONE for row in graph):
            continue
        av, cv = recover_ac(j, z, y)
        phat = [compose(av[z[i]], inv(cv[w[z[i]]])) for i in sites]
        g = evaluate(phat, windows[0])
        av = [compose(g, x) for x in av]
        cv = [compose(g, x) for x in cv]
        e = [compose(inv(av[i]), cv[i]) for i in sites]
        lam = [compose(av[i], inv(cv[w[i]])) for i in sites]
        f = recover_f(w, zv, kk, e, lam)
        q = [compose(av[i], inv(f[i])) for i in sites]
        p = tuple(compose(q[z[i]], inv(q[w[z[i]]])) for i in sites)
        assert q[0] == g
        for i in sites:
            assert cv[i] == compose(q[i], f[inv(w)[i]])
            assert p[i] == lam[z[i]] == word([g, phat[i], inv(g)])
            assert q[i] == evaluate(p, windows[i])
            assert compose(p[i], q[u[i]]) == compose(q[i], p[v[i]])
            assert y[i] == compose(inv(cv[i]), av[i])
        assert all(evaluate(p, row) == ONE for row in raw)
        assert p not in solutions
        solutions.add(p)
    if m <= 5:
        assert solutions == {
            p
            for p in product(S3, repeat=m)
            if all(evaluate(p, row) == ONE for row in raw)
        }


def main():
    rng = Random(1945)
    for data in [
        ((0,), (0,), (0,), 2),
        ((0, 2, 1), (1, 2, 0), (1, 0, 2), 1),
        ((0, 3, 1, 2), (2, 0, 1, 3), (0, 3, 2, 1), 1),
        ((0, 1, 3, 4, 2), (1, 3, 4, 2, 0), (0, 2, 3, 1, 4), 2),
        ((0, 1, 4, 3, 2), (1, 4, 0, 2, 3), (0, 1, 4, 3, 2), 2),
    ]:
        check(*data, rng)
    for k in (2, 3, 4):
        m = 3 * k
        h = perm(m, list(range(2 * k)))
        z = perm(m, *[(2 * i + 1, 2 * k + i) for i in range(k)])
        l = perm(m, *[(2 * i, 2 * k + i) for i in range(k)])
        check(mul(h, inv(z)), z, l, m, rng)
    print(
        "Maximum-cycle trees, signed products, primitive word and group substitutions verified."
    )


if __name__ == "__main__":
    main()
