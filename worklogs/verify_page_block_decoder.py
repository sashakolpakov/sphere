"""Decode original tetrahedra from two joined plane maps on barycentric flags."""

from collections import Counter
from itertools import combinations, permutations
from random import Random

import regina

from verify_derangement_template import chambers
from verify_planar_anchor_schreier_lifts import connected_planar, relative
from verify_simultaneous_expanding_anchor import adjacent_flags, regina_table
from verify_two_planar_pages import cycles
from verify_zero_cost_page_joins import cancel, components, join_sites, swap_outputs


def residues(table, colours):
    return components(tuple(tuple(row[c] for row in table) for c in colours))


def barycentric_rows(tri, seed):
    flags = [(t, p) for t in range(tri.size()) for p in permutations(range(4))]
    index = {flag: i for i, flag in enumerate(flags)}
    table = []
    for t, p in flags:
        x, y, z = adjacent_flags(p)
        tet = tri.tetrahedron(t)
        tet_next = tet.adjacentTetrahedron(p[-1]).index()
        g = tet.adjacentGluing(p[-1])
        across = (tet_next, tuple(g[i] for i in p))
        table.append(tuple(index[f] for f in ((t, x), (t, z), (t, y), across)))

    signs = {0: 0}
    todo = [0]
    while todo:
        b = todo.pop()
        for w in table[b]:
            if w not in signs:
                signs[w] = 1 - signs[b]
                todo.append(w)
            assert signs[b] != signs[w]
    assert len(signs) == len(table)
    black = [b for b in range(len(flags)) if signs[b] == 0]
    Random(seed).shuffle(black)
    # Use rank 0 to identify white and black, independently of any flag numbering.
    white_labels = {table[b][0]: j for j, b in enumerate(black)}
    rows = tuple(tuple(white_labels[table[b][c]] for b in black) for c in range(4))
    patches = {}
    for j, b in enumerate(black):
        t, p = flags[b]
        face = tri.tetrahedron(t).triangle(p[-1]).index()
        patches.setdefault(face, set()).add(j)
    return rows, set(map(frozenset, patches.values()))


def edge_blocks(matching, rotation):
    """Cycle-matroid components from fundamental cycles of a spanning tree."""
    vertices = {x: c[0] for c in cycles(rotation) for x in c}
    forest = {v: [] for v in vertices.values()}
    edges = [(x, y) for x, y in enumerate(matching) if x < y]
    linked = {x: set() for x, _ in edges}
    for edge, mate in edges:
        a, b = vertices[edge], vertices[mate]
        parent = {a: None}
        stack = [a]
        while stack and b not in parent:
            v = stack.pop()
            for w, old_edge in forest[v]:
                if w not in parent:
                    parent[w] = (v, old_edge)
                    stack.append(w)
        if b not in parent:
            forest[a].append((b, edge))
            forest[b].append((a, edge))
            continue
        while b != a:
            b, old_edge = parent[b]
            linked[edge].add(old_edge)
            linked[old_edge].add(edge)
    blocks = []
    remaining = set(linked)
    while remaining:
        first = min(remaining)
        found = {first}
        stack = [first]
        while stack:
            others = linked[stack.pop()] - found
            found.update(others)
            stack.extend(others)
        remaining -= found
        blocks.append(frozenset(p for e in found for p in (e, matching[e])))
    return blocks


def unsplice(matching, rotation, tetrahedral):
    blocks = edge_blocks(matching, rotation)
    original = [None] * len(rotation)
    for block in blocks:
        local = [[p for p in c if p in block] for c in cycles(rotation)]
        local = [c for c in local if c]
        for c in local:
            for p, r in zip(c, c[1:] + c[:1]):
                original[p] = r
        if tetrahedral:
            assert sorted(map(len, local)) == [3] * 4
            vertices = {p: c[0] for c in local for p in c}
            edges = [frozenset((vertices[p], vertices[matching[p]])) for p in block if p < matching[p]]
            assert len(set(edges)) == 6 and all(len(e) == 2 for e in edges)
        else:
            assert all(len(c) == 2 for c in local)
    assert None not in original
    return tuple(original), blocks


def decode_tetrahedra(rows):
    """Join old facets using the restored rank-3 flag crossings and local corners."""
    table = chambers(rows)
    cells = sorted(residues(table, (0, 1, 2)), key=min)
    corners = residues(table, (1, 2))
    sides = residues(table, (0, 2))
    cell = {f: t for t, block in enumerate(cells) for f in block}
    corner = {}
    for block in cells:
        local = sorted((c for c in corners if c <= block), key=min)
        assert len(block) == 24 and len(local) == 4
        for i, c in enumerate(local):
            corner.update((f, i) for f in c)

    tri = regina.Triangulation3()
    tetra = [tri.newTetrahedron() for _ in cells]
    for side in sides:
        t = cell[min(side)]
        across = {table[f][3] for f in side}
        assert frozenset(across) in sides and len(side) == 6
        w = cell[min(across)]
        rule = {corner[f]: corner[table[f][3]] for f in side}
        assert len(rule) == len(set(rule.values())) == 3
        assert all(rule[corner[f]] == corner[table[f][3]] for f in side)
        missing, = set(range(4)) - rule.keys()
        opposite, = set(range(4)) - set(rule.values())
        rule[missing] = opposite
        if (t, missing) < (w, opposite):
            tetra[t].join(missing, tetra[w], regina.Perm4(*(rule[j] for j in range(4))))
    assert tri.isClosed()
    return tri


