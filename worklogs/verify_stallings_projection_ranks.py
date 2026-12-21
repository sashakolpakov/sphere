"""Check one-colour folds, star circuits and their ranks on the orbit tables.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_stallings_projection_ranks.py
"""

from collections import Counter
from itertools import permutations

from verify_five_cyclic_lists import action, closure, labels, rank, regina, split_tree


def determinant(a):
    if not a:
        return 1
    a = [row[:] for row in a]
    sign = prior = 1
    for i in range(len(a) - 1):
        if not a[i][i]:
            j = next(j for j in range(i + 1, len(a)) if a[j][i])
            a[i], a[j] = a[j], a[i]
            sign = -sign
        for j in range(i + 1, len(a)):
            for k in range(i + 1, len(a)):
                v = a[i][i] * a[j][k] - a[j][i] * a[i][k]
                assert v % prior == 0
                a[j][k] = v // prior
        prior = a[i][i]
    return sign * a[-1][-1]


def folds(vertices, arcs):
    step = {v: v for v in vertices}
    while True:
        starts = {}
        ends = {}
        joins = list(step.items())
        for p, x, y in arcs:
            x, y = step[x], step[y]
            joins.append((starts.setdefault((p, x), y), y))
            joins.append((ends.setdefault((p, y), x), x))
        new = closure(vertices, joins)
        if len(set(new.values())) == len(set(step.values())):
            return step
        step = new


def check(rows):
    names = labels(rows)
    ps, p = split_tree(names, "BD")
    qs, q = split_tree(names, "AC")
    p, q = sorted(p), sorted(q)
    g = len(p)
    assert len(q) == g
    chambers = list(
        zip(*(names[s] for s in ("BD", "AC", "AD", "AB", "CD", "BC")), strict=True)
    )
    cross = set().union(*(names[s] for s in ("AD", "AB", "CD", "BC")))
    edges = []
    parcs = set()
    incidence = []
    matrix = [[0] * g for _ in range(g)]
    for i, (u, v, a, b, d, e) in enumerate(chambers):
        if u in ps:
            edges.extend(((a, b), (d, e)))
        else:
            parcs.update(((u, a, b), (u, d, e)))
            if v not in qs:
                incidence.append((u, v))
                matrix[p.index(u)][q.index(v)] += 1 if 2 * i < len(chambers) else -1
        if v in qs:
            edges.extend(((a, d), (b, e)))
    assert abs(determinant(matrix)) == 1
    components = len(set(closure(p + q, incidence).values()))
    site = closure(cross, edges)
    vertices = set(site.values())
    arcs = {(u, site[x], site[y]) for u, x, y in parcs}
    assert len(arcs) <= len(incidence)
    assert len(vertices) == 1 + len(incidence) - 2 * g + components
    assert len(set(closure(vertices, [(x, y) for _, x, y in arcs]).values())) == 1
    f = folds(vertices, arcs)
    n = len(set(f.values()))
    folded_arcs = {
        arc: j for j, arc in enumerate(sorted({(u, f[x], f[y]) for u, x, y in arcs}))
    }
    h = 1 + len(folded_arcs) - n
    assert g <= h <= 2 * g - components

    L = dict.fromkeys(q, 0)
    R = dict.fromkeys(q, 0)
    nonloop = {}
    for u, v, a, b, d, e in chambers:
        a, b, d, e = (f[site[x]] for x in (a, b, d, e))
        assert nonloop.setdefault(v, a != d) == (a != d) == (b != e)
        if v in qs or u in ps:
            continue
        L[v] ^= 1 << folded_arcs[u, a, b]
        R[v] ^= 1 << folded_arcs[u, d, e]
    degree = Counter(v for _, v in incidence)
    assert rank([*L.values(), *R.values()]) == h
    diff = [L[v] ^ R[v] for v in q]
    assert rank(diff) == h - g
    short = [v for v in q if degree[v] <= 3 and nonloop[v]]
    for v in short:
        support = {u for (u, _, _), i in folded_arcs.items() if (L[v] ^ R[v]) >> i & 1}
        assert {u for i, u in enumerate(p) if matrix[i][q.index(v)] % 2} <= support
    assert len(short) <= 2 * rank([L[v] ^ R[v] for v in short])
    assert n <= 1 + 3 * (h - g) + sum(d - 2 for d in degree.values() if d > 3)
    if max(degree.values(), default=0) <= 3 and h == g:
        assert n == 1
    return g, h, n, len(short)


if __name__ == "__main__":
    examples = (
        regina.Example3.threeSphere(),
        regina.Example3.bingsHouse(),
        regina.Example3.simplicialSphere(),
    )
    print("packets flag-orders example-(g,h,vertices,short)")
    for example in examples:
        results = {
            order: check(action(example, order)) for order in permutations(range(4))
        }
        print(example.size(), len(results), results[3, 0, 2, 1])
