"""Check residual flags directly on numbered tetrahedra and their gluing maps.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_residual_flag_actions.py
"""

from collections import Counter
from itertools import combinations, permutations
from math import comb, gcd
from random import Random

from regina import engine as regina

rng = Random(512711)
stats = Counter()


def product(*perms):
    result = perms[-1]
    for p in reversed(perms[:-1]):
        result = [p[v] for v in result]
    return result


def inverse(p):
    assert set(p) == set(range(len(p)))
    result = [None] * len(p)
    for i, v in enumerate(p):
        result[v] = i
    return result


def orbits(*perms):
    names, parts = [None] * len(perms[0]), []
    for i in range(len(names)):
        if names[i] is not None:
            continue
        row = [i]
        names[i] = len(parts)
        for x in row:
            for p in perms:
                y = p[x]
                if names[y] is None:
                    names[y] = len(parts)
                    row.append(y)
        parts.append(row)
    return names, parts


def forest(n, edges, order=None):
    """Return edge indices in a maximal forest, and all component labels."""
    label = list(range(n))
    result = set()
    for k in range(len(edges)) if order is None else order:
        i, j = edges[k]
        a, b = label[i], label[j]
        if a != b:
            result.add(k)
            label = [a if k == b else k for k in label]
    return result, label


def facet_pairs(tri):
    result = []
    for tetra in tri.tetrahedra():
        for face in range(4):
            x = (tetra.index(), face)
            y = (
                tetra.adjacentTetrahedron(face).index(),
                tetra.adjacentGluing(face)[face],
            )
            if x < y:
                result.append((x, y))
    assert len(result) == 2 * tri.size()
    return result


def tetrahedron_trees(tri):
    pairs = facet_pairs(tri)
    edges = [(x[0], y[0]) for x, y in pairs]
    for chosen in combinations(range(len(edges)), tri.size() - 1):
        if len(forest(tri.size(), edges, chosen)[0]) == len(chosen):
            yield {site for index in chosen for site in pairs[index]}


def residual(tri, tree):
    """Use all flags on both shores for the first-return calculation."""

    def swap(x, r):
        i, order = x
        vals = list(order)
        vals[r], vals[r + 1] = vals[r + 1], vals[r]
        return i, tuple(vals)

    def across(x):
        i, order = x
        tetra = tri.tetrahedron(i)
        glue = tetra.adjacentGluing(order[3])
        return tetra.adjacentTetrahedron(order[3]).index(), tuple(
            glue[k] for k in order
        )

    def cut(x):
        return (x[0], x[1][-1]) in tree

    def black(x):
        return regina.Perm4(*x[1]).sign() == tri.tetrahedron(x[0]).orientation()

    flags = [
        (i, order)
        for i in range(tri.size())
        for order in permutations(range(4))
        if not cut((i, order))
    ]
    q = {}
    for x in flags:
        y = swap(x, 2)
        step = 0
        while cut(y):
            y = swap(across(y), 2)
            step += 1
            assert step < tri.size()
        assert black(x) != black(y)
        q[x] = y
        stats["longest tree traversal"] = max(stats["longest tree traversal"], step)
    assert all(q[q[x]] == x and swap(q[x], 0) == q[swap(x, 0)] for x in flags)
    black_flags = [x for x in flags if black(x)]
    rng.shuffle(black_flags)
    num = {x: i for i, x in enumerate(black_flags)}
    t = [num[swap(swap(x, 0), 1)] for x in black_flags]
    e = [num[swap(q[x], 0)] for x in black_flags]
    r = [num[swap(q[x], 1)] for x in black_flags]
    c = [num[swap(across(x), 1)] for x in black_flags]
    d = [num[across(swap(x, 0))] for x in black_flags]
    qa = [num[q[across(x)]] for x in black_flags]
    assert r == product(t, e)
    assert d == product(c, t)
    assert qa == product(e, d)
    return t, e, r, c, d


def determinant(matrix):
    """Integral Bareiss elimination, including a zero-rank minor."""
    a = [row.copy() for row in matrix]
    n = len(a)
    if not n:
        return 1
    divisor = sign = 1
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                value, rem = divmod(a[k][k] * a[i][j] - a[i][k] * a[k][j], divisor)
                assert rem == 0
                a[i][j] = value
        divisor = a[k][k]
    return sign * a[-1][-1]


def divergence(n, edges, vec):
    val = [0] * n
    for (i, j), x in zip(edges, vec):
        val[i] += x
        val[j] -= x
    return val


