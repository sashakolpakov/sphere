"""Read five prism matchings after Regina forgets the input labelling."""

from collections import deque
from itertools import permutations

from regina import engine as regina

from verify_fixed_boundary_guarded_fillings import apply_cycles, filling_data, prism_union


# Name a corner by 2 * spatial_colour + height.
CELLS = ((0, 2, 4, 5), (0, 2, 3, 5), (0, 1, 3, 5))
CELL_SETS = tuple(frozenset(cell) for cell in CELLS)


def face_kind(face):
    colours = {name // 2 for name in face}
    if len(colours) == 2:
        return (set(range(3)) - colours).pop()
    heights = {name % 2 for name in face}
    if len(heights) == 1:
        return 3 + heights.pop()  # bottom or top
    return None


def recover(tri, initial):
    names = {0: initial}
    pending = [0]
    while pending:
        index = pending.pop()
        tet = tri.tetrahedron(index)
        cell = names[index]
        for f in range(4):
            across = tet.adjacentGluing(f)
            other = tet.adjacentTetrahedron(f).index()
            face = frozenset(cell[:f] + cell[f + 1:])
            candidates = [c for c in CELL_SETS if face < c]
            if face_kind(face) is None:
                candidates.remove(frozenset(cell))
            assert len(candidates) == 1
            fourth, = candidates[0] - face
            next_cell = [None] * 4
            for k in range(4):
                next_cell[across[k]] = fourth if k == f else cell[k]
            next_cell = tuple(next_cell)
            if other in names and names[other] != next_cell:
                return None
            if other not in names:
                names[other] = next_cell
                pending.append(other)

    prism = {}
    for start in names:
        if start in prism:
            continue
        prism[start] = start
        pending = [start]
        while pending:
            index = pending.pop()
            cell = names[index]
            for f in range(4):
                if face_kind(cell[:f] + cell[f + 1:]) is None:
                    other = tri.tetrahedron(index).adjacentTetrahedron(f).index()
                    if other not in prism:
                        prism[other] = start
                        pending.append(other)

    graph = {p: {} for p in set(prism.values())}
    for index, cell in names.items():
        for f in range(4):
            kind = face_kind(cell[:f] + cell[f + 1:])
            if kind is None:
                continue
            a = prism[index]
            b = prism[tri.tetrahedron(index).adjacentTetrahedron(f).index()]
            if kind in graph[a] and graph[a][kind] != b:
                return None
            graph[a][kind] = b
    if any(len(row) != 5 for row in graph.values()):
        return None
    return graph


def rooted_code(graph, start):
    labels = {start: 0}
    pending = deque([start])
    code = []
    while pending:
        row = graph[pending.popleft()]
        for i in range(5):
            other = row[i]
            if other not in labels:
                labels[other] = len(labels)
                pending.append(other)
            code.append(labels[other])
    assert len(labels) == len(graph)
    return tuple(code)


def check(pi, changes):
    rows, _, reference = filling_data(pi)
    cap = apply_cycles(reference, changes)
    n = len(cap)
    expected = {i: {} for i in range(2 * n)}
    for kind, row in enumerate((*rows, range(n), cap)):
        for x, y in enumerate(row):
            expected[x][kind] = n + y
            expected[n + y][kind] = x
    code = rooted_code(expected, 0)
    tri = regina.Triangulation3.fromIsoSig(prism_union(rows, cap).isoSig())
    for cell in CELLS:
        for initial in permutations(cell):
            graph = recover(tri, initial)
            if graph and any(rooted_code(graph, p) == code for p in graph):
                return
    raise AssertionError("Could not recover the original five matchings")


if __name__ == "__main__":
    import json
    from pathlib import Path

    witnesses = json.loads(Path(__file__).with_name("fixed_boundary_guarded_witnesses.json").read_text())
    for key in ("0", "01", "201", "1302"):
        check(tuple(map(int, key)), witnesses[key])
        print("Recovered both fillings at partner order", key, flush=True)
