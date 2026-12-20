"""Dual coefficient orbits, commutation labels and the tree inverse."""

from itertools import permutations, product
from random import Random

from verify_all_commuting_registers import invariants
from verify_commuting_tree_slope import ONE, S3, compose, word
from verify_five_directed_returns import orbits, parts
from verify_three_coefficients_free_mother import positive, power
from verify_uniform_eight_cycle import cycles, inv, inverse, mul


def edges(z, a, b, k):
    m = len(z)
    org = orbits(k)
    zo, ao, bo = map(orbits, (z, a, b))
    primal = [(org[i], org[z[i]]) for i in range(m)] + [
        (org[z[i]], org[z[a[i]]]) for i in range(m)
    ]
    dual = [(zo[i], 2 * m + bo[i]) for i in range(m)] + [
        (m + ao[i], 2 * m + bo[i]) for i in range(m)
    ]
    return primal, dual


def tree(edge_list, candidates):
    v = {i: i for edge in edge_list for i in edge}
    used = []
    for j in candidates:
        x, y = map(v.get, edge_list[j])
        if x != y:
            used.append(j)
            v = {i: x if h == y else h for i, h in v.items()}
    assert len(set(v.values())) == 1
    return used


def reconstruct(primal, chosen, labels, k):
    known = {0: ONE}
    while True:
        before = len(known)
        for j in chosen:
            x, y = primal[j]
            if x in known:
                known[y] = compose(inv(labels[j]), known[x])
            if y in known:
                known[x] = compose(labels[j], known[y])
        if len(known) == before:
            break
    assert len(known) == cycles(k)
    assert known[0] == ONE
    for (x, y), value in zip(primal, labels, strict=True):
        assert value == compose(known[x], inv(known[y]))
    return [known[orbits(k)[i]] for i in range(len(k))]


def check(j, z, ell, rng):
    m = len(j)
    u = tuple((i + 1) % m for i in range(m))
    v = power(u, ell)
    w = mul(inv(j), u, inv(z))
    y = mul(v, w, inv(v))
    d = mul(inv(y), j, z)
    a = mul(inv(u), j, u)
    b = mul(inv(mul(z, v)), w, z, v)
    k = mul(z, a, inv(b))
    assert k == mul(inv(v), d, v)
    assert mul(y, v, z) == mul(v, inv(j), u)
    plane = cycles(z) + cycles(a) + cycles(b) + cycles(k) == 2 * m + 2
    assert plane == (cycles(j) + cycles(z) + cycles(y) + cycles(d) == 2 * m + 2)
    components = parts(z, a, b)
    dest = mul(inv(j), u)
    zv = mul(z, v)
    p_rows = [[z[i] + 1, -1 - dest[i]] for i in range(m)]
    comm = [p_rows[i] + [u[i] + 1] + inverse(p_rows[v[i]]) + [-1 - i] for i in range(m)]
    for comp in components:
        row = [x for i in comp for x in comm[i]]
        assert all(row.count(i) == row.count(-i) for i in range(1, m + 1))
    _, rows = positive(j, z, u, ell)
    assert invariants(m, comm)[0] >= len(components)
    assert invariants(m, rows)[0] >= len(components) - 1
    slope = [1] + inverse([x for i in range(ell) for x in p_rows[i % m]])
    assert invariants(m, comm + [slope]) == invariants(m, rows)
    good = plane and len(components) == 1
    if good:
        primal, dual = edges(z, a, b, k)
        chosen = tree(primal, rng.sample(range(2 * m), 2 * m))
        rest = sorted(set(range(2 * m)) - set(chosen))
        assert tree(dual, rest) == rest
        f = {min(o): rng.choice(S3) for o in parts(k)}
        f[0] = ONE
        labels = [compose(f[x], inv(f[y])) for x, y in primal]
        assert reconstruct(primal, chosen, labels, k) == [
            f[orbits(k)[i]] for i in range(m)
        ]
        t, s = labels[:m], labels[m:]
        assert all(word(t[i] for i in o) == ONE for o in parts(z))
        assert all(word(s[i] for i in o) == ONE for o in parts(a))
        assert all(word(compose(t[i], s[i]) for i in o) == ONE for o in parts(b))
    if m > 3:
        return
    solutions = set()
    for q in product(S3, repeat=m):
        p = tuple(compose(q[z[i]], inv(q[dest[i]])) for i in range(m))
        t = [compose(inv(q[i]), q[z[i]]) for i in range(m)]
        s = [compose(inv(q[dest[i]]), q[u[i]]) for i in range(m)]
        r = [compose(q[zv[i]], inv(q[zv[b[i]]])) for i in range(m)]
        assert all(r[i] == p[v[i]] for i in range(m))
        commutes = all(
            compose(p[i], q[u[i]]) == compose(q[i], p[v[i]]) for i in range(m)
        )
        assert commutes == all(compose(t[i], s[i]) == r[i] for i in range(m))
        if not commutes:
            continue
        if good:
            f = reconstruct(primal, chosen, t + s, k)
            assert all(r[i] == compose(f[i], inv(f[b[i]])) for i in range(m))
        if q[0] == word(p[h % m] for h in range(ell)):
            for i in range(m):
                assert q[i] == word(p[(i + h) % m] for h in range(ell))
            assert p not in solutions
            solutions.add(p)

    def evaluate(p, row):
        return word(p[i - 1] if i > 0 else inv(p[-i - 1]) for i in row)

    assert solutions == {
        p for p in product(S3, repeat=m) if all(evaluate(p, row) == ONE for row in rows)
    }


def main():
    rng = Random(58414)
    # Plane and transitive on the original side, disconnected on the dual.
    check((0, 1, 3, 2), (1, 2, 0, 3), 1, rng)
    # Every site is a separate K cycle.
    for m in (5, 9):
        check(tuple((i + (m + 1) // 2) % m for i in range(m)), tuple(range(m)), 3, rng)
    for m in range(1, 4):
        for j in permutations(range(m)):
            for z in permutations(range(m)):
                for ell in (1, 2, m + 1):
                    check(j, z, ell, rng)
    for m in (4, 6, 9, 11):
        cycle = tuple((i + 1) % m for i in range(m))
        for _ in range(30):
            j, z = (tuple(rng.sample(range(m), m)) for _ in range(2))
            check(j, z, rng.randrange(1, 2 * m + 1), rng)
        for exponent in (0, 1, 2, m - 1):
            check(
                power(cycle, exponent),
                power(cycle, 1 - exponent if exponent <= 1 else m + 1 - exponent),
                m + 1,
                rng,
            )
    print(
        "Dual permutations, dimension bounds, tree reconstruction and label equations verified."
    )


if __name__ == "__main__":
    main()
