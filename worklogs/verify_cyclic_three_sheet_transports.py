"""Check the cyclic transport lists, free substitutions and three-sheet readings."""

from random import Random

from verify_all_commuting_registers import based, invariants
from verify_single_group_walks import single
from verify_uniform_eight_cycle import inv, inverse, mul, perm, transitive


def plane(rows, orders):
    flat = [abs(x) for row in rows for x in row]
    local = []
    for i, order in enumerate(orders, 1):
        where = [j for j, x in enumerate(flat) if x == i]
        assert sorted(order) == where
        local.append([where.index(j) for j in order])
    single(rows, local)
    return rows


def system(s, kind):
    t = list(range(1, s + 1))
    r = [s + i for i in t]
    rows = [[a] for a in t]
    if kind == "third":
        rows += [
            [t[(i + 1) % s], t[(i + 2) % s], -t[(i + 1) % s], -t[i]] for i in range(s)
        ]
        orders = [
            [
                i,
                s + 4 * i + 3,
                s + 4 * ((i - 1) % s),
                s + 4 * ((i - 1) % s) + 2,
                s + 4 * ((i - 2) % s) + 1,
            ]
            for i in range(s)
        ]
    else:
        rows += [
            [t[i], t[(i + 1) % s], -r[0 if kind == "common" else i]] for i in range(s)
        ]
        orders = [[i, s + 3 * i, s + 3 * ((i - 1) % s) + 1] for i in range(s)]
        if kind == "common":
            orders.append([s + 3 * i + 2 for i in range(s)])
        else:
            rows += [[r[(i + 1) % s], -r[i]] for i in range(s)]
            orders += [
                [s + 3 * i + 2, 4 * s + 2 * i + 1, 4 * s + 2 * ((i - 1) % s)]
                for i in range(s)
            ]
    return plane(rows, orders)


def power(r):
    rows = [[1], [2], [2, 1] * r + [-2, -1] * r]
    a = [2 * i + 3 for i in range(r)]
    b = [2 * i + 2 for i in range(r)]
    alpha = [i + 2 * r for i in a]
    beta = [i + 2 * r for i in b]
    order = [index for i in range(r - 1) for index in (alpha[i], a[r - 2 - i])] + [
        alpha[-1]
    ]
    f = dict(zip(a[:-1], b[1:], strict=True)) | dict(zip(alpha, beta, strict=True))
    orders = [[0, *order[::-1], a[-1]], [1, b[0], *[f[q] for q in order[::-1]]]]
    return plane(rows, orders)


def reduce_word(word):
    # The cut matters here, so never reduce cyclically.
    data = []
    for x in word:
        if data and data[-1] == -x:
            data.pop()
        else:
            data.append(x)
    return data


def conjugate(p, w):
    return reduce_word(p + w + inverse(p))


def substitutions(s):
    # Old T and R as free letters, extended periodically across the cut.
    t = [[1 + i % s] for i in range(2 * s + 3)]
    r = [[s + 1 + i % s] for i in range(2 * s + 3)]
    p = [[]]
    for x in t:
        p.append(p[-1] + x)
    u = [conjugate(q, x) for q, x in zip(p[:-1], t, strict=True)]
    f = [conjugate(p[i], t[i] + t[i + 1] + inverse(r[i])) for i in range(2 * s + 2)]
    h = reduce_word([a for w in reversed(u[:s]) for a in w])
    assert h == p[s]
    for i in range(s + 2):
        assert u[i + s] == conjugate(h, u[i])
        assert f[i + s] == conjugate(h, f[i])
    for i in range(s):
        c = conjugate(inverse(p[i]), f[i])
        assert t[i] == conjugate(inverse(p[i]), u[i])
        assert r[i] == reduce_word(inverse(c) + t[i] + t[i + 1])
        assert conjugate(p[i + 1], r[i + 1] + inverse(r[i])) == reduce_word(
            inverse(f[i + 1]) + u[i + 2] + f[i] + inverse(u[i])
        )
        assert conjugate(p[i + 1], system_word(s, i)) == reduce_word(
            u[i + 2] + inverse(u[i])
        )


def system_word(s, i):
    return [1 + (i + 1) % s, 1 + (i + 2) % s, -1 - (i + 1) % s, -1 - i]


def specialize(r):
    a = [[1 + j] for j in range(r)]
    b = [[1 + r + j] for j in range(r)]
    k = [y + x for x, y in zip(a, b, strict=True)]
    h = [a for w in reversed(k) for a in w]
    a.append(conjugate(h, a[0]))
    b.append(conjugate(h, b[0]))
    k.append(conjugate(h, k[0]))
    for j in range(r):
        f = reduce_word(a[j + 1] + inverse(a[j]))
        assert reduce_word(b[j + 1] + f + inverse(b[j])) == reduce_word(
            k[j + 1] + inverse(k[j])
        )
    assert reduce_word(conjugate([2, 1] * r, [1]) + [-1]) == power(r)[-1]


def actual_lift(t, r):
    """Rebuild the 3sm-site X,Y tuple by its individual directed arrows."""
    s, m = len(t), len(t[0])
    n = s * m

    def step(g, drift):
        return tuple(m * ((i + drift) % s) + j for i, x in enumerate(g) for j in x)

    b = step([perm(m)] * s, 1)
    a = mul(inv(b), step(t, 1))
    c = inv(b)
    d = mul(inv(step(r, 2)), b)
    x = tuple(range(n, 2 * n)) + a + tuple(2 * n + i for i in b)
    y = tuple(range(2 * n, 3 * n)) + c + tuple(n + i for i in d)
    assert transitive(x, y)
    assert mul(b, a) == step(t, 1)
    assert mul(b, inv(d)) == step(r, 2)
    return x, y


def check_integral(rng, s, m):
    t = [tuple(rng.sample(range(m), m)) for _ in range(s)]
    t[0] = perm(m, list(range(m)))
    independent = [tuple(rng.sample(range(m), m)) for _ in range(s)]
    c = [mul(t[(i + 1) % s], t[i]) for i in range(s)]
    for kind, r, letters in (
        ("first", independent, t + independent),
        ("common", [independent[0]] * s, t + independent[:1]),
        ("third", c, t),
    ):
        actual = actual_lift(t, r)
        expanded = based(actual, [[1], [2, 1, -2, 1, 2]])
        compressed = based(letters, system(s, kind))
        assert invariants(6 * s * m, expanded) == invariants(
            len(letters) * m, compressed
        )


def main():
    for s in (1, 2, 3, 4, 7, 12):
        for kind in ("first", "common", "third"):
            system(s, kind)
        substitutions(s)
        specialize(s)
    rng = Random(5263)
    for s, m in ((1, 3), (2, 4), (3, 3), (4, 2), (5, 3)):
        check_integral(rng, s, m)
    print(
        "Verified three-sheet lifts, both end twists, power substitutions and rotations."
    )


if __name__ == "__main__":
    main()
