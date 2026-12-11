"""Check the arbitrary-depth twin normal form, physical provenance and sharp examples.

PYTHONPATH=/tmp/tetra-regina-runtime /Users/sasha/.venvs/global/bin/python -B \
    worklogs/verify_paired_cube_twin_normal_form.py
"""

from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import comb

from verify_all_colour_sphere_atom_series import atom
from verify_edge_orbit_sphere_registration import chambers
from verify_paired_cube_bond_splices import (
    as_table,
    native_sphere,
    occurrences,
    ordinary,
    rooted_code,
)

FIXTURE = ((1, 0, 2, 3), (1, 0, 3, 2), (2, 3, 0, 1))
LEAF = (None,) * 7


def tree_size(tree):
    return 0 if tree is None else 1 + sum(map(tree_size, tree))


def splits(n, slots):
    if slots == 0:
        if n == 0:
            yield ()
        return
    for first in range(n+1):
        for rest in splits(n-first, slots-1):
            yield (first, *rest)


@lru_cache(None)
def trees(n):
    if n == 0:
        return (None,)
    return tuple(tree for sizes in splits(n-1, 7)
                 for tree in product(*(trees(size) for size in sizes)))


def normalize(left, right, axis):
    while left is not None:
        daughters = list(LEAF)
        daughters[axis-1] = right
        for q in range(1, 8):
            if q != axis:
                daughters[(q ^ axis)-1] = left[q-1]
        left, right = left[axis-1], tuple(daughters)
    return right


def spine(tree, axis):
    length = 0
    while tree is not None:
        length += 1
        tree = tree[axis-1]
    return length


def expand(host, root, assignments, allow_loops=False):
    """Keep original site and tree roles as addresses before encoding to integers."""
    graph = {(v,): [(row[v],) for row in host] for v in range(len(host[0]))}

    def visit(slot, tree):
        if tree is None:
            return
        succ = graph.pop(slot)
        assert allow_loops or slot not in succ
        succ = [(*slot, 1 << i) if target == slot else target for i, target in enumerate(succ)]
        for row in graph.values():
            for i, target in enumerate(row):
                if target == slot:
                    row[i] = (*slot, 1 << i)
        for q in range(1, 8):
            graph[(*slot, q)] = [
                succ[i] if q == 1 << i else (*slot, q ^ (1 << i)) for i in range(3)
            ]
        for q, child in enumerate(tree, 1):
            visit((*slot, q), child)

    for v, tree in assignments:
        visit((v,), tree)
    ids = {site: i for i, site in enumerate(graph)}
    rows = tuple(tuple(ids[row[i]] for row in graph.values()) for i in range(3))
    return rows, ids[(root,)]


def groups(rows):
    result = [frozenset((v,)) for v in range(len(rows[0]))]
    for x, near in enumerate(zip(*rows)):
        for y in set(near):
            if y != x and sum(row[x] == y and row[y] == x for row in rows) >= 2:
                result[x] = frozenset((x, y))
    return result


def terminal_provenance(rows, root, allow_loops=False):
    """Follow every reduction order, recording final partitions and external arc IDs."""
    base = groups(rows)
    origins = tuple(tuple((v, i) if base[v] != base[y] else None
                          for v, y in enumerate(row)) for i, row in enumerate(rows))
    finals = set()

    def descend(current, root_pos, weights, arc_ids):
        size = len(current[0])
        options = [s for s in occurrences(current, True, boundary_loops=allow_loops)
                   if root_pos not in s and size-len(s) >= 2]
        if not options:
            order, ids = [root_pos], {root_pos: 0}
            for v in order:
                for row in current:
                    if row[v] not in ids:
                        ids[row[v]] = len(order)
                        order.append(row[v])
            finals.add((rooted_code(current, root_pos), tuple(weights[v] for v in order),
                        tuple(tuple(row[v] for v in order) for row in arc_ids)))
        for cut in options:
            keep = sorted(set(range(size)) - cut)
            ids = {v: i for i, v in enumerate(keep)}
            cap = len(keep)
            next_rows, next_arcs = [], []
            for i, row in enumerate(current):
                ports = [v for v in cut if row[v] not in cut]
                succ = [ids.get(row[v], cap) for v in keep]
                ancestry = [arc_ids[i][v] for v in keep]
                if ports:
                    port, = ports
                    succ.append(ids[row[port]])
                    ancestry.append(arc_ids[i][port])
                else:
                    assert allow_loops and sum(row[v] == v for v in cut) == 1
                    succ.append(cap)
                    ancestry.append(None)
                next_rows.append(tuple(succ))
                next_arcs.append(ancestry)
            together = groups(next_rows)
            mass = [weights[v] for v in keep] + [frozenset.union(*(weights[v] for v in cut))]
            mass = [frozenset.union(*(mass[v] for v in g)) for g in together]
            for i, row in enumerate(next_rows):
                for v, y in enumerate(row):
                    if together[v] == together[y]:
                        next_arcs[i][v] = None
                    else:
                        assert next_arcs[i][v] is not None
            descend(tuple(next_rows), ids[root_pos], mass, next_arcs)
    descend(rows, root, base, origins)
    assert len(finals) == 1
    return finals.pop()


