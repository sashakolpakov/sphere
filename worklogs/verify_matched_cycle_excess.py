"""Check extra link components, mate differences, and primal and dual dart forests."""

from collections import defaultdict

from verify_matched_cycle_exchanges import binary_defect
from verify_minimum_column_permutations import paths
from verify_mixed_column_exchange_rank import (
    build,
    contacts,
    cycles,
    inv,
    mul,
    perm,
    rank,
    visits,
)
from verify_uniform_eight_cycle import transitive


def ids(p):
    label = {}
    for i in range(len(p)):
        j = i
        while j not in label:
            label[j] = i
            j = p[j]
    return label


def forest(p, edges):
    v = ids(p)
    chosen = []
    unused = []
    parent = {}

    def root(i):
        while i in parent:
            i = parent[i]
        return i

    for x, y in edges:
        u, w = root(v[x]), root(v[y])
        if u != w:
            parent[u] = w
            chosen.append((x, y))
        else:
            unused.append((x, y))
    return chosen, unused


def darts(p, edges, after):
    # Edges are in chronological order of left multiplication.
    if not edges:
        assert cycles(p) == after
        return 0
    where = defaultdict(list)
    for i, (x, y) in enumerate(edges):
        where[x].append(2 * i)
        where[y].append(2 * i + 1)
    n = 2 * len(edges)
    turns = []
    for i in set(ids(p).values()):
        row = where[i].copy()
        j = p[i]
        while j != i:
            row.extend(where[j])
            j = p[j]
        if row:
            turns.append(row)
    initial = perm(n, *turns)
    swaps = [(i, i + 1) for i in range(0, n, 2)]
    final = mul(perm(n, *swaps), initial)
    assert cycles(final) + cycles(p) - len(turns) == after
    tree, rest = forest(initial, swaps)
    collapsed = mul(perm(n, *tree), initial)
    dual, special = forest(final, rest)
    known = mul(perm(n, *special), collapsed)
    assert cycles(known) == cycles(collapsed)
    assert cycles(final) == cycles(known) + len(dual)
    assert len(special) % 2 == 0
    return len(special) // 2


def prepare(pairs):
    names, cols, order = build(pairs)
    size = len(names)
    n = len(cols[0])
    p, q = inv(cols[1]), inv(cols[2])
    a, c, d = mul(p, p, inv(q)), mul(q, q, inv(p)), mul(p, q)
    va, vb = visits(names, order, p, a)
    va[n - 1] = vb[0] = 0
    red, letters, slots = contacts(names, cols, p, q, c, d)

    def verify(tau):
        paths_by_column = list(map(paths, tau))
        steps = [(x, y, j) for j, row in enumerate(paths_by_column) for x, y in row]
        extra = len(steps) - size
        columns = [mul(col, t) for col, t in zip(cols, tau)]
        if binary_defect(columns):
            return
        x, y, z = columns
        pp, qq = mul(x, inv(y)), mul(x, inv(z))
        aa, cc = mul(pp, pp, inv(qq)), mul(qq, qq, inv(pp))
        if not transitive(aa, cc):
            return
        ca, cb, cd = cycles(aa), cycles(cc), cycles(mul(aa, cc))
        if ca + cb + cd != n + 2:
            return
        assert extra >= 0
        assert rank((red.get(x), red.get(y)) for x, y, j in steps) == size
        assert (
            rank(
                (letters.get(cols[j][x]), letters.get(cols[j][y])) for x, y, j in steps
            )
            == size
        )
        arcs = [e for x, y, j in steps for e in zip(slots[x, j], slots[y, j])]
        assert 2 * size <= rank(arcs) <= 2 * len(steps)
        e0, e1, e2 = paths_by_column

        def shift(g, row):
            return [(g[u], g[v]) for u, v in row]

        special = darts(a, shift(p, e1 + e0[::-1]) + e1 + e2[::-1], ca)
        special += darts(c, shift(q, e2 + e0[::-1]) + e2 + e1[::-1], cb)
        special += darts(d, shift(p, e2 + e0[::-1]) + e1 + e0[::-1], cd)
        assert special <= 2 * extra

        links = []
        fresh = []
        J = []
        symbols = set(range(2 * size))
        for i, (x, y, j) in enumerate(steps):
            ends = []
            names_actual = []
            names_fresh = []
            for h, k in enumerate((x, y)):
                actual = red.get(k, letters.get(cols[j][k]))
                root = ("root", i, h)
                ends.append(actual if actual is not None else root)
                first, last = va[k], vb[p[k]]
                names_a = ((last,), (first, last), (first,))[j]
                other = ((first, first, last), (first, first), (first, first, last))[j]
                terms = names_a + tuple(
                    a if b is None else b for b, a in zip(slots[k, j], other)
                )
                names_actual.append(terms)
                if actual is None:
                    assert len(set(terms)) == 1
                    terms = (root,) * 4
                names_fresh.append(terms)
            links.extend(zip(*names_actual))
            if all(isinstance(v, tuple) for v in ends):
                continue
            J.append(ends)
            symbols.update(v for v in ends if isinstance(v, tuple))
            fresh.extend(zip(*names_fresh))
        assert rank(links + pairs) - rank(links) <= extra
        anchors = [(v, "*") for v in symbols]
        b = rank(fresh + anchors) - rank(fresh)
        total = len(symbols) - size - rank(J)
        assert 0 <= b - total <= 5 * extra
        return extra, special, b - total

    return verify


if __name__ == "__main__":
    test = prepare([(0, 2), (1, 3)])
    base = [perm(49), perm(49), perm(49, (33, 3), (23, 41))]
    assert test(base) == (0, 0, 0)
    # Includes an inactive pair of ends, a step at the extra site, and
    # coefficient graphs needing nonempty lists of exceptional darts.
    for changes, excess, special in [
        ([(0, 12, 14)], 1, 0),
        ([(0, 27, 4)], 1, 0),
        ([(2, 32, 9)], 1, 1),
        ([(0, 5, 48), (2, 35, 9)], 2, 1),
        ([(1, 13, 41)], 1, 1),
        ([(2, 15, 6), (1, 1, 9)], 2, 2),
        ([(1, 43, 34), (2, 33, 38), (0, 17, 20)], 3, 2),
    ]:
        tau = base.copy()
        for j, x, y in changes:
            tau[j] = mul(tau[j], perm(49, (x, y)))
        assert test(tau) == (excess, special, 0)
    print("Excess rank, dart forests and name bounds passed.")