def flow_generators(n, edges):
    """A fundamental cycle for each excluded edge, with coefficient one."""
    tree, _ = forest(n, edges)
    adj = [[] for _ in range(n)]
    for k in tree:
        i, j = edges[k]
        adj[i].append((k, j, 1))
        adj[j].append((k, i, -1))
    for h, (end, start) in enumerate(edges):
        if h in tree:
            continue
        pred = {start: None}
        queue = [start]
        for i in queue:
            for k, j, sign in adj[i]:
                if j not in pred:
                    pred[j] = i, k, sign
                    queue.append(j)
        result = [0] * len(edges)
        result[h] = 1
        j = end
        while j != start:
            i, k, sign = pred[j]
            result[k] = sign
            j = i
        assert not any(divergence(n, edges, result))
        yield result


def projections(t, e, c, f, d_ids, nx, edges, chords, v, expected_index):
    """The two graph maps on integral cycle lattices in X chord coordinates."""
    ti = inverse(t)
    for dual in (False, True):
        p, q = (c, f) if dual else (t, e)
        src, srcs = orbits(p)
        dst, dsts = orbits(q)
        graph = [(i, len(srcs) + j) for i, j in zip(src, dst)]
        project = [d_ids[ti[i] if dual else i] for i in range(len(t))]
        for side in (0, 1):
            images = {}
            for ends, h in zip(graph, project):
                assert images.setdefault(ends[side], edges[h][side]) == edges[h][side]
        rows = []
        for flow in flow_generators(len(srcs) + len(dsts), graph):
            output = [0] * len(edges)
            for j, x in zip(project, flow):
                output[j] += x
            assert not any(divergence(nx, edges, output))
            rows.append([output[k] for k in chords])
        assert len(rows) == len(chords) + (0 if dual else v - 1)
        index = 0
        for sub in combinations(rows, len(chords)):
            index = gcd(index, determinant(sub))
            if index == 1:
                break
        assert index == expected_index
        stats["integral projections"] += 1


def presentation(matrix_rows, rank, selected):
    group = regina.GroupPresentation(rank)
    for k in selected:
        relator = regina.GroupExpression()
        for j, sign in matrix_rows[k]:
            relator.addTermLast(j, sign)
        group.addRelation(relator)
    return group


def check_minors(nx, edges, matrix, chords, index):
    order = len(chords)
    if comb(len(edges), order) <= 1500:
        tests = combinations(range(len(edges)), order)
    else:
        tests = [chords]
        for _ in range(12):
            perm = rng.sample(range(len(edges)), len(edges))
            tree, _ = forest(nx, edges, perm)
            tests.extend((perm[:order], [i for i in perm if i not in tree]))
    for sub in tests:
        complement = set(range(len(edges))).difference(sub)
        tree, _ = forest(nx, edges, complement)
        expected = index if len(tree) == nx - 1 else 0
        value = abs(determinant([matrix[j] for j in sub]))
        assert value == expected, (value, expected)
        stats["tree minors" if len(tree) == nx - 1 else "other minors"] += 1


def recover(t, r, c0, r0, known):
    """No hidden C data. Infer a missing crossing from the other seven steps."""
    size = len(t)
    back = {j: i for i, j in known.items()}
    steps = (known, c0, back, t) * 2
    while True:
        for pos in (0, 2):
            done = False
            for v in range(size):
                if v in (back if pos == 0 else known):
                    continue
                u = v
                for shift in range(1, 8):
                    step = (pos + shift) % 8
                    table = steps[step]
                    if step % 2 == 0 and u not in table:
                        break
                    u = table[u]
                else:
                    i, j = (u, v) if pos == 0 else (v, u)
                    assert i not in known and j not in back
                    while i not in known:
                        known[i], back[j] = j, i
                        i, j = r[i], r0[j]
                    assert known[i] == j
                    done = True
                    break
            if done:
                break
        else:
            return known


