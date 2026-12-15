"""Fill a genus-five matching exterior with one ball along a planar graph in its link."""

import gzip
import json
from collections import defaultdict
from itertools import pairwise
from pathlib import Path

from regina import Triangulation3
from verify_native_permutation_path_fillings import ends
from verify_planar_reference_caps import planar_cap
from verify_selected_quadrilateral_identifications import vertex


def contour(table, root, tree, chords):
    link = table.vertex(root).buildLink()
    inclusion = table.vertex(root).buildLinkInclusion()
    flags = {
        table.tetrahedron(k).triangle(f).index(): (k, f, cs)
        for k, f, cs in tree + chords
    }
    assert len(flags) == len(tree) + len(chords)
    endpoints = {e: ends(table, fg) for e, fg in flags.items()}
    branches = {table.tetrahedron(k).triangle(f).index() for k, f, _ in tree}
    rotations = {}
    for link_vertex in link.vertices():
        start = link_vertex.front()
        first = start.triangle().index(), start.vertex()
        i, c = first
        row = []
        while True:
            tr = link.triangle(i)
            inside, outside = (c + tr.orientation()) % 3, (c - tr.orientation()) % 3
            tet = table.tetrahedron(inclusion.tetImage(i))
            perm = inclusion.facePerm(i)
            direction = tet.edge(perm[c], perm[3]).index()
            face = tet.triangle(perm[outside]).index()
            if face in flags:
                row.append(face)
            i, c = tr.adjacentTriangle(inside).index(), tr.adjacentGluing(inside)[c]
            if (i, c) == first:
                break
        if row:
            rotations[direction] = row

    assert len(branches) + 1 == len(rotations)
    successor = {
        (v, e): row[(i + 1) % len(row)]
        for v, row in rotations.items()
        for i, e in enumerate(row)
    }
    start = next(iter(successor))
    v, e = start
    visited = set()
    word = []
    while (v, e) not in visited:
        visited.add((v, e))
        if e in branches:
            a, b = endpoints[e]
            assert a != b and v in (a, b)
            v = b if v == a else a
        else:
            word.append(e)
        e = successor[v, e]
    assert (v, e) == start and visited == successor.keys()
    positions = defaultdict(list)
    for i, e in enumerate(word):
        positions[e].append(i)
    intervals = list(positions.values())
    assert len(intervals) == len(chords) and all(len(r) == 2 for r in intervals)
    for i, (a, b) in enumerate(intervals):
        assert all((a < c < b) == (a < d < b) for c, d in intervals[:i])
    return len(branches), len(intervals)


def verify():
    fixture = Path(__file__).with_name("fixtures") / "planar-tree-matching.json.gz"
    with gzip.open(fixture, "rt") as f:
        data = json.load(f)
    table = Triangulation3.tightDecoding(data["source"])
    pole = vertex(table, data["pole"])
    assert table.isValid() and table.vertex(pole).linkEulerChar() == -8
    tree, chords = data["tree_edges"], data["chords"]
    assert contour(table, pole, tree, chords) == (21, 5)
    before = table.size()
    planar_cap(table, tree + chords)
    assert table.size() == before + 6 * (len(tree) + len(chords))
    assert table.isValid() and table.isClosed() and table.isConnected()

    sectors = data["remote"]
    materials = [vertex(table, flag) for flag in sectors]
    paths = [
        (
            materials[2 * i],
            vertex(table, first),
            vertex(table, last),
            materials[2 * i + 1],
        )
        for i, (first, last) in enumerate(data["bridges"])
    ]
    assert len({v for path in paths for v in path}) == 4 * len(paths)
    edges = {
        frozenset((e.vertex(0).index(), e.vertex(1).index())) for e in table.edges()
    }
    assert all(frozenset(ab) in edges for path in paths for ab in pairwise(path))
    wheels = {table.tetrahedron(c).edge(0, 1).index() for c, _ in sectors}
    (wheel,) = wheels
    indices = {c: i for i, (c, _) in enumerate(sectors)}
    read = [
        indices[em.simplex().index()]
        for em in table.edge(wheel)
        if em.simplex().index() in indices
    ]
    assert len(read) == len(sectors) == 10
    assert any(
        data["order"] == w[i:] + w[:i]
        for w in (read, read[::-1])
        for i in range(len(w))
    )
    check = Triangulation3(table)
    check.simplify()
    assert check.isSphere()
    print(f"One ball on {len(tree) + len(chords)} link edges closes all five handles.")
    print(
        f"{before} to {table.size()} tetrahedra. Sphere recognized, five disjoint paths recovered."
    )


if __name__ == "__main__":
    verify()
