"""Check joining by splits and the resulting imprimitive stabilizers."""

from random import Random

from verify_ternary_cubic import check, cubic, cycles, inv, mul, perm, rank


def components(p, q):
    group = list(range(len(p)))
    for r in (p, q):
        for i, j in enumerate(r):
            u, v = group[i], group[j]
            group = [v if x == u else x for x in group]
    names = list(dict.fromkeys(group))
    return [names.index(u) for u in group]


def count(p):
    return len(list(cycles(p)))


def restrict(p, groups):
    r = []
    for i, j in enumerate(p):
        while groups[j] != groups[i]:
            j = p[j]
        r.append(j)
    return tuple(r)


def tree(edges, n, rng):
    labels = list(range(n))
    chosen = set()
    for i in rng.sample(range(len(edges)), len(edges)):
        a, b = edges[i]
        u, v = labels[a], labels[b]
        if u != v:
            chosen.add(i)
            labels = [v if x == u else x for x in labels]
    assert len(chosen) == n - 1
    return chosen


def cyclic(w):
    return min(w[i:] + w[:i] for i in range(len(w)))


def split(y, z, k, j0, rng):
    n = len(y)
    group = components(y, z)
    d = len(set(group))
    m0 = mul(inv(j0), k)
    l0 = mul(j0, inv(z), inv(y))
    assert count(l0) == d
    assert all(group[x] == group[i] for i, x in enumerate(j0))
    for i in range(n):
        assert group[k[k[i]]] == group[k[z[i]]]
        assert group[k[i]] == group[m0[i]]
    old = list(cycles(m0))
    edges = [None] * n
    for j, row in enumerate(old):
        for i in row:
            edges[i] = (group[i], d + j)
    chosen = tree(edges, d + len(old), rng)
    q = tuple(range(n))
    arcs, paths = [], []
    for row in old:
        shift = rng.randrange(len(row))
        row = row[shift:] + row[:shift]
        marks = [i for i, t in enumerate(row) if t in chosen]
        a = [row[i] for i in marks]
        assert len({group[i] for i in a}) == len(a)
        parts = []
        for left, right in zip(marks, marks[1:] + [len(row) + marks[0]], strict=True):
            parts.append((row + row)[left:right])
        arcs.extend(parts)
        paths.extend(parts[:-1])
        for site in reversed(a[1:]):
            before = count(mul(q, m0))
            q = mul(perm(n, (a[0], site)), q)
            assert count(mul(q, m0)) == before + 1
    assert sorted(map(cyclic, arcs)) == sorted(map(cyclic, cycles(mul(q, m0))))
    j = mul(j0, inv(q))
    m = mul(inv(j), k)
    assert m == mul(q, m0)
    ell = cubic(y, z, k, j)[-1]
    assert restrict(ell, group) == l0
    assert mul(restrict(ell, group), y, z) == j0
    arrow_edges = [(group[i], group[k[i]]) for i in range(n)]
    arrows = [(i,) for i in tree(arrow_edges, d, rng)]
    path_edges = [(group[w[0]], group[k[w[-1]]]) for w in paths]
    assert len(tree(path_edges, d, rng)) == len(paths)
    core = [(i + 1, k[i] + 1, -z[i] - 1) for i in range(n)]

    def binary(words):
        extra = [tuple(i + 1 for i in word) for word in words]
        return rank(n, core + extra)

    assert binary(old + arrows) == binary(old + paths) == binary(list(cycles(m)))
    assert binary(old) + d - 1 == binary(old + arrows)
    return group, arrows, paths, j


def free(word):
    out = []
    for x in word:
        if out and x == -out[-1]:
            out.pop()
        else:
            out.append(x)
    return tuple(out)


def reverse(w):
    return tuple(-x for x in reversed(w))


def evaluate(values, path):
    return free(x for edge in path for x in values[edge])


