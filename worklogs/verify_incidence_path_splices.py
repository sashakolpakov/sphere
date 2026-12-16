"""Verify four circuit partitions under the incidence-path conversion."""

from itertools import permutations
from random import Random


def components(sources, targets, n):
    parent = list(range(2 * n))

    def root(x):
        while parent[x] != x:
            x = parent[x]
        return x

    for x, y in zip(sources, targets):
        parent[root(x)] = root(n + y)
    return [root(i) for i in range(2 * n)]


def cycles(perm):
    seen = set()
    result = []
    for i in range(len(perm)):
        if i not in seen:
            row = []
            while i not in seen:
                row.append(i)
                seen.add(i)
                i = perm[i]
            result.append(tuple(row))
    return result


def splice(sources, targets, old_rows):
    m = len(sources)
    n = max(sources) + 1
    halves = components(sources, targets, n)
    joins = []
    first = old_rows[0]
    for v in range(n):
        left, right = halves[v], halves[n + v]
        if left != right:
            d = targets.index(v)
            joins.append((v, d, first[d]))
            halves = [left if j == right else j for j in halves]
    if len(set(halves)) > 1:
        return None

    source, target = list(sources), list(targets)
    before, after = {}, {}
    for j, (v, d, f) in enumerate(joins):
        w = n + j
        after[d] = len(source)
        before[f] = len(source) + 1
        target[d] = source[f] = w
        source.extend((w, v))
        target.extend((v, w))
    assert len(set(components(source, target, n + len(joins)))) == 1
    assert len(source) <= 2 * m
    for which, state in enumerate(old_rows):
        new = [-1] * len(source)
        for i, j in enumerate(state):
            route = [i]
            if i in after:
                route.append(after[i])
            if j in before:
                route.append(before[j])
            route.append(j)
            for x, y in zip(route, route[1:]):
                new[x] = y
        if which == 0:
            for _, d, f in joins:
                other = before[f]
                new[d], new[other] = new[other], new[d]
        assert sorted(new) == list(range(len(new)))
        assert all(target[i] == source[j] for i, j in enumerate(new))
        projected = []
        extra = []
        for row in cycles(new):
            old = tuple(i for i in row if i < m)
            if old:
                projected.append(old)
            else:
                extra.append(frozenset(row))
        assert sorted(projected) == sorted(cycles(state))
        pins = [frozenset((before[f], after[d])) for _, d, f in joins]
        assert set(extra) == (set(pins) if which == 0 else set())
    return len(joins)


def main():
    rng = Random(20261216)
    total = 0
    for m in (3, 5, 7):
        sources = [i // 2 for i in range(m)]
        for perm in permutations(range(m)):
            targets = [sources[j] for j in perm]
            rows = [perm]
            for _ in range(3):
                flips = [rng.randrange(2) for _ in range(m // 2)] + [0]
                rows.append([j ^ flips[sources[j]] for j in perm])
            joins = splice(sources, targets, rows)
            if joins is not None:
                total += 1
    print(f"{total} connected transition permutations checked")


if __name__ == "__main__":
    main()
