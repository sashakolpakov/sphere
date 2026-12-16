"""Check the relative packet-reordering moves and literal erasure of idle bigons."""

from itertools import permutations

from verify_clock_cycle_substitution import cycles
from verify_dyadic_dispatch import Array, Read


def circle_on(order, n):
    perm = list(range(n))
    for x, y in zip(order, order[1:] + order[:1]):
        perm[x] = y
    return perm


def state(a, b):
    """On alternating seam sites, p_i -> q_(alpha^-1 A(i)), q_j -> p_(B alpha(j))."""
    g = len(a)
    return ([g + (a[i] - 1) % g for i in range(g)] +
            [b[(j+1) % g] for j in range(g)])


def erase_token(data, row_id, template, first_name):
    """Remove one aligned whole bigon on the successor side of its template."""
    row = data.rows[row_id]
    start = next(i for i, s in enumerate(row) if data.names[s] == first_name)
    row[:] = row[start:] + row[:start]
    for fixed, site in zip(template, row[:2], strict=True):
        name = data.names[fixed]
        assert data.names[site] == name
        rotation = data.orders[name]
        assert rotation[(rotation.index(fixed) + 1) % len(rotation)] == site
        rotation.remove(site)
    del row[:2]


def check(beta):
    g = len(beta)
    initial = state(circle_on(list(range(g)), g), list(range(g)))
    full, = cycles(initial)
    packets = [[i, g+(i-1) % g] for i in range(g)]
    midpoint = state(list(range(g)), list(range(g)))
    assert {tuple(row) for row in cycles(midpoint)} == {tuple(row) for row in packets}

    daughters = []
    before = initial
    for i in range(1, g):
        p = i - 1
        a = circle_on(list(range(p, g)), g)
        b = circle_on([j for j in beta if j <= i], g)
        mid = state(a, b)
        assert sum(x != y for x,y in zip(before, mid)) == 2
        mid_cycles = cycles(mid)
        assert len(mid_cycles) == 2
        row, = [word for word in mid_cycles if p in word]
        k = row.index(p)
        row = row[k:] + row[:k]
        assert row[:2] == [p, g+(i-1) % g]
        idle = row[2::2]
        assert all(j < p for j in idle)
        assert row[2:] == [s for j in idle for s in packets[j]]
        daughters.append((row, idle))
        before = state(circle_on(list(range(i, g)), g), b)
        assert sum(x != y for x,y in zip(mid, before)) == 2
        assert len(cycles(before)) == 1
    assert before == state(list(range(g)), circle_on(beta, g))

    # First-arm midpoint templates, followed in reverse transfer order by daughters.
    rows = [full] + packets + [row for row, _ in reversed(daughters)]
    data = Array([Read('', (), [], row) for row in rows])
    data.permutations()
    for k, (_, idle) in enumerate(reversed(daughters), g+1):
        for j in idle:
            erase_token(data, k, data.rows[j+1], j)
        i = 2*g-k
        assert [data.names[s] for s in data.rows[k]] == [i-1, g+(i-1) % g]
    data.permutations()
    assert sum(map(len, data.rows)) == 6*g-2
    return sum(map(len, rows))


if __name__ == '__main__':
    for g in range(2, 9):
        raw = [check([0, *order]) for order in permutations(range(1, g))]
        print(g, 'cyclic orders', len(raw), 'maximum raw', max(raw), 'compressed', 6*g-2)
