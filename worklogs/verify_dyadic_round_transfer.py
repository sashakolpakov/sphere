"""Check the arbitrary insertion transfer on one start at a time."""

from random import Random

from verify_four_positions_per_site import inserted, inverse, metric, mul
from verify_two_order_crossing_price import random_basis


def count(m, tau):
    width = 1 << (tau - m + 1)
    return (1 << (m - 1)) * ((width - 1) // (2 * m))


def check(m, tau, rng):
    n = 1 << tau
    width = 1 << (tau - m + 1)
    marks = [{} for _ in range(m)]
    expected = {}
    rounds = []
    inventory = queries = 0
    private = 0
    for a in range(0, n, width):
        for b in range(a + 2 * m, a + width, 2 * m):
            columns = list(range(b, b - 2 * m, -1))
            u = rng.sample(range(1, m + 1), m)
            p = [[private + 1 + i] for i in range(m)] + [[]]
            private += m
            w = [
                [(1 if x > 0 else -1) * (abs(x) + private) for x in word]
                for word in random_basis(m, rng)
            ]
            private += m
            prefixes = inserted([j - 1 for j in u], [w[j - 1] for j in u])[0]
            first = {}
            second = {}
            for s, j in zip(reversed(range(m)), columns[:m], strict=True):
                marks[s][j] = first[s] = mul(inverse(p[s]), p[s + 1])
                expected[j] = inverse(p[s + 1])
            for t, j in enumerate(columns[m:]):
                s = m - u[t]
                marks[s][j] = second[s] = mul(
                    inverse(p[s]), inverse(w[u[t] - 1]), p[s + 1]
                )
                expected[j] = mul(inverse(p[s + 1]), inverse(prefixes[t]))
            recovered = [[] for _ in range(m + 1)]
            for s in reversed(range(m)):
                recovered[s] = mul(recovered[s + 1], inverse(first[s]))
                assert mul(p[s + 1], inverse(second[s]), inverse(p[s])) == w[m - s - 1]
            assert recovered == p
            rounds.append((columns, u))
            inventory += 4 * m + metric(w)
            queries += 4 * m + metric(prefixes)
    assert len(rounds) == count(m, tau)
    assert sum(metric(field.values()) for field in marks) <= inventory
    where = {}
    fields = []
    # Each fine slot stores the endpoint label of its half-open interval.
    for s in range(m):
        gap = n >> s
        row = []
        for j in range(n, 0, -1):
            if j % gap == 0:
                private += 1
                label = [private] if (j // gap) % 2 else []
            elif j in marks[s]:
                assert j not in where
                where[j] = s
                label = marks[s][j]
            row.append(label)
        fields.append(row[::-1])
    for columns, u in rounds:
        assert [m - where[j] for j in columns[m:]] == u
    leaves = [[] for _ in range(n)]
    for s in range(m, tau + 1):
        gap = n >> s
        row = [[] for _ in range(n)]
        for a in range(0, n, 2 * gap):
            private += 1
            z = [private]
            parent = leaves[a]
            for k in range(a, a + gap):
                assert leaves[k] == parent
                row[k] = mul(inverse(parent), z)
                leaves[k] = z
        fields.append(row)
    price = 0
    for k in range(n):
        assert mul(*(row[k] for row in fields[m:])) == leaves[k]
    for j, s in where.items():
        product = mul(*(row[j - 1] for row in fields[s + 1 :]))
        assert product == mul(expected[j], leaves[j - 1])
        price += len(product)
    assert price <= queries


if __name__ == "__main__":
    random = Random(215429)
    for size in range(2, 32):
        d = 4 * size
        total = sum(
            (1 << (d - tau - 1)) * count(size, tau) for tau in range(2 * size, d)
        )
        assert (1 << (d - 2)) <= total <= (1 << (d - 1))
    for size in range(2, 6):
        for depth in (2 * size, 2 * size + 1):
            check(size, depth, random)
    print("Dyadic rounds, recovery, both inventories and ordered suffixes passed.")
