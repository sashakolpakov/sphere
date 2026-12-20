"""Check the commuting extension, its two sides, and an integral choice of small slopes."""

from random import Random

from verify_five_directed_returns import parts
from verify_independent_lattice_words import tour
from verify_uniform_eight_cycle import cycles, inv, inverse, mul, perm, transitive


def presentation(k, l, alpha, beta):
    m = len(k)
    assert mul(k, l) == mul(l, k)
    # Letters h, l and y in successive blocks. Ports are numbered in traversal order.
    words = []

    def h(i):
        return i + 1

    def t(i):
        return m + i + 1

    def y(i):
        return 2 * m + i + 1

    for i in range(m):
        words.extend(
            [
                [h(i), t(k[i]), -h(l[i]), -t(i)],
                [h(i), y(i)],
                [t(i), y(alpha[i]), y(beta[i])],
            ]
        )
    return words


def turns(k, l, alpha, beta):
    m = len(k)
    a = mul(k, alpha, inv(l))
    b = mul(k, beta, inv(alpha))
    visible = cycles(a) + cycles(beta) + cycles(mul(b, inv(a))) + cycles(mul(b, beta))
    words = presentation(k, l, alpha, beta)
    matrix = {}
    t = []
    for word in words:
        start = len(t)
        for x in word:
            j = len(t)
            matrix[x, j // 2 % 9] = j
            matrix[-x, j // 2 % 9] = j + 1
            t.extend([j - 1, j + 2])
        t[start], t[-1] = len(t) - 1, start
    rotation = [-1] * len(t)
    for i in range(1, 3 * m + 1):
        order = (2, 4, 0) if i <= m else (3, 6, 1) if i <= 2 * m else (8, 7, 5)
        for e in (1, -1):
            ports = [matrix[e * i, j] for j in order[::e]]
            for x, y in zip(ports, ports[1:] + ports[:1]):
                rotation[x] = y
    assert len(parts(t, rotation)) == len(parts(a, b, beta))
    circuits = parts(mul(rotation, t))
    assert len(circuits) == m + visible
    for i in range(m):
        assert any(matrix[i + 1, 2] in o and len(o) == 4 for o in circuits)
    return visible


def example():
    # Three layers on 29 names, followed by the two active and two inactive copies.
    m = 29
    u = perm(m, *(tuple(range(i, i + 3)) for i in range(0, 24, 3)))
    v = perm(
        m,
        (0, 3),
        (1, 7),
        (2, 11),
        (4, 10),
        (5, 8),
        (6, 9),
        (12, 27),
        (13, 14),
        (15, 26),
        (16, 17),
        (18, 20),
        (19, 25),
        (21, 23),
        (22, 24),
    )
    w = perm(
        m,
        (0, 28),
        (1, 2),
        (3, 27),
        (4, 5),
        (6, 8),
        (7, 26),
        (9, 11),
        (10, 25),
        (12, 15),
        (13, 19),
        (14, 23),
        (16, 22),
        (17, 20),
        (18, 21),
    )
    x, y = mul(u, w), mul(v, u)
    z = mul(y, u, inv(y))
    tau = x + tuple(i + m for i in y) + tuple(i + 2 * m for i in z)
    clock = tuple(range(m, 3 * m)) + mul(w, v)
    assert cycles(clock) == 1
    p = mul(u, perm(m, (1, 2), (14, 23)), inv(u))
    swap = p + tuple(range(2 * m, 3 * m)) + tuple(range(m, 2 * m))
    t = mul(tau, clock)
    n = len(t)
    assert mul(t, t, t) == mul(tau, tau, tau) == perm(n)
    f = mul(clock, swap)
    g = mul(inv(t), swap, t, inv(clock))

    def blocks(*args):
        return tuple(n * j + i for j, h in args for i in h)

    one = perm(n)
    a = blocks((0, f), (2, one), (1, one), (3, one))
    beta = blocks((3, one), (1, g), (2, one), (0, one))
    k = blocks((1, tau), (0, inv(tau)), (2, one), (3, one))
    l = blocks((1, one), (0, tau), (2, mul(tau, swap)), (3, mul(clock, g, tau)))
    alpha = mul(k, a, l)
    b = mul(k, beta, inv(alpha))
    assert transitive(a, b, beta)
    assert turns(k, l, alpha, beta) == 8 * n + 2
    return k, l, alpha, beta


def slopes():
    return {
        2: (0, 1),
        5: (1, -1),
        7: (1, 1),
        12: (0, 1),
        18: (1, 2),
        20: (0, 1),
        21: (1, 1),
        22: (1, 1),
        24: (0, 1),
        30: (0, 1),
        35: (0, 1),
        41: (0, 1),
        43: (1, -1),
        44: (1, 1),
        50: (0, 1),
        54: (0, 1),
        58: (0, 1),
        72: (1, -1),
        74: (1, -1),
        76: (0, 1),
        78: (0, 1),
        79: (1, 1),
        80: (0, 1),
        86: (1, -1),
    }


def full(k, l, alpha, beta, choices, omit=False):
    rows = []
    labels = [[1 + beta[i], 1 + alpha[i]] for i in range(len(k))]
    groups = parts(l)
    for o in groups:
        for i in o[:-1] if omit else o:
            rows.append([1 + i] + labels[k[i]] + [-1 - l[i]] + inverse(labels[i]))
    total = 0
    back = inv(l)
    for j, o in enumerate(groups):
        i = o[0]
        moved = k[i] != i
        a, b = choices.get(j, (1, 0))
        d = len(o) // (2 if moved else 1)
        p, q = (2 if moved else 1) * a - d * b, d * b
        assert tour(k, l, i, p, q) is not None
        total += abs(p) + abs(q)
        row = []
        for _ in range(abs(p)):
            if p < 0:
                i = k[i]
            row.append((i + 1) * (1 if p > 0 else -1))
            if p > 0:
                i = k[i]
        for _ in range(abs(q)):
            if q < 0:
                i = back[i]
                row.extend(inverse(labels[i]))
            else:
                row.extend(labels[i])
                i = l[i]
        assert i == o[0]
        rows.append(row)
    return rows, total


def unimodular(rows):
    # Fraction-free elimination with row swaps, retaining the absolute determinant.
    n = len(rows)
    a = [[0] * n for _ in rows]
    for i, w in enumerate(rows):
        for t in w:
            a[i][abs(t) - 1] += 1 if t > 0 else -1
    prev = 1
    for i in range(n):
        j = next(t for t in range(i, n) if a[t][i])
        a[i], a[j] = a[j], a[i]
        pivot = a[i][i]
        for j in range(i + 1, n):
            b = a[j][i]
            if not b and pivot == prev:
                continue
            a[j][i + 1 :] = [
                (pivot * x - b * y) // prev
                for x, y in zip(a[j][i + 1 :], a[i][i + 1 :])
            ]
        prev = pivot
    assert abs(prev) == 1


def check_quotient(data):
    values = {
        "03241": [
            11,
            26,
            27,
            32,
            36,
            38,
            58,
            59,
            64,
            90,
            93,
            98,
            116,
            118,
            125,
            145,
            147,
            154,
        ],
        "04213": [
            4,
            6,
            25,
            34,
            37,
            39,
            62,
            63,
            66,
            91,
            95,
            97,
            120,
            121,
            126,
            149,
            150,
            155,
        ],
        "10324": [181, 182],
        "14302": [7, 73],
        "23140": [22, 55, 74, 75, 132, 133, 142, 278, 279, 283, 305, 335],
        "30421": [113, 160],
        "31402": [200],
        "42013": [44, 46, 104, 131, 161, 171],
    }
    one = perm(5)
    x = [one] * len(data[0])
    for s, names in values.items():
        for i in names:
            x[i] = tuple(map(int, s))
    rows, _ = full(*data, slopes())
    for word in rows:
        assert mul(*(x[t - 1] if t > 0 else inv(x[-1 - t]) for t in word), one) == one
    gens = set(x)
    assert all(cycles(t) % 2 == 1 for t in gens)
    orbit = {one}
    work = [one]
    for g in work:
        for a in gens:
            h = mul(g, a)
            if h not in orbit:
                orbit.add(h)
                work.append(h)
    assert len(orbit) == 60
    from verify_uniform_eight_cycle import eliminate

    both, _ = full(*data, {})
    other, _ = full(*data, dict.fromkeys(range(87), (0, 1)))
    eliminate(both + other[-87:], 348)


if __name__ == "__main__":
    rng = Random(73021)
    for d in range(1, 8):
        for e in range(1, 6):
            m = d * e
            k = tuple(i * d + (j + 1) % d for i in range(e) for j in range(d))
            l = tuple((i + d) % m for i in range(m))
            for _ in range(3):
                turns(
                    k, l, tuple(rng.sample(range(m), m)), tuple(rng.sample(range(m), m))
                )
    data = example()
    rows, cost = full(*data, slopes(), True)
    assert cost == 221 and len(rows) == 348
    assert len(parts(data[0], data[1])) == 87
    unimodular(rows)
    check_quotient(data)
    print(
        "105 turn tests and a unimodular system on 348 names with 87 primitive choices and an A5 quotient passed."
    )
