"""Verify the 24-sheet sphere donor and recover its balanced six-face splices.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_five_connected_bipyramid_puncture.py
"""

from collections import Counter, deque
from random import Random

from verify_edge_orbit_sphere_registration import inverse, triangulation
from verify_punctured_schreier_sphere_cores import punctured_strong

DONOR = (
    (
        1,
        3,
        5,
        0,
        9,
        11,
        12,
        8,
        13,
        15,
        16,
        2,
        17,
        7,
        19,
        4,
        20,
        6,
        21,
        22,
        10,
        23,
        14,
        18,
    ),
    (
        1,
        3,
        6,
        0,
        10,
        12,
        11,
        8,
        14,
        16,
        15,
        2,
        17,
        19,
        7,
        4,
        20,
        5,
        21,
        22,
        9,
        23,
        13,
        18,
    ),
    (
        2,
        4,
        7,
        8,
        11,
        9,
        10,
        0,
        15,
        13,
        14,
        1,
        18,
        5,
        6,
        3,
        21,
        19,
        20,
        23,
        12,
        22,
        16,
        17,
    ),
)
CAP = 5
HOST = ((1, 0, 2, 3), (1, 0, 3, 2), (2, 3, 0, 1))


def native(rows):
    size = len(rows[0])
    assert all(sorted(row) == list(range(size)) for row in rows)
    tri = triangulation((tuple(range(size)), *rows))
    assert tri.isValid() and tri.isClosed() and tri.isSphere()
    return tri


def strong(rows, sites):
    for directions in (rows, tuple(inverse(row) for row in rows)):
        todo = [min(sites)]
        reached = set(todo)
        for v in todo:
            for row in directions:
                w = row[v]
                if w in sites and w not in reached:
                    reached.add(w)
                    todo.append(w)
        if reached != sites:
            return False
    return True


def mincut_at_cap():
    # Undirected unit capacities count each directed arc once, including parallels.
    size = len(DONOR[0])
    capacities = [Counter() for _ in range(size)]
    for row in DONOR:
        for i, j in enumerate(row):
            if CAP not in (i, j) and i != j:
                capacities[i][j] += 1
                capacities[j][i] += 1
    assert min(sum(capacities[i].values()) for i in range(size) if i != CAP) == 5
    for target in set(range(size)) - {0, CAP}:
        residual = [row.copy() for row in capacities]
        for _ in range(5):
            parent = {0: None}
            queue = deque([0])
            while queue and target not in parent:
                v = queue.popleft()
                for w, capacity in residual[v].items():
                    if capacity and w not in parent:
                        parent[w] = v
                        queue.append(w)
            assert target in parent
            v = target
            while v:
                w = parent[v]
                residual[w][v] -= 1
                residual[v][w] += 1
                v = w


def graft(rows, site):
    size = len(rows[0])
    assert all(row[site] != site for row in rows)
    live = [v for v in range(len(DONOR[0])) if v != CAP]
    names = dict(zip(live, [site, *range(size, size + len(live) - 1)], strict=True))
    result = []
    for old, pattern in zip(rows, DONOR, strict=True):
        row = list(old) + [-1] * (len(live) - 1)
        row[old.index(site)] = names[pattern[CAP]]
        for v in live:
            row[names[v]] = old[site] if pattern[v] == CAP else names[pattern[v]]
        result.append(tuple(row))
    return tuple(result), frozenset(names.values())


def recognize(rows, root):
    directions = (*rows, *(inverse(p) for p in rows))
    pattern = (*DONOR, *(inverse(p) for p in DONOR))
    sites = set(range(len(rows[0])))
    candidates = set()
    for seed in sites - {root}:
        names = {0: seed}
        todo = [0]
        for u in todo:
            for p, q in zip(pattern, directions, strict=True):
                v = p[u]
                if v != CAP and v not in names:
                    names[v] = q[names[u]]
                    todo.append(v)
        image = frozenset(names.values())
        if len(image) != len(DONOR[0]) - 1 or root in image or len(sites - image) < 2:
            continue
        if all(
            (q[i] not in image if p[u] == CAP else q[i] == names[p[u]])
            for u, i in names.items()
            for p, q in zip(pattern, directions, strict=True)
        ) and strong(rows, sites - image):
            candidates.add(image)
    return candidates


def quotient(rows, image):
    old = sorted(set(range(len(rows[0]))) - image)
    cap = len(old)
    ids = {v: i for i, v in enumerate(old)}
    result = []
    for row in rows:
        outlets = [row[v] for v in image if row[v] not in image]
        assert len(outlets) == 1
        result.append(tuple([ids.get(row[v], cap) for v in old] + [ids[outlets[0]]]))
    return tuple(result), ids


def rooted_code(rows, root):
    ids, queue = {root: 0}, [root]
    for i in queue:
        for row in rows:
            j = row[i]
            if j not in ids:
                ids[j] = len(queue)
                queue.append(j)
    assert len(queue) == len(rows[0])
    return tuple(tuple(ids[row[i]] for i in queue) for row in rows)


def main():
    mincut_at_cap()
    d = native(DONOR)
    assert all(i != row[i] for row in DONOR for i in range(24))
    assert d.tetrahedron(CAP).vertex(0) != d.tetrahedron(CAP + 24).vertex(0)
    assert punctured_strong(DONOR)
    h = native(HOST)
    assert h.tetrahedron(0).vertex(0) == h.tetrahedron(4).vertex(0)
    assert punctured_strong(HOST)

    mesh, first = graft(HOST, 0)
    mesh, second = graft(mesh, 1)
    mesh, nested = graft(mesh, min(first))
    names = list(range(len(mesh[0])))
    Random(37).shuffle(names)
    back = inverse(names)
    mesh = tuple(tuple(names[row[i]] for i in back) for row in mesh)
    assert punctured_strong(mesh)
    native(mesh)
    root = names[3]
    literal = {frozenset(names[i] for i in s) for s in (second, nested)}
    assert recognize(mesh, root) == literal
    # Follow both orders of the disjoint exposed pieces, then the newly exposed parent.
    reductions = 0

    def undo(current, root_site, depth):
        nonlocal reductions
        candidates = recognize(current, root_site)
        if not candidates:
            assert depth == 3 and rooted_code(current, root_site) == rooted_code(
                HOST, 3
            )
            reductions += 1
        for body in candidates:
            reduced, ids = quotient(current, body)
            undo(reduced, ids[root_site], depth + 1)

    undo(mesh, root, 0)
    assert reductions == 3
    print("24-sheet donor: proper cap, odd-prime sphere and puncture mincut 5.")
    print(
        "Three grafts on a nonembedded host bond: 140-tetrahedron prime sphere; all inverse orders recover its rooted host."
    )


if __name__ == "__main__":
    main()
