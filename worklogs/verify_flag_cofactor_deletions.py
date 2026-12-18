"""Exact arithmetic for the flag-mother bound and local-colour decoding."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from random import Random


def check_constants():
    scale = 909720
    weights = (13526, 11300, 2530, 1092, 889, 0, 1805)
    assert all(a >= 0 for a in weights) and 30 * weights[0] <= scale

    def gap(d, r):
        w = (r >= 3) - max(0, d - 3) * (r == 1)
        correction = sum(
            a * (d - 2 * r if r <= t else -t - 1) for t, a in enumerate(weights, 1)
        )
        return (
            291028
            + 6106 * d
            - F(2 * scale, (r + 1) * (r + 2))
            + 2 * correction
            + 2 * weights[0] * w
            - 205170 * (1 - F(2, d))
        )

    minimum = [min(gap(d, r) for r in range(1, d + 1)) for d in range(2, 9)]
    assert minimum == [0, 0, 1779, 0, 0, 0, F(445, 2)]
    assert 6106 > F(410340, 8 * 9)
    assert F(291028 + 3 * 6106, scale + 205170) == F(154673, 557445)


def inverse(a):
    n = len(a)
    aug = [list(map(F, row)) + [F(i == j) for j in range(n)] for i, row in enumerate(a)]
    for i in range(n):
        j = next((j for j in range(i, n) if aug[j][i]), None)
        if j is None:
            return None
        aug[i], aug[j] = aug[j], aug[i]
        aug[i] = [v / aug[i][i] for v in aug[i]]
        for j in range(n):
            if j != i and aug[j][i]:
                aug[j] = [x - aug[j][i] * y for x, y in zip(aug[j], aug[i])]
    return [r[n:] for r in aug]


def choose_seed(a):
    """Return a row and column for one credit-preserving deletion."""
    inv = inverse(a)
    n = len(a)
    mate = {}

    def augment(j, used):
        for i in range(n):
            if inv[j][i] and i not in used:
                used.add(i)
                if i not in mate or augment(mate[i], used):
                    mate[i] = j
                    return True
        return False

    for j in range(n):
        assert augment(j, set())
    d = [sum(map(bool, r)) for r in a]
    assert min(d) >= 3
    changes = []
    for i, j in mate.items():
        gain = sum(F(2, d[h] - 1) - F(2, d[h]) for h in range(n) if h != i and a[h][j])
        changes.append((gain - F(2, d[i]), i, j))
    assert sum(v for v, _, _ in changes) >= 0
    return max(changes)[1:]


def colour(intersections):
    colours = {}
    for label, values in intersections.items():
        seen = {c for k, c in colours.items() if intersections[k] & values}
        colours[label] = next(j for j in range(len(seen) + 1) if j not in seen)
    return colours


def registration(edges, rows, columns, cap, totals):
    raw = [{j for j, v in enumerate(c) if v} for c in columns]
    n = len(rows)
    families = [frozenset([j]) for j in range(n)]
    seeds = set(range(len(edges))) - set(rows)
    credit = sum(min(1, F(2, sum(bool(c[r]) for c in columns))) for r in rows)
    targets = []
    extras = 0
    while rows:
        a = [[col[r] for col in columns] for r in rows]
        i = min(range(len(a)), key=lambda i: sum(map(bool, a[i])))
        incident = [j for j, x in enumerate(a[i]) if x]
        assert incident

        if len(incident) > 2:
            i, j = choose_seed(a)
            seeds.add(rows[i])
            totals["cofactor"] += 1
            totals["outside support"] += int(not a[i][j])
        else:
            j = min(incident, key=lambda j: len(families[j]))
            pair = len(incident) == 2
            if pair and len(families[j]) > cap:
                seeds.add(rows[i])
                extras += 1
            else:
                targets.append(
                    (
                        rows[i],
                        frozenset(h for h, v in enumerate(columns[j]) if v),
                        families[j] if pair else None,
                    )
                )
            if pair:
                k = next(k for k in incident if k != j)
                families[k] |= families[j]
                columns[k] = [
                    x * a[i][j] - y * a[i][k] for x, y in zip(columns[k], columns[j])
                ]
        rows.pop(i)
        columns.pop(j)
        families.pop(j)
    assert extras * (cap + 1) <= n and len(targets) + extras >= credit
    totals["extra seeds"] += extras
    totals["matrices"] += 1

    # It suffices to use maximal subtrees among those actually requested.
    needed = {z for _, _, z in targets if z}
    maximal = {z for z in needed if not any(z < w for w in needed)}
    assert sum(map(len, maximal)) <= n
    groups = {z: set.union(*(raw[j] for j in z)) for z in maximal}
    patches = {z: {v for i in group for v in edges[i]} for z, group in groups.items()}
    tags = colour(patches)
    vertices = {v for e in edges for v in e}
    names = colour({v: {z for z in maximal if v in patches[z]} for v in vertices})
    labels = {i: {tags[z] for z in groups if i in groups[z]} for i in range(len(edges))}
    assert sum(map(len, labels.values())) <= sum(map(len, raw))
    for i, support, child in reversed(targets):
        assert i in support and support - {i} <= seeds
        src, dst = edges[i]

        if child:
            cluster = next(z for z in maximal if child <= z)
            tag = tags[cluster]
            allowed = {j for j in seeds if tag in labels[j]}
            totals["tagged"] += 1
        else:
            allowed = support - {i}
        found = {src}
        stack = [src]
        while stack:
            v = stack.pop()
            for j in allowed:
                if v in edges[j]:
                    for x in edges[j]:
                        if x not in found:
                            stack.append(x)
                            found.add(x)
        assert dst in found
        if child:
            assert [v for v in found if names[v] == names[dst]] == [dst]
        seeds.add(i)
    assert len(seeds) == len(edges)


def trial(size, cap, rng, totals):
    edges = list(combinations(range(size), 2))
    ix = {edge: j for j, edge in enumerate(edges)}
    rows = [j for j, e in enumerate(edges) if e[0]]
    basis = {}
    columns = []
    triangles = list(combinations(range(size), 3))
    rng.shuffle(triangles)
    for x, y, z in triangles:
        col = [0] * len(edges)
        col[ix[x, y]] = col[ix[y, z]] = 1
        col[ix[x, z]] = -1
        test = list(map(F, col))
        for i in rows:
            if not test[i]:
                continue
            if i in basis:
                test = [a - test[i] * b for a, b in zip(test, basis[i])]
            else:
                columns.append(col)
                basis[i] = [v / test[i] for v in test]
                break
    rng.shuffle(rows)
    assert len(basis) == len(rows)
    registration(edges, rows, columns, cap, totals)


def dense_trial(rng, totals):
    # Independent combinations of cycles exercise nonincident cofactors.
    vertices = range(8)
    edges = list(combinations(vertices, 2))
    rows = [i for i, e in enumerate(edges) if e[0]]
    while True:
        columns = []
        for _ in rows:
            col = [0] * len(edges)
            tour = rng.sample(vertices, len(vertices))
            for a, b in zip(tour, tour[1:] + tour[:1]):
                col[edges.index(tuple(sorted([a, b])))] = 1 if a < b else -1
            columns.append(col)
        if inverse([[c[i] for c in columns] for i in rows]):
            break
    registration(edges, rows, columns, 3, totals)


if __name__ == "__main__":
    check_constants()
    totals = Counter()
    rng = Random(9731)
    for n in range(5, 12):
        for cutoff in (1, 2, 4, 9):
            trial(n, cutoff, rng, totals)
    for _ in range(3):
        dense_trial(rng, totals)
    print(dict(totals))
    assert (
        min(totals[k] for k in ("cofactor", "outside support", "tagged", "extra seeds"))
        > 0
    )