def check(tri, seed, order, choose):
    old, patches = barycentric_rows(tri, seed)
    rows = old
    assert patches == components(rows[2:]) and all(len(p) == 6 for p in patches)
    start_relative = relative(old[2], old[3])
    assert all(len(c) == 2 for c in cycles(start_relative))
    spent = set()
    steps = []
    for page in order:
        count = 0
        while sites := join_sites(rows, page):
            u = choose(sites)
            v = rows[5 - page][u]
            p = rows[page].index(v)
            assert start_relative[u] == p and spent.isdisjoint((u, p))
            spent.update((u, p))
            fresh = swap_outputs(rows[page], u, p)
            joined = tuple(fresh if c == page else row for c, row in enumerate(rows))
            assert cancel(rows, u, v) == cancel(joined, u, v)
            rows = joined
            assert components(rows[2:]) == patches
            count += 1
        steps.append(count)
    new_relative = relative(rows[2], rows[3])
    assert all(new_relative[j] == (j if j in spent else start_relative[j])
               for j in range(len(new_relative)))
    for page in order:
        assert connected_planar((rows[0], rows[1], rows[page]))
    for patch in patches:
        a_type, d_type = (sorted(len(c) for c in cycles(row) if c[0] in patch) for row in rows[2:])
        assert a_type in ([3, 3], [6])
        assert d_type in ([2, 2, 2], [2, 4], [6])

    a, tetra_blocks = unsplice(rows[1], rows[2], True)
    d, edge_blocks_found = unsplice(rows[1], rows[3], False)
    assert a == old[2] and d == old[3]
    assert len(tetra_blocks) == tri.size()
    assert sorted(len(b) // 2 for b in edge_blocks_found) == sorted(e.degree() for e in tri.edges())
    restored = decode_tetrahedra((rows[0], rows[1], a, d))
    assert restored.isoSig() == tri.isoSig()
    final = regina_table(chambers(rows))
    assert final.homology() == tri.homology() and final.isSphere() == tri.isSphere()
    return len(spent) // 2


def check_tree_pairs(tri):
    old, _ = barycentric_rows(tri, 17)
    pairs = [tuple(c) for c in cycles(relative(old[2], old[3]))]
    trees = []
    for page in (2, 3):
        number = len(components((old[1], old[page])))
        options = []
        for selection in combinations(pairs, number - 1):
            rotation = old[page]
            for u, p in selection:
                rotation = swap_outputs(rotation, u, p)
            if len(components((old[1], rotation))) == 1:
                options.append((set(selection), rotation))
        trees.append(options)
    predicted = []
    for a_ids, a in trees[0]:
        for d_ids, d in trees[1]:
            if a_ids.isdisjoint(d_ids):
                predicted.append(old[:2] + (a, d))
    assert len(predicted) == len(set(predicted))

    # Exhaust all orders of all legal joins and compare actual terminal tables.
    todo, seen, terminal = [old], {old}, set()
    while todo:
        rows = todo.pop()
        following = set()
        for page in (2, 3):
            for u in join_sites(rows, page):
                v = rows[5 - page][u]
                new_page = swap_outputs(rows[page], u, rows[page].index(v))
                following.add(tuple(new_page if c == page else r for c, r in enumerate(rows)))
        if not following:
            terminal.add(rows)
        todo.extend(following - seen)
        seen.update(following)
    assert set(predicted) == terminal
    return len(terminal)


def main():
    cases = (regina.Example3.threeSphere(), regina.Example3.lens(5, 2),
             regina.Example3.lens(3, 1), regina.Example3.sphereBundle(),
             regina.Example3.simplicialSphere())
    runs = Counter()
    for tri in cases:
        for i, order in enumerate(((2, 3), (3, 2))):
            for j, choose in enumerate((min, max)):
                runs[tri.isoSig()] += check(tri, 41 + 2 * i + j, order, choose)
    print(f"{4 * len(cases)} complete joins, {sum(runs.values())} verified moves")
    for name, moves in runs.items():
        print(f"{name} recovered after both page orders, {moves} moves across four runs")
    for tri in cases:
        if tri.size() <= 2:
            print(f"{tri.isoSig()} has {check_tree_pairs(tri)} distinct paired-tree outputs")


if __name__ == "__main__":
    main()
