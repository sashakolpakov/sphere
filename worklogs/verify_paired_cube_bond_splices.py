"""Check paired cube splicing, native spheres, and all exposed cube patches.

PYTHONPATH=/tmp/tetra-regina-runtime /Users/sasha/.venvs/global/bin/python -B \
    worklogs/verify_paired_cube_bond_splices.py
"""

from itertools import combinations

from verify_edge_orbit_sphere_registration import (
    chambers,
    flag_rows,
    inverse,
    relative,
    triangulation,
)


def cube(dimension):
    return tuple(
        tuple(v ^ (1 << i) for v in range(1 << dimension)) for i in range(dimension)
    )


def splice(host, slot, donor, cap):
    """Replace one simple reference pair of host by a punctured donor."""
    keep = [(0, v) for v in range(len(host[0])) if v != slot]
    keep += [(1, v) for v in range(len(donor[0])) if v != cap]
    ids = {key: i for i, key in enumerate(keep)}
    rows = []
    for a, b in zip(host, donor, strict=True):
        assert a[slot] != slot and b[cap] != cap
        row = []
        for side, v in keep:
            if side == 0:
                key = (1, b[cap]) if a[v] == slot else (0, a[v])
            else:
                key = (0, a[slot]) if b[v] == cap else (1, b[v])
            row.append(ids[key])
        assert sorted(row) == list(range(len(keep)))
        rows.append(tuple(row))
    return tuple(rows), ids


def occurrences(moves, check_inverse, boundary_loops=False):
    """Find induced Q_d minus its origin by propagating every possible chart."""
    size = len(moves[0])
    chart = range(1, 1 << len(moves))
    backward = tuple(map(inverse, moves)) if check_inverse else moves
    found = set()
    for seed in range(size):
        address = {1: seed}
        work = [1]
        for x in work:
            for i, row in enumerate(moves):
                y = x ^ (1 << i)
                if y and y not in address:
                    address[y] = row[address[x]]
                    work.append(y)
        cells = frozenset(address.values())
        if len(cells) != len(chart):
            continue
        for x in chart:
            v = address[x]
            for i, (row, back) in enumerate(zip(moves, backward, strict=True)):
                y = x ^ (1 << i)
                if y:
                    if row[v] != address[y] or back[v] != address[y]:
                        break
                elif (row[v] in cells or back[v] in cells) and not (
                    boundary_loops and row[v] == back[v] == v
                ):
                    break
            else:
                continue
            break
        else:
            found.add(cells)
    return found


def as_table(rows):
    return (tuple(range(len(rows[0]))), *rows)


def ordinary(rows):
    native = chambers(as_table(rows))
    return occurrences(tuple(zip(*native)), False)


def cap_side(rows, side):
    """Reassemble the complementary table, with the contracted sheet named last."""
    keep = sorted(set(range(len(rows[0]))) - set(side))
    cap = len(keep)
    ids = {v: i for i, v in enumerate(keep)}
    result = []
    for row in rows:
        outside = [row[v] for v in side if row[v] not in side]
        assert len(outside) == 1
        result.append(tuple([ids.get(row[v], cap) for v in keep] + [ids[outside[0]]]))
    return tuple(result)


def rooted_code(rows, root):
    order = [root]
    seen = {root}
    for v in order:
        for row in rows:
            if row[v] not in seen:
                seen.add(row[v])
                order.append(row[v])
    assert len(order) == len(rows[0])
    ids = {v: i for i, v in enumerate(order)}
    return tuple(tuple(ids[row[v]] for row in rows) for v in order)


def strong_after_two(rows):
    size = len(rows[0])
    for removed in combinations(range(size), 2):
        start = next(v for v in range(size) if v not in removed)
        for moves in (rows, tuple(map(inverse, rows))):
            queue, seen = [start], {start, *removed}
            for v in queue:
                for row in moves:
                    if row[v] not in seen:
                        seen.add(row[v])
                        queue.append(row[v])
            if len(seen) != size:
                return False
    return True


