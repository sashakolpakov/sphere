"""Test the half-size two-order construction on arbitrary and passing actions."""

from random import Random

from verify_five_directed_returns import orbits, plane, transitive
from verify_minimum_crossing_rank import balance, connect, flag_matchings, regina, trees
from verify_modular_interval_words import free, inverse
from verify_two_block_five_returns import nullity
from verify_uniform_eight_cycle import cycles, eliminate, inv, mul, perm


def generate(rng, names):
    red, blue = [], []
    for i in range(0, len(names), 2):
        a = red if names[i] != i else blue
        j = rng.randrange(len(a) + 1)
        a[j:j] = rng.sample([i, i + 1], 2)
    order = []
    while red or blue:
        order.append(
            (red if rng.randrange(len(red) + len(blue)) < len(red) else blue).pop()
        )
    return perm(len(order), tuple(order))


def integrate(p, r):
    w = []
    vals = {}
    i = 0
    while i not in vals:
        vals[i] = list(w)
        if r[i] != i:
            w = free(w + [(i // 2 + 1) * (-1 if i % 2 else 1)])
        i = p[i]
    assert not w and len(vals) == len(p)
    assert all(vals[i] == vals[p[r[i]]] for i in vals)
    return vals


def check(p, q, r, b, passing=False):
    m = len(p) // 2
    a, d, x = mul(p, r), mul(q, b), mul(r, b)
    assert cycles(a) + cycles(d) == m + 2 and plane(a, x) and plane(d, x)
    assert transitive(a, x) and transitive(d, x)
    u, v = integrate(p, r), integrate(q, b)
    e, g = orbits(a), orbits(d)
    rows, edges = [], [[1 + e[0]], [2 * m + 1 + g[0]]]
    for i in range(0, 2 * m, 2):
        j = x[i]
        l = free(inverse(u[i]) + u[j])
        t = free(inverse(v[i]) + v[j])
        blue = b[i] != i
        assert (t if blue else l) == [i // 2 + 1]
        order, keep = (p, r) if blue else (q, b)
        walk = []
        k = order[i]
        while k != j:
            if keep[k] != k:
                walk.append((k // 2 + 1) * (-1 if k % 2 else 1))
            k = order[k]
        assert free(walk) == (l if blue else t)
        rows.append([-1 - i // 2] + free(walk))
        edges.append([-1 - e[i], 1 + e[j], -1 - 2 * m - g[j], 1 + 2 * m + g[i]])
    defect = nullity((perm(m),), rows)
    assert defect == nullity((perm(4 * m),), edges) - 4 * m + cycles(a) + cycles(d)
    size = cycles(mul(inv(p), q, x))
    assert size == cycles(mul(inv(a), d))
    if not defect:
        assert transitive(a, d) and size <= m
        assert plane(a, d) == (size == m)
    if passing:
        assert not defect and size == m
        eliminate(rows, m)
    return a, d, x


def main():
    rng = Random(736)
    for m in range(1, 15):
        for i in range(m + 1):
            r = perm(2 * m, *[(j, j + 1) for j in range(0, 2 * i, 2)])
            b = perm(2 * m, *[(j, j + 1) for j in range(2 * i, 2 * m, 2)])
            check(generate(rng, r), generate(rng, r), r, b)
    for tri in (regina.Example3.threeSphere(), regina.Example3.simplicialSphere()):
        for _ in range(3):
            a, d, x = balance(*connect(*flag_matchings(tri)), rng)
            names = tuple(
                i for j in range(len(x)) if j < x[j] for i in rng.sample([j, x[j]], 2)
            )
            a, d, x = (mul(inv(names), s, names) for s in (a, d, x))
            ta = trees(a, d, x, rng)
            r = tuple(x[j] if j in ta else j for j in range(len(x)))
            b = mul(r, x)
            assert cycles(a) - 1 == tri.size() + tri.countVertices()
            assert check(mul(a, r), mul(d, b), r, b, True) == (a, d, x)
    print("Complementary trees, two full cycles and signed substitutions passed")


if __name__ == "__main__":
    main()
