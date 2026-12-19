"""Check minimal changes when paths in the three column permutations overlap."""

from random import Random

from verify_matched_cycle_exchanges import binary_defect
from verify_mixed_column_exchange_rank import (
    build,
    contacts,
    counts,
    cycles,
    inv,
    mul,
    perm,
    rank,
)


def paths(tau):
    edges = []
    used = set()
    for v in range(len(tau)):
        if v in used:
            continue
        x = v
        used.add(x)
        while tau[x] != v:
            y = tau[x]
            used.add(y)
            edges.append((x, y))
            x = y
    return edges


def check(pairs):
    names, cols, _ = build(pairs)
    m, n = len(pairs), len(cols[0])
    p, q = inv(cols[1]), inv(cols[2])
    a, c, d = mul(p, p, inv(q)), mul(q, q, inv(p)), mul(p, q)
    red, letters, sites = contacts(names, cols, p, q, c, d)
    identity = perm(n)

    def trial(changes, passing=False):
        tau = [identity] * 3
        for j, row_cycle in changes:
            tau[j] = mul(tau[j], perm(n, row_cycle))
        edges = []
        for j, s in enumerate(tau):
            path = paths(s)
            assert len(path) == n - cycles(s)
            assert mul(identity, *(perm(n, e) for e in path)) == s
            assert len({x for x, y in path}) == len({y for x, y in path}) == len(path)
            edges.extend((x, y, j) for x, y in path)
        assert len(edges) <= m
        columns = [mul(col, t) for col, t in zip(cols, tau)]
        trees = (
            rank((red.get(x), red.get(y)) for x, y, j in edges) == m
            and rank(
                (letters.get(cols[j][x]), letters.get(cols[j][y])) for x, y, j in edges
            )
            == m
        )
        assert trees == (binary_defect(columns) == 0)
        if passing:
            assert trees
        if not trees:
            return
        x, y, z = tau
        f, g, h = counts(columns)
        assert (f, g, h) == (
            cycles(mul(z, inv(y), p, x, inv(y), inv(p), a)),
            cycles(mul(y, inv(z), q, x, inv(z), inv(q), c)),
            cycles(mul(x, inv(y), p, x, inv(z), inv(p), d)),
        )
        arcs = [uv for x, y, j in edges for uv in zip(sites[x, j], sites[y, j])]
        assert rank(arcs) >= 2 * m
        if passing:
            assert f + g + h == n + 2
        if f + g + h == n + 2:
            assert f == 1 + m + sum(j == 1 for x, y, j in edges)
            assert rank(arcs) == 2 * m
        # Shortening at either end preserves every remaining path edge.
        while edges:
            degrees = {i: 0 for i in range(m)}
            for x, y, j in edges:
                for u in (x, y):
                    if u in red:
                        degrees[red[u]] += 1
            leaf = next(i for i in degrees if degrees[i] == 1)
            e = next(e for e in edges if leaf in map(red.get, e[:2]))
            edges.remove(e)
            x, y, j = e
            child = x if red.get(x) == leaf else y
            start = inv(tau[j])[child]
            tau[j] = mul(tau[j], perm(n, (start, child)))
            assert set(paths(tau[j])) == {(u, v) for u, v, k in edges if j == k}
            assert tau[j][child] == child
        assert tau == [identity] * 3

    return trial


if __name__ == "__main__":
    trial = check([(0, 2), (1, 3)])
    for j, k, a, b, c in [
        (0, 0, 0, 5, 17),
        (0, 1, 0, 5, 17),
        (0, 2, 3, 17, 33),
        (1, 1, 0, 6, 22),
        (1, 2, 5, 17, 9),
    ]:
        trial([(j, (a, b)), (k, (b, c))], passing=True)
    rng = Random(123)
    for d in (2, 4, 6):
        trial = check([(i, i + d) for i in range(d)])
        for col, pair in enumerate([(5, 10), (8, 19), (6, 11)]):
            rows = [12 * i + rng.choice(pair) for i in range(d)]
            trial([(col, (0, *rows))])
            trial([(col, (*rows,))])
        for _ in range(40):
            trial(
                [(rng.randrange(3), rng.sample(range(24 * d + 1), 2)) for i in range(d)]
            )
    print("Directed paths, shortening, overlapping rows and coefficient ranks passed.")
