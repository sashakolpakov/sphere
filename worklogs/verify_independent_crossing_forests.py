"""Two forests and all spliced orders before the thirty-role insertions."""

from collections import Counter
from random import Random

from verify_cross_label_components import flags
from verify_cubic_extension_cube import orbits
from verify_pure_square_trees import Forest, chart, transports
from verify_residue_complements import cycles, inv, mul
from verify_second_crossing_joins import closure, cycle_ids, rows

stats = Counter()
rng = Random(845)


def matching(n, pairs):
    p = list(range(n))
    for x, y in pairs:
        assert p[x] == x != y == p[y]
        p[x], p[y] = y, x
    return tuple(p)


def check_map(rotation, j):
    c = len(list(orbits(rotation, j)))
    assert (
        sum(len(cycles(x)) for x in (rotation, j, mul(rotation, j))) == len(j) + 2 * c
    )


def internal_pairs(rotation, j):
    names = cycle_ids(rotation)
    for F in cycles(rotation):
        stack = []
        for i in F:
            if j[i] == i or names[i] != names[j[i]]:
                continue
            if stack and stack[-1] == j[i]:
                stack.pop()
            else:
                stack.append(i)
        assert not stack


def inputs(d):
    gen = flags(d)
    col = {0: 0}
    queue = [0]
    for i in queue:
        for g in gen:
            j = g[i]
            if j not in col:
                col[j] = 1 - col[i]
                queue.append(j)
            assert col[i] != col[j]
    other = {x: i for i, x in enumerate(sorted(v for v, t in col.items() if t))}
    return tuple(
        tuple(other[gen[j][x]] for x in sorted(col) if not col[x]) for j in (3, 0, 2, 1)
    )


def trees(k, u, g):
    out = []
    for labels in (u, g):
        order = list(range(len(k)))
        rng.shuffle(order)
        forest = Forest()
        out.append({i for i in order if forest.add(labels[i], labels[k[i]])})
    return out


def inspect(r):
    b, c = transports(r)
    k, z, u, g, o = chart(b, c)
    y = mul(k, inv(c))
    w = mul(inv(y), z)
    n = len(w)
    assert mul(y, k, z) == mul(k, k)
    # Ports are bank 0 in, bank 1 in, bank 0 out, bank 1 out.
    rot = tuple(
        4 * i + t + 1 if t < 3 else 4 * w[i] for i in range(n) for t in range(4)
    )
    pairs = [
        [(4 * i + 2 + j, 4 * s[i] + j) for i in range(n)]
        for j, s in enumerate((inv(y), c))
    ]
    for pp in pairs:
        check_map(rot, matching(4 * n, pp))
    data = list(rows(y, z, k, c))
    for _ in range(12):
        letters, relators = trees(k, u, g)
        assert len(letters) == len(relators) == o - 1
        stats["unrelated trees"] += letters != relators
        selected = [{pairs[0][k[i]] for i in relators}, {pairs[1][i] for i in letters}]
        all_selected = selected[0] | selected[1]
        splice = matching(4 * n, all_selected)
        contracted = mul(rot, splice)
        assert len(cycles(contracted)) == len(cycles(w)) - 2 * o + 2
        assert mul(contracted, splice) == rot
        internal_pairs(contracted, splice)
        for j in range(2):
            total = matching(4 * n, set(pairs[j]) | all_selected)
            left = matching(4 * n, set(pairs[j]) - all_selected)
            assert mul(rot, total) == mul(contracted, left)
            check_map(rot, total)
            check_map(contracted, left)
            internal_pairs(contracted, left)
        marked = cycle_ids(contracted)
        blocks = {i: marked[4 * i] for i in range(n)}
        groups = Forest()
        for i in range(n):
            groups.add(i, w[i])
        for i in letters:
            groups.add(i, c[i])
        for j in relators:
            groups.add(c[j], k[j])
        assert len({(groups.root(i), x) for i, x in blocks.items()}) == len(
            cycles(contracted)
        )
        for stage in (1, 2):
            new = closure(data, blocks)
            stats[f"strict round {stage}"] += len(set(new.values())) < len(
                set(blocks.values())
            )
            blocks = new
        stats["systems"] += 1


if __name__ == "__main__":
    for s in (4, 5):
        inspect(inputs(s))
    assert stats["strict round 2"] and stats["unrelated trees"]
    print(dict(stats))
