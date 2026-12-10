"""Verify the native sphere tables and the rooted inverse of nested chamber replacements.

    PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_nested_chamber_replacement.py

The inverse gets the scrambled coloured graph, its untouched black root and
the donor catalogue. It tests all embeddings of each cap-deleted pattern by
colour propagation, without receiving insertion marks or graft histories.
"""

from itertools import combinations, permutations
from random import Random

from verify_edge_orbit_sphere_registration import chambers, cycles, regina, relative


def graph(rows):
    return {v: tuple(row) for v, row in enumerate(chambers(rows))}


def traversal(g, root):
    order = [root]
    seen = {root}
    for v in order:
        for w in g[v]:
            if w not in seen:
                order.append(w)
                seen.add(w)
    assert len(order) == len(g)
    return order


def canonical(g, root):
    order = traversal(g, root)
    name = {v: i for i, v in enumerate(order)}
    return tuple(tuple(name[w] for w in g[v]) for v in order)


def native(g):
    tri = regina.Triangulation3()
    tetra = {v: tri.newTetrahedron() for v in g}
    for v, row in g.items():
        for c, w in enumerate(row):
            assert g[w][c] == v and v != w
            if v < w:
                tetra[v].join(c, tetra[w], regina.Perm4())
    assert tri.isValid() and tri.isClosed() and tri.isSphere()
    return tri.isoSig()


def four_edge_connected(g):
    # Every two-edge cut of a bipartite four-coloured table uses one
    # colour: the signed shore imbalance is the same for all colours.
    # All cuts have even cardinality since every degree is four.
    root = next(iter(g))
    for c in range(4):
        edges = [(v, row[c]) for v, row in g.items() if v < row[c]]
        for first, second in combinations(edges, 2):
            blocked = {*first, *second}
            seen, queue = {root}, [root]
            for v in queue:
                for k, w in enumerate(g[v]):
                    if k == c and v in blocked:
                        continue
                    if w not in seen:
                        seen.add(w)
                        queue.append(w)
            if len(seen) != len(g):
                return False
    return True


def donors():
    # The first fixture is the positive s=4 example from the rigid
    # donor census. Its colour permutations give ALL eight rooted types.
    rows = ((0, 1, 2, 3), (0, 2, 3, 1), (1, 0, 3, 2), (2, 3, 0, 1))
    cap = 1
    catalogue = []
    keys = set()
    for ordering in permutations(rows):
        g = graph(ordering)
        key = canonical(g, cap)
        if key in keys:
            continue
        assert len(set(g[cap])) == 4 and four_edge_connected(g)
        assert all(
            len(cycles(relative(p, q))) > 1 for p, q in combinations(ordering, 2)
        )
        # Only the tiny donor uses exhaustive shores. With eight
        # vertices the nontrivial odd shores have size three or five.
        for shore in combinations(g, 3):
            assert sum(w not in shore for v in shore for w in g[v]) != 4
        assert native(g) == "iLvAQPcbeffgghhhaaaaaaaaa"
        keys.add(key)
        catalogue.append((g, cap, traversal(g, cap)[1:]))
    assert len(catalogue) == 8
    return catalogue


def replace_slot(g, slot, donor):
    inside, cap, roles = donor
    outside = g.pop(slot)
    next_id = max(g) + 1
    image = {v: next_id + i for i, v in enumerate(roles)}
    for v in roles:
        g[image[v]] = tuple(
            outside[c] if w == cap else image[w] for c, w in enumerate(inside[v])
        )
    for c, w in enumerate(outside):
        row = list(g[w])
        assert row[c] == slot
        row[c] = image[inside[cap][c]]
        g[w] = tuple(row)
    return [image[v] for v in roles]


def expand(g, vertices, forest, catalogue, reverse=False):
    for slot in sorted(forest, reverse=reverse):
        kind, children = forest[slot]
        new = replace_slot(g, vertices[slot], catalogue[kind])
        expand(g, new, children, catalogue, reverse)