def native_sphere(rows):
    t = triangulation(as_table(rows))
    assert t.isValid() and t.isClosed() and t.isSphere()
    return t


def check_rival():
    host = ((1, 0, 2, 3), (1, 0, 3, 2), (2, 3, 0, 1))
    assert native_sphere(host).isoSig() == "iLLzQPcceeffghhhaaaaaaaaa"
    glued, ids = splice(host, 0, cube(3), 0)
    native_sphere(glued)
    root = ids[0, 2]
    choices = sorted(occurrences(glued, True), key=sorted)
    assert len(choices) == 2 and len(choices[0] & choices[1]) == 6
    assert not ordinary(glued)
    for side in choices:
        assert root not in side
        new_root = sorted(set(range(len(glued[0]))) - side).index(root)
        assert rooted_code(cap_side(glued, side), new_root) == rooted_code(host, 2)
    print("Four-pair host: two genuinely overlapping paired inverses agree.")

    doubly, newids = splice(glued, ids[0, 1], cube(3), 0)
    native_sphere(doubly)
    assert not ordinary(doubly)
    patches = occurrences(doubly, True)
    assert len(patches) == 2 and not set.intersection(*map(set, patches))
    assert newids[0, root] not in set.union(*map(set, patches))
    print("Two simultaneous neighbours give two disjoint physical paired inverses.")


def check_cube():
    host = cube(3)
    assert native_sphere(host).size() == 16 and strong_after_two(host)
    assert len(occurrences(host, True)) == 8 and len(ordinary(host)) == 16
    graph, ids = splice(host, 0, host, 0)
    graph, ids2 = splice(graph, ids[1, 1], host, 0)
    native_sphere(graph)
    assert strong_after_two(graph) and not ordinary(graph)
    root = ids2[0, ids[0, 7]]
    patches = [p for p in occurrences(graph, True) if root not in p]
    assert len(patches) == 1
    smaller = cap_side(graph, patches[0])
    smaller_root = sorted(set(range(len(graph[0]))) - patches[0]).index(root)
    patches = [p for p in occurrences(smaller, True) if smaller_root not in p]
    assert len(patches) == 1
    original = cap_side(smaller, patches[0])
    assert rooted_code(original, 0) == rooted_code(host, 0)
    print("Nested cross-polytopes: sphere, 3-vertex strength and both inverse levels.")


def check_flags():
    # Two tetrahedra glued along their complete boundary have four parallel
    # dual edges. This tests the multiple-adjacency case in the line graph.
    t = native_sphere(((0,), (0,), (0,)))
    raw, _ = flag_rows(t, 482)
    # flag_rows lists ranks 1,2,3,0; normalize rank 3 as the identity.
    moves = tuple(relative(raw[2], row) for row in (raw[3], raw[0], raw[1]))
    assert native_sphere(moves).size() == 48 and strong_after_two(moves)
    size = len(moves[0])
    a, b, c = moves
    assert a == inverse(a) and b == inverse(b)
    seams = set()
    for p in range(size):
        if p > a[p]:
            continue
        for q in range(size):
            if q > b[q]:
                continue
            unseen = set(range(size))
            components = []
            while unseen:
                start = min(unseen)
                queue = [start]
                unseen.remove(start)
                for v in queue:
                    for row, mark in ((a, p), (b, q)):
                        if min(v, row[v]) != mark and row[v] in unseen:
                            unseen.remove(row[v])
                            queue.append(row[v])
                components.append(set(queue))
            for mask in range(1, (1 << len(components)) - 1):
                side = set.union(
                    *(comp for i, comp in enumerate(components) if mask >> i & 1)
                )
                if all(sum(row[v] not in side for v in side) == 1 for row in (a, b, c)):
                    seams.add(frozenset(side))
    assert len(seams) == 2 * size and all(len(s) in (1, size - 1) for s in seams)
    print("Flagged two-tetrahedron atom: all 48 oriented clean cuts are trivial.")


if __name__ == "__main__":
    check_rival()
    check_cube()
    check_flags()