def gauge(k, group, values, paths):
    # Work in a free group, so equality tests all substitutions.
    factors = {0: ()}
    todo = list(paths)
    while todo:
        at = next(
            i
            for i, w in enumerate(todo)
            if (group[w[0]] in factors) != (group[k[w[-1]]] in factors)
        )
        w = todo.pop(at)
        a, b = group[w[0]], group[k[w[-1]]]
        u = evaluate(values, w)
        if a not in factors:
            a, b = b, a
            u = reverse(u)
        factors[b] = free(reverse(u) + factors[a])
    result = [
        free(reverse(factors[group[i]]) + w + factors[group[k[i]]])
        for i, w in enumerate(values)
    ]
    assert all(not evaluate(result, p) for p in paths)
    return result


def join_test(data, rng, small=False):
    y, z, k, _ = data
    group, arrows, paths, j = split(*data, rng)
    values = [(i + 1,) for i in range(len(y))]
    a = gauge(k, group, values, arrows)
    b = gauge(k, group, values, paths)
    assert gauge(k, group, b, arrows) == a
    assert gauge(k, group, a, paths) == b
    if small:
        check((y, z, k, j), rng)
    return j


def lift(data, action):
    y, z, k, j = data
    n, d = len(k), len(action[0])
    assert all(mul(action[k[i]], action[i]) == action[z[i]] for i in range(n))

    def lifted(p):
        return tuple(t * n + i for t in range(d) for i in p)

    root = tuple(action[i][t] * n + k[i] for t in range(d) for i in range(n))
    return lifted(y), lifted(z), root, lifted(j)


def returns(data, lifted_data, action):
    _, _, k, j = data
    n = len(k)
    m = mul(inv(j), k)
    rows = []
    for row in cycles(m):
        word = mul(*(action[i] for i in reversed(row)))
        for walk in cycles(word):
            at = walk[0]
            expanded = []
            for _ in walk:
                for i in row:
                    expanded.append(n * at + i)
                    at = action[i][at]
            assert at == walk[0]
            rows.append(cyclic(tuple(expanded)))
    _, _, root, jm = lifted_data
    assert sorted(rows) == sorted(map(cyclic, cycles(mul(inv(jm), root))))


def main():
    rng = Random(15673)
    # Cubic group infinite cyclic, two opposite unit peripheral words.
    one = (
        perm(5, (1, 2), (3, 4)),
        perm(5, (0, 3, 4, 1)),
        perm(5, (0, 2, 3, 4)),
        perm(5, (3, 4)),
    )
    for d in (1, 2, 3, 5, 10, 21):
        action = [tuple((i + e) % d for i in range(d)) for e in (2, 1, -2, 0, -1)]
        up = lift(one, action)
        returns(one, up, action)
        for trial in range(4):
            j = join_test(up, rng, trial == 0 and d <= 5)
            y, z, k, _ = up
            core = [(i + 1, k[i] + 1, -z[i] - 1) for i in range(5 * d)]
            final = [tuple(i + 1 for i in c) for c in cycles(mul(inv(j), k))]
            assert rank(5 * d, core + final) == 5 * d
    # Three coefficient orbits without assuming a designated projection.
    pair = perm(6, (0, 1), (2, 3), (4, 5))
    for _ in range(5):
        join_test((pair, pair, perm(6, (0, 2, 4), (1, 5, 3)), pair), rng, True)
    # A transitive coefficient pair giving two independent free parameters.
    two = (
        (3, 2, 0, 1, 4, 5, 9, 8, 6, 7, 10, 11),
        (5, 10, 2, 1, 0, 3, 11, 4, 8, 7, 6, 9),
        (2, 10, 3, 1, 5, 0, 8, 4, 9, 7, 11, 6),
        (3, 2, 4, 1, 0, 5, 9, 6, 8, 7, 10, 11),
    )
    cubic(*two)
    assert len(set(components(*two[:2]))) == 1
    for d in (3, 4, 7, 11):
        x, y = perm(d, tuple(range(d))), tuple(rng.sample(range(d), d))
        identity = tuple(range(d))
        action = []
        for u in (x, y):
            action.extend((inv(u), identity, mul(u, u), identity, inv(mul(u, u)), u))
        up = lift(two, action)
        returns(two, up, action)
        join_test(up, rng, d == 3)
    print(
        "Coefficient joins, arc splits, free path normalizations and stabilizer returns passed."
    )


if __name__ == "__main__":
    main()