def erasures(t, r, c, d, nx, edges, d_pairs, r_ids, roots):
    n, count = len(r), len(set(r_ids))
    p = rng.sample(range(n), n)
    c0, r0 = (product(p, q, inverse(p)) for q in (c, r))
    rows = [[i, t[i], c[i], d[i]] for i, j in d_pairs]
    for mask in range(1 << count):
        initial = {i: p[i] for i in range(n) if not mask >> r_ids[i] & 1}
        known = recover(t, r, c0, r0, initial)
        assert all(p[i] == j for i, j in known.items())
        missing = set(range(n)).difference(known)
        labels = {r_ids[i] for i in missing}
        assert all((i in missing) == (r_ids[i] in labels) for i in range(n))
        active = [[r_ids[i] for i in row if i in missing] for row in rows]
        assert all(len(row) != 1 for row in active)
        pairs = [row for row in active if len(row) == 2]
        _, bins = forest(count, pairs)
        seeds = {}
        for i in sorted(missing):
            seeds.setdefault(bins[r_ids[i]], i)
        kept = [e for e, row in zip(edges, active) if len(row) >= 3]
        tree, _ = forest(nx, kept)
        whole = sum(missing.issuperset(component) for component in roots)
        c_inside = sum(i in missing and c[i] in missing for i in range(n)) // 2
        t_inside = sum(i in missing and t[i] in missing for i in range(n))
        assert len(seeds) <= whole + len(kept) - len(tree)
        assert len(seeds) <= whole + min(c_inside, t_inside)
        for i in seeds.values():
            x = i
            while x not in known:
                known[x] = p[x]
                x = r[x]
        decoded = recover(t, r, c0, r0, known)
        assert decoded == dict(enumerate(p))
        stats["erasures"] += 1


def verify(tri, tree, sphere, first):
    t, e, r, c, d = residual(tri, tree)
    n = len(t)
    g, v = tri.size() + 1, tri.countVertices()
    assert n == 6 * g
    assert all(len(row) == 3 for row in orbits(t)[1])
    for p in (e, c, d):
        assert all(len(row) == 2 for row in orbits(p)[1])
    assert product(c, t, c, t) == list(range(n))
    assert len(orbits(t, e)[1]) == 1
    assert len(orbits(r)[1]) == g + 2
    assert len(orbits(t)[1]) + len(orbits(e)[1]) + len(orbits(r)[1]) == n + 2
    f = product(r, c)
    assert product(t, e, d, inverse(t)) == f
    roots = orbits(r, c)[1]
    assert len(roots) == v
    for comp in roots:
        assert (
            sum(sum(row[0] in comp for row in orbits(p)[1]) for p in (r, c, f))
            == len(comp) + 2
        )

    left, lefts = orbits(t, c)
    right, rights = orbits(e, d)
    assert len(lefts) == g and all(len(row) == 6 for row in lefts)
    assert len(rights) == g + v - 1
    d_ids, d_pairs = orbits(d)
    nx = len(lefts) + len(rights)
    edges = [(left[i], g + right[i]) for i, j in d_pairs]
    assert len(edges) == 3 * g and nx == 2 * g + v - 1
    tree_x, _ = forest(nx, edges)
    assert len(tree_x) == nx - 1
    chords = sorted(set(range(len(edges))) - tree_x)
    rank = g + 2 - v
    assert len(chords) == rank

    r_ids, _ = orbits(r)
    based = {r_ids[row[0]] for row in roots}
    labels = {j: k for k, j in enumerate(sorted(set(r_ids) - based))}
    assert len(labels) == rank

    def word(i):
        return [
            (labels[r_ids[x]], sign)
            for x, sign in ((i, -1), (c[i], 1), (d[i], -1), (t[i], 1))
            if r_ids[x] not in based
        ]

    def row(i):
        vals = [0] * rank
        for j, sign in word(i):
            vals[j] += sign
        return vals

    matrix = [row(i) for i, j in d_pairs]
    assert matrix == [row(j) for i, j in d_pairs]
    assert all(not any(divergence(nx, edges, col)) for col in zip(*matrix))
    ab = tri.homology()
    index = 0 if ab.rank() else 1
    for i in range(ab.countInvariantFactors()):
        index *= int(str(ab.invariantFactor(i)))
    projections(t, e, c, f, d_ids, nx, edges, chords, v, index)
    check_minors(nx, edges, matrix, chords, index)
    for selected in (chords, range(len(edges))):
        group = presentation([word(i) for i, j in d_pairs], rank, selected)
        assert group.abelianisation() == ab
        group.simplify()
        if sphere:
            assert group.countGenerators() == 0
        stats["presentations"] += 1
    if sphere and first:
        erasures(t, r, c, d, nx, edges, d_pairs, r_ids, roots)
    stats["tetrahedron trees"] += 1


if __name__ == "__main__":
    for example, sphere in (
        (regina.Example3.threeSphere(), True),
        (regina.Example3.bingsHouse(), True),
        (regina.Example3.simplicialSphere(), True),
        (regina.Example3.lens(5, 2), False),
        (regina.Example3.sphereBundle(), False),
        (regina.Example3.threeTorus(), False),
        (regina.Example3.poincare(), False),
    ):
        trees = list(tetrahedron_trees(example))
        assert trees
        for k, tree in enumerate(trees):
            verify(example, tree, sphere, k == 0)
        print(example.isoSig(), len(trees))
    print("Verified", dict(stats))
