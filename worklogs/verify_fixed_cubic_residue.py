"""Check the fixed-residue reduction and the character bound over F_3."""

from random import Random

from verify_imprimitive_quartic_factors import clock, cycles, lift
from verify_opposite_quartic_conjugations import chain
from verify_quartic_rail_equation import inv
from verify_seven_residue_cubes import check


def check_clock(a, c, j):
    t = chain(c, inv(a))
    p = chain(a, c, inv(a))
    assert p[0] == 0 if t == clock(len(t)) else p[inv(a)[-1]] == inv(a)[-1]
    h = chain(inv(a), inv(j), a)
    u, v = chain(inv(t), h), chain(inv(t), j)
    d = chain(inv(p), u, p)
    z = chain(u, d, v, inv(d))
    f = chain(c, inv(a), inv(j), inv(a))
    g = chain(j, a, inv(c), a, j, a)
    ret = chain(
        a, c, inv(a), inv(j), inv(a), j, a, inv(c), a, j, a, c, inv(a), inv(j), a
    )
    assert chain(inv(a), ret, a) == chain(f, g, f)
    assert chain(inv(c), inv(a), z, a, c) == chain(f, f, g)
    rows = check(a, c, j)
    for i, row in enumerate(rows):
        r = a[inv(j)[i]]
        left = [a[p[i]] + 1, a[p[p[i]]] + 1]
        if i == inv(a)[-1]:
            left.pop(0)
        assert tuple(left + [-1 - a[a[r]], -1 - a[r]]) == row


def rank3(rows):
    pivots = {}
    for row in rows:
        x = [v % 3 for v in row]
        for i, v in enumerate(x):
            if not v:
                continue
            if i not in pivots:
                pivots[i] = [v * a % 3 for a in x]
                break
            x[:] = [(a - v * b) % 3 for a, b in zip(x, pivots[i])]
    return len(pivots)


def orbits(m, gens):
    seen = set()
    for root in range(m):
        if root in seen:
            continue
        colours = {root: 0}
        todo = [root]
        valid = True
        for i in todo:
            for g in gens:
                j = g[i]
                colour = (colours[i] + 1) % 3
                if j not in colours:
                    colours[j] = colour
                    todo.append(j)
                valid &= colour == colours[j]
        seen.update(todo)
        yield set(todo), valid


def check_residue(p, q, k, d):
    n = len(p)
    m = n // d
    h = chain(inv(q), inv(k), q)
    assert p == chain(q, clock(n)) and p[0] % d == 0

    def shifts(a):
        assert all(a[i] % d == a[i % d] % d for i in range(n))
        return [[b // d for b in a[i::d]] for i in range(d)]

    x = shifts(q)
    y = shifts(p)[0]
    b = sum(valid for _, valid in orbits(m, x))
    t = sum(len(c) == 3 for c in cycles(y))
    e = shifts(k) + shifts(h)
    components = [s for s, _ in orbits(m, e)]
    labels = []
    for s in components:
        labels.append([int(q[i] // d in s) - int(i // d in s) for i in range(n)])
    for s, _ in orbits(m, e + x):
        labels.append([int(i // d in s) for i in range(n)])
    assert rank3(labels) >= len(components) - b

    for z in labels:
        for i in range(n):
            assert z[i] == z[k[i]]
            assert (z[i] + z[q[i]] + z[q[q[i]]]) % 3 == 0
            if i % d:
                assert (z[i] + z[p[i]] + z[p[p[i]]]) % 3 == 0

    def eval_rows(z):
        return [
            z[p[i]] + z[p[p[i]]] - z[r] - z[q[r]]
            for i, r in enumerate(chain(inv(k), q))
        ]

    assert rank3(map(eval_rows, labels)) <= t
    actual = n - rank3(eval_rows([int(i == j) for i in range(n)]) for j in range(n))
    assert actual >= len(components) - b - t
    return actual, len(components), b, t


def check_lift(a, c, j):
    base = list(range(len(a)))
    ell = chain(c, inv(a))
    t = lift(clock(7), [base] * 6 + [ell])
    q = lift([0, 2, 5, 6, 3, 1, 4], [a] + [c] * 6)
    p = chain(q, t)
    k = lift([0, 1, 2, 3, 5, 6, 4], [j] + [base] * 6)

    def rename(z, start, step):
        order = [(start + i * step) % len(z) for i in range(len(z))]
        return chain(order, z, inv(order))

    states = []
    for s, r, l, start, step in [(p, q, k, 4, 1), (q, p, inv(k), 0, -1)]:
        args = [rename(z, start, step) for z in (s, r, l)]
        states.append(check_residue(*args, 7))
    return states


if __name__ == "__main__":
    a = [6, 1, 3, 5, 0, 2, 4]
    c = [1, 3, 5, 0, 2, 4, 6]
    j = [2, 1, 5, 3, 4, 0, 6]
    check_clock(a, c, j)
    p = chain(a, c, inv(a))
    s = check_residue(p, a, j, 1)
    fine = check_lift(a, c, j)
    repeated = check_lift(a, c, list(range(7)))
    print(s, fine, repeated)
    assert s[0] == 1 and all(z[0] == 1 for z in fine)
    assert all(z[0] > 1 for z in repeated)
    rng = Random(20261218)

    def cubes(n):
        ans = list(range(n))
        v = rng.sample(ans, n)
        for i in range(2, n, 3):
            r, s, t = v[i - 2 : i + 1]
            ans[r], ans[s], ans[t] = s, t, r
        return ans

    for m in range(1, 22):
        for _ in range(8):
            check_clock(cubes(m), cubes(m - 1) + [m - 1], rng.sample(range(m), m))
    print("Checked the two clocks and word substitution in 168 further systems.")