def leaves(tree):
    if tree is None:
        return 0
    if tree == LEAF:
        return 1
    return sum(map(leaves, tree))


def check_trees():
    for n in range(5):
        expected = {}
        for tree in trees(n):
            rows, root = expand(FIXTURE, 2, [(1, tree)])
            key = rooted_code(rows, root)
            assert key not in expected
            expected[key] = spine(tree, 4) + 1
            visible = [q for q in occurrences(rows, True) if root not in q]
            rivals = sum(bool(a & b) for a, b in combinations(visible, 2))
            extra = tree is not None and tree[3] is not None and all(
                t is None for j, t in enumerate(tree) if j != 3
            )
            assert rivals == int(tree == LEAF)
            assert len(visible) - rivals == leaves(tree) + extra
        actual = Counter()
        for left_n in range(n+1):
            for left, right in product(trees(left_n), trees(n-left_n)):
                normal = normalize(left, right, 4)
                assert tree_size(normal) == n
                graph, root = expand(FIXTURE, 2, [(0, left), (1, right)])
                normalized, other_root = expand(FIXTURE, 2, [(1, normal)])
                code = rooted_code(graph, root)
                assert code == rooted_code(normalized, other_root)
                actual[code] += 1
        assert actual == expected
        print(f"{n} grafts: {len(actual)} normalized trees, {sum(actual.values())} ordered pairs")


def physical_chain(n):
    template = chambers(as_table(FIXTURE))
    graph = {(i, x): [(i, y) for y in template[x]] for i in range(n) for x in range(8)}
    for i in range(n-1):
        left, right = (i, 2), (i+1, 7)
        old_left, old_right = graph.pop(left), graph.pop(right)
        for c, (u, v) in enumerate(zip(old_left, old_right, strict=True)):
            graph[u][c], graph[v][c] = v, u
    assert all(len(set(row)) == 3 for row in graph.values())
    bl = sorted(x for x in graph if x[1] < 4)
    ids = {x: k for k, x in enumerate(bl)}
    white = {graph[x][0]: ids[x] for x in bl}
    rows = tuple(tuple(white[graph[x][c]] for x in bl) for c in (1, 2, 3))
    return rows, ids[0, 3], [(ids[i, 0], ids[i, 1]) for i in range(n)]


def check_sharp():
    assert atom(as_table(FIXTURE))
    native_sphere(FIXTURE)
    n = 4
    host, root, twins = physical_chain(n)
    assert atom(as_table(host)) and not occurrences(host, True) and not ordinary(host)
    native_sphere(host)
    final, pos = expand(host, root, [(x, LEAF) for x, y in twins])
    goal = rooted_code(final, pos)
    native_sphere(final)
    assert not ordinary(final)
    visible = occurrences(final, True)
    assert len(visible) == 2*n
    assert terminal_provenance(final, pos)[0] == rooted_code(host, root)
    for ell in range(n+1):
        old_hosts = set()
        witnesses = 0
        for new_indices in combinations(range(n), ell):
            new = set(new_indices)
            old_assignments = [(twins[i][0], LEAF) for i in range(n) if i not in new]
            old, old_root = expand(host, root, old_assignments)
            assert len(occurrences(old, True)) == 2*(n-ell)
            old_hosts.add(rooted_code(old, old_root))
            for bits in product((0, 1), repeat=ell):
                new_assignments = [(twins[i][bit], LEAF) for i, bit in zip(new_indices, bits)]
                out, p = expand(host, root, old_assignments + new_assignments)
                assert rooted_code(out, p) == goal
                witnesses += 1
        assert len(old_hosts) == comb(n, ell) and witnesses == (1 << ell) * comb(n, ell)
    print("Four twin groups: exact one-layer equality for every split of four old/new grafts.")


def check_degenerate():
    p = (1, 0, 3, 2)
    inputs = (
        ((p, p, (1, 2, 0, 3)), 2, 0),  # one third-colour arc from 0 to 1
        ((p, p, (0, 2, 1, 3)), 2, 1),  # loop at the frozen twin 0
        (FIXTURE, 0, 1),                # frozen root is on the twin pair
    )
    for host, root, x in inputs:
        native_sphere(host)
        nested = list(LEAF)
        nested[3] = LEAF
        out, r = expand(host, root, [(x, tuple(nested))])
        native_sphere(out)
        assert terminal_provenance(out, r)[0] == rooted_code(host, root)
    left, right = list(LEAF), list(LEAF)
    left[3] = LEAF
    right[1] = LEAF
    both, r = expand(FIXTURE, 2, [(0, tuple(left)), (1, tuple(right))])
    native_sphere(both)
    assert terminal_provenance(both, r)[0] == rooted_code(FIXTURE, 2)
    print("Rooted, loop and single-direction twin incidences verified by native spheres and all orders.")


if __name__ == "__main__":
    check_trees()
    check_sharp()
    check_degenerate()