def candidate(g, root, donor, seed):
    """Force the internal colour map from the rank-zero cap neighbour."""
    pattern, cap, _ = donor
    first = pattern[cap][0]
    image, used, queue = {first: seed}, {seed}, [first]
    for v in queue:
        for c, w in enumerate(pattern[v]):
            if w == cap:
                continue
            dst = g[image[v]][c]
            if w in image:
                if image[w] != dst:
                    return None
            elif dst in used or dst == root:
                return None
            else:
                image[w] = dst
                used.add(dst)
                queue.append(w)
    assert len(image) == len(pattern) - 1
    boundary = [g[image[pattern[cap][c]]][c] for c in range(4)]
    if any(w in used for w in boundary):
        return None
    return image, boundary


def recover(original, root, catalogue, reverse=False):
    g, records = dict(original), {}
    parallel_rounds = 0
    while True:
        matches = []
        for kind, donor in enumerate(catalogue):
            for seed in g:
                if seed == root:
                    continue
                match = candidate(g, root, donor, seed)
                if match is not None:
                    matches.append((kind, *match))
        if not matches:
            break
        shores = [set(image.values()) for _, image, _ in matches]
        assert all(a.isdisjoint(b) for a, b in combinations(shores, 2))
        parallel_rounds += len(matches) > 1
        kind, image, boundary = matches[-1 if reverse else 0]
        new = max(g) + 1
        children = {
            i: records.pop(image[v])
            for i, v in enumerate(catalogue[kind][2])
            if image[v] in records
        }
        records[new] = (kind, children)
        for v in image.values():
            del g[v]
        g[new] = tuple(boundary)
        for c, v in enumerate(boundary):
            row = list(g[v])
            row[c] = new
            g[v] = tuple(row)
    slots = traversal(g, root)
    forest = {i: records[v] for i, v in enumerate(slots) if v in records}
    return canonical(g, root), forest, parallel_rounds


def scramble(g, root, rng):
    names = list(range(len(g)))
    rng.shuffle(names)
    old_order = list(g)
    rng.shuffle(old_order)
    relabel = dict(zip(old_order, names, strict=True))
    return {relabel[v]: tuple(relabel[w] for w in g[v]) for v in old_order}, relabel[
        root
    ]


def main():
    catalogue = donors()
    rng = Random(21041)
    leaf_a, leaf_b = (0, {}), (1, {})
    # Daughter slots are all seven BFS-ordered surviving donor chambers,
    # from both shores. Core slots use the traversal from its black root.
    cases = (
        (3, {}),
        (3, {1: leaf_b, 3: (0, {5: leaf_a}), 5: leaf_a}),
        (
            4,
            {
                1: (
                    0,
                    {i: (1, {2: leaf_a}) if i in (1, 6) else leaf_b for i in range(7)},
                ),
                4: (1, {4: (0, {0: leaf_b})}),
            },
        ),
    )
    for n, forest in cases:
        ident = tuple(range(n))
        shift = tuple(range(1, n)) + (0,)
        core = graph((ident, ident, shift, shift))
        assert len(cycles(relative(ident, shift))) == 1
        start, slots = canonical(core, 0), traversal(core, 0)
        assert 0 not in forest
        native(core)
        final = dict(core)
        expand(final, slots, forest, catalogue)
        assert four_edge_connected(final)
        signature = native(final)
        other_order = dict(core)
        expand(other_order, slots, forest, catalogue, reverse=True)
        assert canonical(other_order, 0) == canonical(final, 0)
        for _ in range(3):
            scrambled, root = scramble(final, 0, rng)
            assert native(scrambled) == signature
            for reverse in (False, True):
                got, history, parallel = recover(scrambled, root, catalogue, reverse)
                assert got == start and history == forest
                assert bool(parallel) == (len(forest) > 1)
        print(
            f"{len(core)}→{len(final)} tetrahedra: native sphere, 4-edge connectivity, "
            "rooted core and every graft slot verified"
        )


if __name__ == "__main__":
    main()
