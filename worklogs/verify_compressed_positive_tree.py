"""Check compression, the signed substitutions and the inverse on renamed cosets."""

from itertools import combinations, permutations
from random import Random

from verify_five_directed_returns import parts
from verify_two_block_five_returns import nullity, relations
from verify_uniform_eight_cycle import (
    cycles,
    inv,
    inverse,
    mul,
    perm,
    reduce_word,
    transitive,
)


def shape(k):
    def bin_tree(m):
        return () if m == 1 else (bin_tree(m // 2), bin_tree(m - m // 2))

    return bin_tree(k // 3), bin_tree((k + 1) // 3), bin_tree((k + 2) // 3)


def size(t):
    return sum(map(size, t)) if t else 1


def split(ps):
    n = len(ps[0])
    arcs = {i: j for i, j in enumerate(ps[0]) if all(p[i] == j for p in ps)}
    free = set(range(n))
    paths = []
    for i in sorted(free - set(arcs.values())):
        path = [i]
        while path[-1] in arcs:
            path.append(arcs[path[-1]])
        free.difference_update(path)
        paths.append(path)
    common = []
    while free:
        first = min(free)
        row = [first]
        while arcs[row[-1]] != first:
            row.append(arcs[row[-1]])
        common.append(row)
        free.difference_update(row)
    assert len(paths) == n - len(arcs)
    return paths, common


def compile_rows(ps, tree):
    n = len(ps[0])
    tags = [3] * n
    rows = [[], [], []]

    def descend(group, ts, parent, edge, sign):
        paths, common = split(group)

        def blocks(seq):
            result = []
            i = 0
            while i < len(seq):
                j, old = parent[seq[i]]
                assert seq[i : i + len(old)] == old
                result.append(j)
                i += len(old)
            return result[::sign]

        for cycle in common:
            if not any(i in parent for i in cycle):
                continue
            j = next(j for j, x in enumerate(cycle) if x in parent)
            rows[edge].append(blocks(cycle[j:] + cycle[:j]))
        lower = {}
        for path in paths:
            h = len(tags)
            tags.append(edge)
            lower[path[0]] = (h, path)
            rows[edge].append([h] + blocks(path))
        if not ts:
            return
        m = size(ts[0])
        descend(group[:m], ts[0], lower, (edge - sign) % 3, -sign)
        descend(group[m:], ts[1], lower, (edge + sign) % 3, -sign)

    root = {i: (i, [i]) for i in range(n)}
    j = 0
    for edge, t in enumerate(tree):
        k = j + size(t)
        descend(ps[j:k], t, root, edge, 1)
        j = k
    assert j == len(ps)
    out = []
    for row in rows:
        assert sorted(x for c in row for x in c) == list(range(len(tags)))
        out.append(perm(len(tags), *map(tuple, row)))
    return out, tags


def decode(rows, tags, tree):
    names = [i for i, c in enumerate(tags) if c == 3]
    n = len(names)
    ps = []
    todo = set(range(len(tags))) - set(names)
    values = {i: [j + 1] for j, i in enumerate(names)}

    def descend(ts, parent, edge, sign, inherited):
        pending = set(parent)
        fixed = inherited.copy()
        lower = {}
        while pending:
            i = min(pending)
            c = [i]
            while rows[edge][c[-1]] != i:
                c.append(rows[edge][c[-1]])
            children = [u for u in c if tags[u] == edge]
            if children:
                (h,) = children
                todo.remove(h)
                j = c.index(h)
                c = c[j + 1 :] + c[:j]
            pending.difference_update(c)
            word = [v for u in c[::sign] for v in parent[u]]
            if children:
                lower[h] = word
                values[h] = inverse(word) if sign == 1 else word
            else:
                fixed.append(tuple(v - 1 for v in word))
        if not ts:
            assert not lower
            ps.append(perm(n, *fixed))
        else:
            descend(ts[0], lower, (edge - sign) % 3, -sign, fixed)
            descend(ts[1], lower, (edge + sign) % 3, -sign, fixed)

    for edge, t in enumerate(tree):
        descend(t, {i: values[i] for i in names}, edge, 1, [])
    assert not todo
    return ps, names, values


def words(rows, values):
    result = set()
    for p in rows:
        for c in parts(p):
            w = reduce_word(x for i in c for x in values[i])
            if w:
                result.add(
                    min(
                        tuple(z[j:] + z[:j])
                        for z in [w, inverse(w)]
                        for j in range(len(z))
                    )
                )
    return result


def difference(ps):
    return sum(len(p) - cycles(mul(inv(p), q)) for p, q in zip(ps, ps[1:] + ps[:1]))


def verify(ps, t, rng):
    n = len(ps[0])
    out, tags = compile_rows(ps, t)
    m = len(tags)
    cols = [mul(inv(p), q) for p, q in combinations(out, 2)]
    assert transitive(*cols) == transitive(*[mul(inv(ps[0]), p) for p in ps])
    assert sum(map(cycles, cols)) == m + 2 * n - difference(ps)
    h = list(range(m))
    rng.shuffle(h)
    h = tuple(h)
    renamed = [mul(h, p, inv(h)) for p in out]
    data, names, values = decode(renamed, [tags[i] for i in inv(h)], t)
    origin = tuple(names.index(h[i]) for i in range(n))
    assert [mul(inv(origin), p, origin) for p in data] == ps
    assert words(data, {i: [i + 1] for i in range(n)}) == words(renamed, values)
    if transitive(*cols) and difference(ps) == 2 * n - 2:
        p, q, r = out
        # p below acts as the moving coordinate, so the other two are p q^-1 and p r^-1.
        moves = mul(p, inv(q)), mul(p, inv(r)), p
        raw = relations(moves, [(1,), (2,), (3,), (1, -2), (1, -3), (2, -3)])
        assert nullity(moves, raw) == nullity(
            [perm(n)], words(data, {i: [i + 1] for i in range(n)})
        )
    return m


def main():
    rng = Random(373)
    for n in [3, 6, 11]:
        for k in range(3, 18):
            for _ in range(4):
                ps = [tuple(rng.sample(range(n), n)) for j in range(k)]
                if rng.randrange(2):
                    ps = [ps[i // 3] for i in range(k)]
                verify(ps, shape(k), rng)
    for n in range(3, 7):
        tour = [perm(n, (0, j)) if i else perm(n) for j in range(1, n) for i in (0, 1)]
        t = shape(len(tour))
        for s in permutations(range(n)):
            verify([mul(p, s) for p in tour], t, rng)
    for n in (9, 25, 65):
        s = perm(n, tuple(rng.sample(range(n), n)))
        ps = [mul(perm(n, (0, j)), s) if i else s for j in range(1, n) for i in (0, 1)]
        m = verify(ps, shape(len(ps)), rng)
        print(n, len(ps), m, (len(ps) - 2) * n)


if __name__ == "__main__":
    main()
