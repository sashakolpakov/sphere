"""Check the hexagon surface, its embedded graph carrier, and unmarked palette recovery."""

from collections import defaultdict
from itertools import combinations, permutations
from random import Random

from regina import engine as regina
from verify_sparse_cubic_partner_orders import orient_triples, triple_sets
from verify_tree_shore_positive_cycles import cycles


def hexagons(partition):
    r = len(partition)
    n = 3 * r
    successor = tuple(range(1, n)) + (0,)
    oriented = orient_triples(successor, partition)
    faces = cycles(oriented)
    edges = defaultdict(list)
    corners = {}
    for f, triple in enumerate(faces):
        word = []
        for i in triple:
            previous = (i - 1) % n
            # The gap after exception zero is odd, every other gap even.
            word.extend((i + 1, (previous + 1) * (1 if previous == 0 else -1)))
        for j, letter in enumerate(word):
            start, end = (f, j), (f, (j + 1) % 6)
            corners[start] = []
            edges[abs(letter) - 1].append((start, end) if letter > 0 else (end, start))
    dual = []
    for i in range(n):
        a, b = edges[i]
        for left, right in zip(a, b):
            corners[left].append(right)
            corners[right].append(left)
        dual.append((a[0][0], b[0][0]))
    # This is the actual circle of polygon corners around the puncture.
    assert all(len(nbrs) == 2 for nbrs in corners.values())
    seen = set()
    todo = [next(iter(corners))]
    while todo:
        current = todo.pop()
        if current not in seen:
            seen.add(current)
            todo.extend(corners[current])
    assert len(seen) == 6 * r
    owner = {i: f for f, t in enumerate(faces) for i in t}
    for i, endpoints in enumerate(dual):
        assert sorted(endpoints) == sorted((owner[i], owner[(i + 1) % n]))
    tour = tuple(owner[i] for i in range(n))
    assert {tuple(i for i, v in enumerate(tour) if v == f) for f in range(r)} == set(partition)
    return dual


def join_carrier(dual):
    r = len(dual) // 3
    left = max(3, r)
    right = 6 * r
    cells = [tuple(sorted((i, (i + 1) % left, left + j, left + (j + 1) % right)))
             for i in range(left) for j in range(right)]
    triangulation = regina.Triangulation3()
    tetrahedra = triangulation.newTetrahedra(len(cells))
    unmatched = {}
    for t, cell in enumerate(cells):
        for omitted in range(4):
            face = cell[:omitted] + cell[omitted + 1:]
            previous = unmatched.pop(face, None)
            if previous is None:
                unmatched[face] = (t, omitted)
            else:
                u, other = previous
                gluing = [other if i == omitted else cells[u].index(cell[i]) for i in range(4)]
                tetrahedra[t].join(omitted, tetrahedra[u], regina.Perm4(*gluing))
    assert not unmatched and triangulation.isValid() and triangulation.isClosed()
    one_skeleton = {e for tet in cells for e in combinations(tet, 2)}
    for i, (v, w) in enumerate(dual):
        path = (v, left + 2*i, left + 2*i + 1, w)
        assert all(tuple(sorted(edge)) in one_skeleton for edge in zip(path, path[1:]))
    triangulation.simplify()
    assert triangulation.isSphere()


def test_palette():
    # The ranked base consists of the maximal flags in the boundary of a 4-simplex.
    base = []
    for order in permutations(range(5)):
        names = tuple(sum(1 << v for v in order[:i]) for i in range(1, 5))
        base.append(frozenset(names))
    heights = {chamber: sum(chamber) % 4 for chamber in base}
    cells = set(base)
    fresh = 32
    for chamber, height in heights.items():
        triangle = frozenset(sorted(chamber)[:3])
        parent = chamber
        for _ in range(height):
            cells.remove(parent)
            cells.update((parent - {v}) | {fresh} for v in parent)
            parent = triangle | {fresh}
            fresh += 1
    # Forget which vertices were old before applying the decoder.
    labels = list(range(fresh))
    Random(31226).shuffle(labels)
    def renamed(tet):
        return frozenset(labels[v] for v in tet)
    sizes = {renamed(tet): 0 for tet in cells}
    while True:
        stars = defaultdict(list)
        for tet in sizes:
            for v in tet:
                stars[v].append(tet)
        tips = [(v, star) for v, star in stars.items() if len(star) == 4]
        if not tips:
            break
        for v, star in tips:
            parent = frozenset().union(*star) - {v}
            assert len(parent) == 4 and parent not in sizes
            sizes[parent] = 1 + sum(sizes.pop(t) for t in star)
    assert sizes == {renamed(chamber): height for chamber, height in heights.items()}


if __name__ == "__main__":
    for r in (1, 2, 3, 4):
        checked = 0
        for partition in triple_sets(range(3 * r), r):
            graph = hexagons(partition)
            if checked == 0:
                join_carrier(graph)
            checked += 1
        print("triples", r, "surface and Euler-tour recoveries", checked, flush=True)
    test_palette()
    print("All 120 chamber heights recovered after relabelling")
