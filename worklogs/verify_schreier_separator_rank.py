"""Verify overlap deficits on a subdivided three-edge map of a passing clock."""

from itertools import combinations
from math import log2
from random import Random

from verify_complementary_clock_factorials import rank
from verify_perfect_cubic_clock import (
    combine,
    construct,
    cycles,
    flag_matchings,
    inverse,
    join,
    regina,
    replace,
)


def parameters(edges, vertices, ends):
    graph = {v: set() for v in vertices}
    for edge in edges:
        u, v = ends[edge]
        graph[u].add(v)
        graph[v].add(u)
    count = 0
    reached = set()
    for v in vertices:
        if v in reached:
            continue
        todo = [v]
        reached.add(v)
        count += 1
        for x in todo:
            todo.extend(graph[x] - reached)
            reached.update(graph[x])
    return count, len(edges) - len(vertices) + count


def mapped_graph(m, l):
    f = combine(l, m)
    owner = {v: s for s, c in enumerate(cycles(f)) for v in c}
    pairs = [(i, j) for i, j in enumerate(m) if i < j]
    name = {i: r for r, c in enumerate(pairs) for i in c}
    ends = [(owner[i], owner[j]) for i, j in pairs]
    il = inverse(l)
    source = []
    mapping = []
    k = len(m)
    for i, j in pairs:
        path = [owner[il[i]], k + i, k + j, owner[il[j]]]
        source.extend((path[r], path[r + 1]) for r in range(3))
        mapping.extend([name[il[i]], name[i], name[il[j]]])
    assert sorted(mapping) == [i // 3 for i in range(len(source))]
    return (
        source,
        mapping,
        ends,
        {**{i: i for i in set(owner.values())}, **{k + i: owner[i] for i in range(k)}},
    )


def check_three(parts, source, mapping, ends, image):
    src = [{v for e in group for v in source[e]} for group in parts]
    edges = [{mapping[e] for e in group} for group in parts]
    verts = [{image[v] for v in group} for group in src]
    masks = {v: 0 for v in set.intersection(*verts)}
    cols = 0
    for i, j in combinations(range(3), 2):
        common = verts[i] & verts[j]
        labels = {v: v for v in common}
        for edge in edges[i] & edges[j]:
            u, v = ends[edge]
            a, b = labels[u], labels[v]
            if a != b:
                labels = {w: a if z == b else z for w, z in labels.items()}
        marked = {labels[image[v]] for v in src[i] & src[j]}
        bits = {}
        for name in set(labels.values()) - marked:
            bits[name] = 1 << cols
            cols += 1
        for v in masks:
            masks[v] |= bits.get(labels[v], 0)
    assert rank(masks.values()) == cols


def test(source, mapping, ends, image, order):
    charges = []

    def visit(part):
        s = set(part)
        v = {w for e in s for w in source[e]}
        t = {mapping[i] for i in part}
        u = {w for e in t for w in ends[e]}
        cx, bx = parameters(s, v, source)
        cg, bg = parameters(t, u, ends)
        deficit = bg - bx
        assert deficit >= 0 and cg <= cx
        if len(s) > 1:
            pos = len(s) // 2
            ca, ga, da, va, ta, ua = visit(part[:pos])
            cb, gb, db, vb, tb, ub = visit(part[pos:])
            if len(part) > 15:
                check_three(
                    [part[:pos], part[pos:], set(order) - s],
                    source,
                    mapping,
                    ends,
                    image,
                )
            cc, bc = parameters(ta & tb, ua & ub, ends)
            d = cc - ga - gb + cg
            e = len(va & vb) - ca - cb + cx
            assert d == e + bc + deficit - da - db
            assert min(d, e) >= 0
            charges.append((log2(2 * len(s)), d, e, bc, len(ua & ub)))
        return cx, cg, deficit, v, t, u

    cx, cg, delta, _, _, u = visit(order)
    assert (cx, cg, delta) == (1, 1, 0)
    assert sum(w * (d - e - r) for w, d, e, r, _ in charges) <= 1e-8
    assert sum(a for _, _, _, _, a in charges) == sum(
        len(set(ends[e])) for e in mapping
    ) - len(u)


def main():
    rows = flag_matchings(regina.Example3.threeSphere())
    rows = (tuple(range(len(rows[0]))), *rows)
    m, y, z, _, _ = construct(tuple(rows[i] for i in (3, 0, 2, 1)))
    source, mapping, ends, image = mapped_graph(*replace(*join(m, y, z)))
    order = list(range(len(source)))
    test(source, mapping, ends, image, order)
    Random(417).shuffle(order)
    test(source, mapping, ends, image, order)
    print(
        "Checked exact deficits, weighted cancellations and three-colour ranks on two trees."
    )


if __name__ == "__main__":
    main()
