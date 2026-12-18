"""Check the paired thirteen-residue transport and its ordered potential relations."""

from itertools import permutations, product


def compose(*arrows):
    result = tuple(range(len(arrows[0])))
    for arrow in reversed(arrows):
        result = tuple(arrow[i] for i in result)
    return result


def inverse(arrow):
    result = [0] * len(arrow)
    for i, j in enumerate(arrow):
        result[j] = i
    return tuple(result)


B_BASE = tuple(3 * i % 13 for i in range(13))
U_BASE = tuple((9 * i + 1) % 13 for i in range(13))
BANKS = ((0,), (1, 3, 9), (2, 6, 5), (4, 12, 10), (7, 8, 11))
BANK = {slot: index for index, row in enumerate(BANKS) for slot in row}
PAIRS = ((0, 4), (1, 9), (10, 11), (2, 5), (6, 12), (3, 7))
SMALL_GROUP = list(permutations(range(3)))
MUL = [[SMALL_GROUP.index(compose(a, b)) for b in SMALL_GROUP] for a in SMALL_GROUP]
INV = [SMALL_GROUP.index(inverse(a)) for a in SMALL_GROUP]


def check(left, exchange):
    n = len(left)
    identity = tuple(range(n))
    d = compose(inverse(exchange), left)
    h = compose(d, exchange, inverse(d))
    assert compose(d, d) == compose(inverse(h), d, left)
    charts = (compose(d, left), identity, compose(d, exchange), d, inverse(exchange))
    count = 13 * n
    b = tuple(B_BASE[j // n] * n + j % n for j in range(count))
    s = list(range(count))
    u = list(range(count))
    chart_site = {}
    for i in range(n):
        for slot in range(13):
            physical = slot * n + charts[BANK[slot]][i]
            next_slot = U_BASE[slot]
            u[physical] = next_slot * n + charts[BANK[next_slot]][i]
            chart_site[physical] = (BANK[slot], i)
    for (source, target), transport in zip(PAIRS, (identity, left, identity, h, identity, identity)):
        for i, destination in enumerate(transport):
            x, y = source * n + i, target * n + destination
            s[x], s[y] = y, x
    c = compose(b, inverse(u))
    assert compose(u, u, u) == compose(c, c, c) == tuple(range(count))
    assert compose(s, u, s) == inverse(u)
    second = compose(b, s, inverse(b))
    visited = set()
    for i in range(n):
        site = 8 * n + i
        for step, residue in enumerate((8, 9, 1, 3, 7, 4, 0, 12, 6, 2, 5, 10, 11)):
            assert site // n == residue and site not in visited
            visited.add(site)
            site = (s if step % 2 else second)[site]
    assert len(visited) == count
    for i in range(n):
        # 1 -> 3 by B, 3 -> 2 by U, 2 -> 6 -> 5 by B, 5 -> 7 by U.
        site = u[b[b[u[b[n + i]]]]]
        assert site == 7 * n + inverse(exchange)[i]

    true_readings = 0
    for y in product(range(len(SMALL_GROUP)), repeat=n):
        x = [INV[y[exchange[i]]] for i in range(n)]
        compact = all(MUL[x[i]][x[d[i]]] == x[left[i]] for i in range(n))
        potentials = (
            [INV[y[left[i]]] for i in range(n)],
            [y[exchange[i]] for i in range(n)],
            [0] * n,
            [0] * n,
            y,
        )
        v = [0] * count
        for j, (bank, chart) in chart_site.items():
            v[j] = potentials[bank][chart]
        label = [MUL[INV[v[j]]][v[u[j]]] for j in range(count)]
        actual = all(label[s[u[j]]] == INV[label[j]] for j in range(count))
        assert actual == compact
        true_readings += actual
    return true_readings


def main():
    cases = readings = 0
    for n in range(1, 4):
        for left, exchange in product(permutations(range(n)), repeat=2):
            readings += check(left, exchange)
            cases += 1
    print(f"{cases} paired actions; {readings} valid S3-valued readings")


if __name__ == "__main__":
    main()
