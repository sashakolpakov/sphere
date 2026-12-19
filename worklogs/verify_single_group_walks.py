"""Check first returns in the three-layer action and in the four-colour mother."""

from random import Random

from verify_all_commuting_registers import based, invariants
from verify_five_directed_returns import parts, plane
from verify_individual_cycle_thinning import rotations
from verify_uniform_eight_cycle import eliminate, inv, mul, transitive


def tables(t, p, q):
    assert transitive(t, p, q)
    n = len(t)
    h = tuple((i + n) % (3 * n) for i in range(3 * n))
    u = p + tuple(n + i for i in q) + tuple(range(2 * n, 3 * n))
    big = tuple(i + j * n for j in range(3) for i in t)
    left = mul(u, big)
    assert mul(h, big) == mul(big, h)
    assert mul(left, h, inv(left)) == mul(u, h, inv(u))
    # Action (h,L,U) read in traversal order.
    double = based(
        (h, left, u), [(1,), (2,), (3,), (-1, -2, 1, 2), (-1, -2, 1, 2, -3, -1, 3, 1)]
    )
    four = based((t, p, q), [(1,), (2,), (3,), (1, 2), (1, 3), (-2, 3)])
    return four, double


def normalize(vertices, edges, rows, orders):
    # All graph edges directed from left to right. Alternating lists
    # start with a positive edge. Slots name all edge occurrences.
    p, q = [], []
    labels = []
    for row in rows:
        a = len(labels)
        assert len(row) % 2 == 0 and row
        labels.extend(row)
        for i in range(len(row)):
            j = a + i
            if i % 2:
                assert edges[row[i]][0] == edges[row[(i + 1) % len(row)]][0]
            else:
                assert edges[row[i]][1] == edges[row[i + 1]][1]
            p.append(a + (i - 1 if not i % 2 else (i + 1) % len(row)) % len(row))
            q.append(j + 1 if not i % 2 else j - 1)
    p, q = tuple(p), tuple(q)
    assert all(
        sorted(order) == [i for i, e in enumerate(labels) if e == k] and order
        for k, order in enumerate(orders)
    )
    assert len(orders) == len(edges)
    t = rotations(orders)
    for j, g in enumerate((p, q)):
        assert plane(inv(t), g)
        assert len(parts(t, g)) == len({e[j] for e in edges})
    assert len({v for edge in edges for v in edge}) == vertices
    return t, p, q


def single(words, orders):
    # Subdivide each letter through its own right vertex.
    edges = [(0, i // 2 + 1) for i in range(2 * len(orders))]
    rows = []
    occ = [[] for _ in edges]
    for w in words:
        row = []
        for x in w:
            a = 2 * (abs(x) - 1)
            slots = (a, a + 1) if x > 0 else (a + 1, a)
            row.extend(slots)
        rows.append(row)
    for i, k in enumerate(x for row in rows for x in row):
        occ[k].append(i)
    paired = []
    for j, order in enumerate(orders):
        paired.append([occ[2 * j][i] for i in order])
        paired.append([occ[2 * j + 1][i] for i in reversed(order)])
    return normalize(1 + len(orders), edges, rows, paired)


def old_squares():
    from verify_square_relations_seven_words import example

    n, d = 3, 3
    sq, omega = example(n, d)
    edges = [(i, n + j) for i in range(n) for j in range(d)]
    rows = [[i * d + c, j * d + c, j * d + b, i * d + b] for i, j, c, b in sq]
    orders = []
    for i in range(n):
        for c in range(d):
            e = i * d + c
            w = [4 * k + rows[k].index(e) for k in omega[i, c]]
            orders.append(w[::-1] if i == 1 else w)
    return normalize(n + d, edges, rows, orders)


def check(t, p, q, expected, kill=False):
    for factor, rows in zip((3, 9), tables(t, p, q), strict=True):
        n = factor * len(t)
        assert invariants(n, rows) == expected
        if kill:
            eliminate(rows, n)


def main():
    rng = Random(882)
    for n in range(2, 6):
        for _ in range(8):
            t, p, q = [tuple(rng.sample(range(n), n)) for _ in range(3)]
            if not transitive(t, p, q):
                continue
            a, b = tables(t, p, q)
            assert invariants(3 * n, a) == invariants(9 * n, b)
    print("General three-layer words and four-colour words agree in abelianization.")
    check(*old_squares(), (0, []), kill=True)
    tests = [
        ([[1, 1, 2], [1, 1, 1, 2, 2]], [[0, 2, 4, 1, 3], [0, 2, 1]], (0, [])),
        ([[1, 1, 1]], [[0, 1, 2]], (0, [3])),
        ([[1, 2, -1, -2]], [[0, 1], [0, 1]], (2, [])),
    ]
    for words, orders, ab in tests:
        assert invariants(len(orders), words) == ab
        check(*single(words, orders), ab, kill=ab == (0, []))
    print("Both based presentations eliminated on the square and two-power examples.")
    print("Cyclic order three and free rank two also checked.")
    try:
        single(tests[0][0], [[0, 1, 2, 3, 4], [0, 2, 1]])
    except AssertionError:
        pass
    else:
        raise AssertionError("bad rotations accepted")


if __name__ == "__main__":
    main()
