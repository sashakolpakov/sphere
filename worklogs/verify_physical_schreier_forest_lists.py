"""Check the selected Schreier-forest contour, grouped roots and cabled inverse."""

from collections import Counter
from itertools import permutations
from random import Random


def conjugate(g, pi):
    answer = [None] * len(g)
    for v, image in enumerate(g):
        answer[pi[v]] = pi[image]
    return tuple(answer)


def common_forest(source, target, pi, rng):
    n = len(pi)
    arcs = [(v, a, w) for a, g in enumerate(source) for v, w in enumerate(g)
            if target[a][pi[v]] == pi[w]]
    rng.shuffle(arcs)
    group = list(range(n))
    chosen = []
    for v, a, w in arcs:
        if group[v] == group[w] or rng.randrange(5) == 0:
            continue
        old, new = group[w], group[v]
        group = [new if x == old else x for x in group]
        chosen.append((v, a, w))
    roots = [rng.choice([v for v in range(n) if group[v] == name])
             for name in sorted(set(group))]
    return chosen, roots


def traversal(actions, arcs, roots):
    r, n = len(actions), len(actions[0])
    k = 2 * r + 1
    local = list(range(k * n))
    transfer = list(range(k * n))
    children = [[] for _ in range(n)]
    for a, action in enumerate(actions):
        for v, w in enumerate(action):
            transfer[k * v + 2 * a + 2] = k * w + 2 * a + 2
    for v, a, w in arcs:
        u = k * v + 2 * a + 1
        local[u], local[u + 1] = local[u + 1], local[u]
        children[v].append((2 * a, w))
        children[w].append((2 * a + 1, v))
    cross = conjugate(local, transfer)
    contour = [k * (t // k) + (t % k + 1) % k for t in cross]

    def shape(v, parent):
        return tuple((kind, shape(w, v)) for kind, w in sorted(children[v]) if w != parent)

    components, visited = [], set()
    for root in roots:
        start = k * root
        t = start
        vertices = []
        while t not in visited:
            visited.add(t)
            if t % k == 0:
                vertices.append(t // k)
            t = contour[t]
        assert t == start
        components.append((shape(root, None), root, vertices))
    assert len(visited) == k * n
    return sorted(components)


def check(source, target, pi, chosen, roots, totals):
    wanted = [(pi[v], a, pi[w]) for v, a, w in chosen]
    first = traversal(source, chosen, roots)
    second = traversal(target, wanted, [pi[v] for v in roots])
    target_rank = {root: i for i, (_, root, _) in enumerate(second)}
    rho = [target_rank[pi[root]] for _, root, _ in first]
    recovered = [None] * len(pi)
    for component, target_i in zip(first, rho):
        shape, _, left = component
        other_shape, _, right = second[target_i]
        assert shape == other_shape and len(left) == len(right)
        for v, w in zip(left, right):
            recovered[v] = w
    assert tuple(recovered) == tuple(pi)
    totals['forests'] += 1
    totals['connected'] += len(roots) == 1
    totals['nontrivial component permutations'] += rho != sorted(rho)
    totals['mixed component types'] += len({shape for shape, _, _ in first}) > 1
    totals['different target tuples'] += any(conjugate(g, pi) != h for g, h in zip(source, target))


def main():
    totals = Counter()
    rng = Random(65537)
    small = list(permutations(range(4)))
    for g in small:
        for f in small:
            source = [g, f]
            for pi in small:
                target = [conjugate(action, pi) for action in source]
                for last in (target[-1], rng.choice(small)):
                    actions = [target[0], last]
                    edges, roots = common_forest(source, actions, pi, rng)
                    check(source, actions, pi, edges, roots, totals)
    # Both translations have several orbits; their union spans every sheet.
    source = [tuple(3 * (1 - i // 3) + i % 3 for i in range(6)),
              tuple(3 * (i // 3) + (i + 1) % 3 for i in range(6))]
    edges = [(0, 0, 3), (0, 1, 1), (1, 1, 2), (3, 1, 4), (4, 1, 5)]
    for pi in permutations(range(6)):
        target = [conjugate(g, pi) for g in source]
        check(source, target, pi, edges, [0], totals)
    assert all(count > 0 for count in totals.values()) and len(totals) == 5
    print(dict(totals))


if __name__ == '__main__':
    main()
