"""Verify the joint ordinary/paired cube formula on actual closed sphere graphs.

    PYTHONPATH=/tmp/tetra-regina-runtime /Users/sasha/.venvs/global/bin/python -B \
        worklogs/verify_joint_cube_erasure.py --through 4
"""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import permutations, product
from math import prod

from verify_all_colour_sphere_atom_series import atom, canonical
from verify_edge_orbit_sphere_registration import triangulation
from verify_paired_cube_bond_splices import (
    as_table,
    cube,
    native_sphere,
    occurrences,
    ordinary,
    rooted_code,
)
from verify_paired_cube_twin_normal_form import (
    LEAF,
    expand,
    groups,
    physical_chain,
    terminal_provenance,
)

LARGER = (LEAF,) + (None,) * 6
WEIGHTS = (1, 2, 3)


def cut_classes(moves):
    """Group physical edges by equality of their fundamental-cycle bit vectors."""
    rows = as_table(moves)
    size = len(rows[0])
    edges = [(v, size+y, (c, v)) for c, row in enumerate(rows) for v, y in enumerate(row)]
    adjacent = [[] for _ in range(2*size)]
    for idx, (u, v, _) in enumerate(edges):
        adjacent[u].append((v, idx))
        adjacent[v].append((u, idx))
    parent = {0: None}
    ingress = {}
    order = [0]
    for u in order:
        for v, e in adjacent[u]:
            if v not in parent:
                parent[v] = u
                ingress[v] = e
                order.append(v)
    assert len(order) == 2*size
    tree = set(ingress.values())
    vectors = [0] * len(edges)
    loads = [0] * len(order)
    bit = 1
    for e, (u, v, _) in enumerate(edges):
        if e not in tree:
            vectors[e] = bit
            loads[u] ^= bit
            loads[v] ^= bit
            bit <<= 1
    for v in reversed(order[1:]):
        vectors[ingress[v]] = loads[v]
        loads[parent[v]] ^= loads[v]
    assert all(vectors)
    classes = defaultdict(list)
    for vec, (_, _, e) in zip(vectors, edges):
        classes[vec].append(e)
    result = []
    for members in classes.values():
        if len(members) > 1:
            colours = {c for c, _ in members}
            assert len(colours) == 1
            result.append((colours.pop(), frozenset(v for _, v in members)))
    return result


def rooted_slots(moves, root, all_sites=False):
    size = len(moves[0])
    parts = groups(moves)
    order = [root]
    seen = {root}
    for x in order:
        for row in moves:
            if row[x] not in seen:
                seen.add(row[x])
                order.append(row[x])
    assert len(order) == size
    active = set()
    for group in set(parts):
        possible = [x for x in order if x in group and x != root and (all_sites or all(r[x] != x for r in moves))]
        if possible:
            active.add(possible[-1])
    return sorted(active)


def crosscheck(moves, root=0, all_sites=False):
    size = len(moves[0])
    classes = cut_classes(moves)
    assert bool(classes) != atom(as_table(moves))
    active = rooted_slots(moves, root, all_sites)
    triples = [(x, a) for x, (a, b, c) in enumerate(zip(*moves)) if a == b == c]
    ordinary_core = [s for s in ordinary(moves) if root not in s]
    assert size <= 8 or not ordinary_core
    w, h = sum(WEIGHTS[1:]), WEIGHTS[2]
    total = assignments = 0
    for code in product(range(3), repeat=len(active)):
        states = [0] * size
        for x, state in zip(active, code):
            states[x] = state
        predicted_cuts = any(c or sum(not states[x] for x in group) >= 2 for c, group in classes)
        predicted_count = len(ordinary_core) if not any(code) else 0
        predicted_count += sum((states[x] == 1 and states[y] == 0) or
                               (states[x] == 0 and states[y] == 1 and x != root)
                               for x, y in triples)
        plans = [(x, (None, LEAF, LARGER)[state]) for x, state in zip(active, code)]
        out, out_root = expand(moves, root, plans, allow_loops=all_sites)
        actual_cuts = cut_classes(out)
        assert predicted_cuts == bool(actual_cuts), (moves, code, classes, actual_cuts)
        # The ordinary-overlap formula applies exactly when non-c cuts
        # are absent. Non-c obstructions already exclude every decoration.
        if not any(c for c, _ in classes):
            actual_count = sum(out_root not in s for s in ordinary(out))
            assert predicted_count == actual_count, (moves, code, predicted_count, actual_count)
            if not actual_cuts and not actual_count:
                total += prod(WEIGHTS[j] for j in code)
        assignments += 1

    expected = 0
    if not any(c for c, _ in classes):
        involved = set()
        factors = []
        for _, group in classes:
            involved.update(group)
            frozen = group - set(active)
            factor = w**len(group) if not frozen else 0
            for v in group:
                if frozen - {v}:
                    continue
                d = sum(y == v or (x == v and v != root) for x, y in triples)
                factor += w**(len(group)-1-d) * h**d
            factors.append(factor)
        expected = (1+w)**len(set(active)-involved) * prod(factors)
        if ordinary_core:
            expected -= 1
    assert expected == total, (moves, classes, expected, total)
    return assignments, bool(classes), bool(triples)


