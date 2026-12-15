"""Read a matching from two sets of angular flags and a single set of marked edges."""
import json
from collections import defaultdict
from pathlib import Path

import regina

FIXTURE = Path(__file__).parent / "fixtures" / "puncture-protected-square-matching.json"


def read_matching(tri, source_flags, target_flags, edges, root, exit_facet):
    """Read source ranks in target order, starting at the distinguished sector."""
    c, a, b, _ = root
    edge = tri.tetrahedron(c).edge(a, b)
    positions = {}
    for role, flags in enumerate((source_flags, target_flags)):
        for cell, x, y, z in flags:
            tet = tri.tetrahedron(cell)
            assert len({x, y, z}) == 3 and tet.edge(x, y) == edge
            key = (cell, frozenset((x, y)))
            assert key not in positions
            positions[key] = role, tet.vertex(z).index()
    assert root in source_flags
    assert exit_facet not in (a, b)
    start = (c, a, b, exit_facet)
    banks = [[], []]
    visited = set()
    for _ in range(edge.degree()):
        key = (c, frozenset((a, b)))
        assert key not in visited
        visited.add(key)
        if key in positions:
            role, v = positions[key]
            banks[role].append(v)
        tet = tri.tetrahedron(c)
        perm = tet.adjacentGluing(exit_facet)
        c = tet.adjacentTetrahedron(exit_facet).index()
        a, b, entered = perm[a], perm[b], perm[exit_facet]
        exit_facet = 6 - a - b - entered
    assert (c, a, b, exit_facet) == start and positions.keys() <= visited
    sources, targets = banks
    assert len(sources) == len(targets)
    assert len(set(sources + targets)) == len(positions) == 2 * len(sources)

    neighbours = defaultdict(list)
    marked_edges = set()
    for c, a, b in edges:
        marked = tri.tetrahedron(c).edge(a, b)
        assert marked.index() not in marked_edges
        marked_edges.add(marked.index())
        v, w = (marked.vertex(i).index() for i in (0, 1))
        neighbours[v].append(w)
        neighbours[w].append(v)
    rank = {v: i for i, v in enumerate(sources)}
    used, permutation = set(), []
    for v in targets:
        path = [v]
        assert len(neighbours[v]) == 1
        for _ in range(4):
            options = [w for w in neighbours[path[-1]] if w not in path]
            assert len(options) == 1
            path.append(options[0])
        assert len(neighbours[path[-1]]) == 1 and path[-1] in rank
        assert all(len(neighbours[w]) == 2 for w in path[1:-1])
        assert used.isdisjoint(path)
        used.update(path)
        permutation.append(rank[path[-1]])
    assert len(marked_edges) == 4 * len(targets) and used == neighbours.keys()
    assert set(permutation) == set(range(len(targets)))
    return tuple(permutation)


def verify():
    data = json.loads(FIXTURE.read_text())
    tri = regina.Triangulation3.tightDecoding(data["encoding"])
    assert tri.isValid() and tri.isClosed() and tri.isConnected()
    assert tri.size() == 761
    marks = [data[k] for k in ("source_flags", "target_flags", "path_edges")]
    root, exit_facet = data["root"], data["exit_facet"]
    answer = read_matching(tri, *marks, root, exit_facet)

    sig, iso = tri.isoSigDetail()
    canonical = regina.Triangulation3.fromIsoSig(sig)

    def transport(flag):
        c, *corners = flag
        return [iso.simpImage(c), *(iso.facetPerm(c)[i] for i in corners)]

    moved = [[transport(f) for f in flags] for flags in marks]
    assert read_matching(canonical, *moved, transport(root), iso.facetPerm(root[0])[exit_facet]) == answer
    canonical.simplifyToLocalMinimum()
    assert canonical.isSphere()
    assert answer == (2, 1, 5, 0, 4, 3)
    return tri.size(), answer


if __name__ == "__main__":
    size, permutation = verify()
    print(f"Recognised a sphere with {size} tetrahedra. Read {permutation} in both numberings.")
