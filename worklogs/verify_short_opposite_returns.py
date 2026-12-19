"""Choose short opposite returns and check the effect of wreath-product changes."""

from collections import defaultdict
from itertools import combinations, product

from verify_paired_path_differences import compatible
from verify_two_interval_substitutions import rank
from verify_universal_order_three_pin import (
    components,
    connect,
    count,
    cycles,
    flag_matchings,
    iv,
    mul,
    prefix,
    regina,
    test_pair,
)


def swap(p, i, j):
    q = list(p)
    q[i], q[j] = q[j], q[i]
    return tuple(q)


def join_tree(a, b, c):
    v = components(a, b)
    corner = components(mul(iv(a), b))
    faces = components(a)
    seen = {v[0]}
    order = [v[0]]
    used = set()
    image = mul(iv(a), c)
    result = []
    for node in order:
        links = defaultdict(list)
        for i, j in enumerate(image):
            if v[i] == node and v[j] not in seen:
                links[v[j]].append((i, j))
        for child, arrows in links.items():
            order.append(child)
            seen.add(child)
            first = arrows[0][0]
            links[child] = [
                (i, j)
                for i, j in arrows
                if faces[i] == faces[first] and corner[i] not in used
            ]
        choices = next(
            r
            for r in product(*links.values())
            if len({corner[i] for i, _ in r}) == len(r)
        )
        for i, j in choices:
            assert corner[i] not in used and corner[j] not in used
            used.update((corner[i], corner[j]))
            result.append((i, j))
    assert seen == set(v)
    return result


def independent(pairs, labels):
    link = {}

    def root(i):
        while i in link:
            i = link[i]
        return i

    for i, j in pairs:
        u, v = root(labels[i]), root(labels[j])
        if u == v:
            return False
        link[u] = v
    return True


def splits(a, b, c):
    labels = components(a, c)
    pools = [
        [(f[i], f[j]) for i, j in combinations(range(6), 2) if j - i in [2, 3, 4]]
        for f in cycles(mul(iv(a), b))
        if len(f) == 6
    ]
    basis = {}
    for k in range(len(pools)):
        queue = [k]
        prev = {k: None}
        for u in queue:
            for e in pools[u]:
                if independent([*basis.values(), e], labels):
                    while True:
                        basis[u] = e
                        if prev[u] is None:
                            break
                        u, e = prev[u]
                    break
                for v in basis:
                    if v not in prev and independent(
                        [e] + [f for t, f in basis.items() if t != v], labels
                    ):
                        prev[v] = (u, e)
                        queue.append(v)
            else:
                continue
            break
        assert len(basis) == k + 1 and independent(basis.values(), labels)
    return list(basis.values())


def short_rows(old):
    a, b, c = old
    for i, j in join_tree(a, b, c):
        assert a[j] == c[i] and components(a, b)[i] != components(a, b)[j]
        a = swap(a, i, j)
        test_pair(a, b)
        test_pair(a, c)
    assert test_pair(a, b) == 1
    schedule = splits(a, b, c)
    assert len(schedule) == len(a) // 12 - 1
    for i, j in schedule:
        assert components(a, c)[i] != components(a, c)[j]
        a = swap(a, i, j)
        test_pair(a, b)
        test_pair(a, c)
    assert max(map(len, cycles(mul(iv(a), b)))) <= 4
    rows = connect(a, b, c)
    assert all(prefix(p, q) for p, q in zip(old, rows))
    assert max(map(len, cycles(mul(iv(rows[0]), rows[1])))) <= 4
    return rows


def full_rank(rows):
    return rank([sum(1 << i for i in r) for p in rows for r in cycles(p)]) == len(
        rows[0]
    )


def verify_changes(a, b, c, changes):
    n = len(a)
    d = mul(iv(a), b)
    z = [1 << i for i in components(d)]
    graph = [{j} for j in c]
    for f in cycles(d):
        clique = set(f) | {a[j] for j in f}
        for i in clique:
            graph[i].update(clique - {i})
    assert max(map(len, graph)) <= 15
    applied = [d]
    constraints = []
    w = iv(a)
    for h in changes:
        assert h[0] == 0 and mul(h, c) == mul(c, h)
        q = mul(iv(h), mul(b, h))
        if not compatible(a, q) or not full_rank([a, q, c]):
            continue
        support = {i for i, j in enumerate(h) if i != j}
        while support:
            queue = [support.pop()]
            for i in queue:
                queue.extend(graph[i] & support)
                support.difference_update(graph[i])
            assert {h[i] for i in queue} == set(queue)
        x = [z[i] ^ z[j] for i, j in enumerate(h)]
        equations = [x[i] ^ x[c[i]] for i in range(n)]
        equations.extend(x[i] ^ z[w[i]] ^ z[w[h[i]]] for i in range(n))
        g = mul(w, mul(h, a))
        assert rank(equations) == count(d) - len(set(components(d, h, g)))
        constraints.extend(equations)
        applied.extend((h, g))
    assert rank(constraints) == count(d) - len(set(components(*applied)))
    return len(applied) // 2


def changes(c):
    pairs = cycles(c)[1:]
    for (i, j), (k, l) in combinations(pairs, 2):
        h = tuple(range(len(c)))
        for u, v in [(k, l), (l, k)]:
            yield swap(swap(h, i, u), j, v)
    for i, j in pairs:
        yield swap(tuple(range(len(c))), i, j)


def main():
    ex = regina.Example3
    hits = 0
    for tri in [
        ex.threeSphere(),
        ex.lens(5, 2),
        ex.sphereBundle(),
        ex.simplicialSphere(),
        ex.threeTorus(),
        ex.poincare(),
    ]:
        old = flag_matchings(tri)
        rows = short_rows(old)
        if full_rank(rows) and len(rows[0]) <= 60:
            hits += verify_changes(*rows, changes(rows[2]))
    assert hits > 0
    print("Short opposite cycles verified. Nonidentity changes checked:", hits)


if __name__ == "__main__":
    main()