def check_small(n, all_sites=False):
    counts = Counter()
    seen = set()
    for rows in product(permutations(range(n)), repeat=3):
        key = canonical(as_table(rows))
        if key is None or key in seen:
            continue
        seen.add(key)
        tri = triangulation(as_table(rows))
        if not (tri.isValid() and tri.isClosed() and tri.isSphere()):
            continue
        assignments, was_reducible, has_triple = crosscheck(rows, all_sites=all_sites)
        counts["sphere hosts"] += 1
        counts["state assignments"] += assignments
        counts["nonatom hosts"] += was_reducible
        counts["hosts with triple"] += has_triple
    print(n, "sheets", dict(counts), flush=True)


def fixtures():
    for n in (5, 6):
        row = tuple((i+1) % n for i in range(n))
        assert triangulation(as_table((row, row, row))).isSphere()
        crosscheck((row, row, row))
    # Q4 has its ordinary root-complement but its paired inverse is excluded at size eight.
    q = cube(3)
    assert len(ordinary(q)) == 16
    assert all(len(q[0])-len(s) == 1 for s in occurrences(q, True))
    # Full direct expansion costs 3^7 trials here. All sites are symmetric
    # and any single nonempty slot destroys the old ordinary occurrence.
    for x in range(1, 8):
        for t in (LEAF, LARGER):
            out, root = expand(q, 0, [(x, t)])
            assert not cut_classes(out) and not [s for s in ordinary(out) if root not in s]
    print("Cyclic triple classes and all eligible slots of the exceptional Q4 checked.", flush=True)


def split_triple(rows, sheet):
    """Subdivide a c-edge by the physical triple B_x,W_y, with x=sheet and y fresh."""
    fresh = len(rows[0])
    result = []
    for row in rows:
        extended = list(row)
        extended[sheet] = fresh
        extended.append(row[sheet])
        result.append(tuple(extended))
    return tuple(result), fresh


def check_generalized():
    host, root, twins = physical_chain(3)
    assert not occurrences(host, True, boundary_loops=True)
    selected = [x for x in range(len(host[0])) if x != root and any(r[x] == x for r in host)]
    assert len(selected) == 3 and all(len(groups(host)[x]) == 1 for x in selected)
    ordinary_plans = [(twins[0][0], LARGER)]
    for ell in range(1, 4):
        plans = list(ordinary_plans)
        split = host
        for x in selected[:ell]:
            split, y = split_triple(split, x)
            plans.append((y, LEAF))
        src, sroot = expand(split, root, plans)
        dst, droot = expand(host, root, ordinary_plans + [(x, LEAF) for x in selected[:ell]],
                            allow_loops=True)
        assert len(src[0])-len(dst[0]) == ell
        assert len([a for a in ordinary(src) if sroot not in a]) == ell
        assert not ordinary(dst) and not cut_classes(src) and not cut_classes(dst)
        native_sphere(src)
        native_sphere(dst)
        assert terminal_provenance(dst, droot, allow_loops=True)[0] == rooted_code(host, root)

    # Two ordinary leaves flanking one empty in a 3-edge reference cut class.
    # Replace the path of three sheets by one looped slot bearing two graft nodes.
    x = selected[0]
    split, mid = split_triple(host, x)
    split, last = split_triple(split, mid)
    src, sr = expand(split, root, [(x, LEAF), (last, LEAF), *ordinary_plans])
    dst, dr = expand(host, root, [(x, LARGER), *ordinary_plans], allow_loops=True)
    assert len(src[0]) - len(dst[0]) == 2
    assert len([a for a in ordinary(src) if sr not in a]) == 2
    assert not ordinary(dst) and not cut_classes(src) and not cut_classes(dst)
    native_sphere(src)
    native_sphere(dst)
    assert terminal_provenance(dst, dr, allow_loops=True)[0] == rooted_code(host, root)
    # The root-only exception shortens a directed predecessor chain. The
    # previous cap remains a leaf while the new black root stays empty.
    split, current_root = host, root
    predecessors = []
    for length in range(1, 5):
        predecessors.append(current_root)
        split, current_root = split_triple(split, current_root)
        rooted, r = expand(split, current_root, [(v, LEAF) for v in predecessors])
        assert len(rooted[0]) == len(host[0]) + 7*length
        assert sum(r not in s for s in ordinary(rooted)) == 1
        assert not cut_classes(rooted)
        native_sphere(rooted)
    print("Looped cubes, mixed inverses, one- and two-triple savings and absorbing root paths verified.", flush=True)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=3, choices=(3, 4))
    parser.add_argument('--all-sites', action='store_true', help='also check cubes at looped sheets')
    args = parser.parse_args()
    limit = args.through
    for n in range(3, limit+1):
        check_small(n, args.all_sites)
    fixtures()
    check_generalized()
