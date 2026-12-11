"""Check homology-radius cuts in actual annular grids and check the pieces as 3-balls."""

from collections import defaultdict, deque

from verify_interleaved_two_hub_reset import R
from slit_boundary_tools import extract
from verify_annular_cut_tree_sectors import annular_index
from verify_paired_block_annular_normalization import repaired_fixture


def insert(pivots, vector):
    while vector:
        key = vector.bit_length() - 1
        if key not in pivots:
            pivots[key] = vector
            return True
        vector ^= pivots[key]
    return False


def rank_cut(table):
    edges = {}
    adjacency = defaultdict(list)
    for tet in table.tetrahedra():
        for f in range(4):
            axis = tet.triangle(f).index()
            ends = {tet.edge(R.Edge3.edgeNumber[a][b]).index()
                    for a in (0, 1) for b in (2, 3) if f not in (a, b)}
            assert len(ends) == 2
            assert set(edges.setdefault(axis, tuple(sorted(ends)))) == ends
    for edge, (a, b) in edges.items():
        adjacency[a].append((b, edge))
        adjacency[b].append((a, edge))

    seed = {table.tetrahedron(0).triangle(f).index() for f in range(4)}
    seed_vertices = {v for e in seed for v in edges[e]}
    first = min(seed_vertices)
    parent = {first: None}
    tree_edges = set()
    pending = deque([first])
    while pending:
        u = pending.popleft()
        for v, e in adjacency[u]:
            if e in seed and v not in parent:
                parent[v] = (u, e)
                tree_edges.add(e)
                pending.append(v)
    assert set(parent) == seed_vertices

    depth = {u: 0 for u in seed_vertices}
    pending.extend(sorted(seed_vertices))
    while pending:
        u = pending.popleft()
        for v, e in adjacency[u]:
            if v not in depth:
                depth[v] = depth[u] + 1
                parent[v] = (u, e)
                tree_edges.add(e)
                pending.append(v)
    coords = {e: i for i, e in enumerate(sorted(edges.keys() - tree_edges))}
    pivots = {}
    for tet in table.tetrahedra():
        vector = 0
        for f in range(4):
            edge = tet.triangle(f).index()
            if edge in coords:
                vector ^= 1 << coords[edge]
        insert(pivots, vector)
    ambient_rank = len(coords) - len(pivots)
    assert ambient_rank == 2 - (len(adjacency) - len(edges) + table.size())
    weights = {e: max(depth[v] for v in edges[e]) for e in coords}
    cut = set(seed)
    births = []
    for e in sorted(coords, key=lambda x: (weights[x], x)):
        if not insert(pivots, 1 << coords[e]):
            continue
        births.append(weights[e])
        cut.add(e)
        for v in edges[e]:
            while v not in seed_vertices:
                v, edge = parent[v]
                cut.add(edge)
    assert len(births) == ambient_rank
    assert len(cut) <= len(seed) + ambient_rank + 2 * sum(births)
    slits = {(tet.index(), f) for tet in table.tetrahedra() for f in range(4)
             if tet.triangle(f).index() in cut}
    opened, _ = extract(table, set(range(table.size())), slits)
    pieces = opened.triangulateComponents()
    assert all(piece.isBall() for piece in pieces)
    assert sum(piece.countBoundaryTriangles() for piece in pieces) == 2 * len(cut)
    return ambient_rank, births, len(cut), len(pieces)


if __name__ == "__main__":
    red, green, signs = repaired_fixture(return_diagram=True)
    paired, _, _, _ = annular_index(red, green, signs)
    print("paired genus-two register", rank_cut(paired))
    rows, cols = 7, 8
    red = tuple(i * cols + (j + 1) % cols for i in range(rows) for j in range(cols))
    green = tuple(((i + 1) % rows) * cols + j for i in range(rows) for j in range(cols))
    grid, _, _, _ = annular_index(red, green, (1,) * len(red))
    print("torus grid", rank_cut(grid))
