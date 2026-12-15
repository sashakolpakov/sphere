"""Replay four cycle-closing writes that preserve all seven groups and one common XS."""

import json
from collections import defaultdict
from pathlib import Path

from binding_guard_charts import subdivide_face
from verify_coaxial_class_writes import fill_cycle
from verify_compressed_radial_scar import rotation
from verify_multiple_writing_ports_at_one_vertex import joining_edges
from verify_native_permutation_path_fillings import ends
from verify_sphere_mixed_carrier_publication import R, mixed_pillow


def descendants(tri, rows, vertices):
    candidates = defaultdict(set)
    for tet_index, row in enumerate(rows):
        tet = tri.tetrahedron(tet_index)
        for corner, old_vertex in enumerate(row):
            candidates[old_vertex].add(tet.vertex(corner).index())
    assert all(len(candidates[v]) == 1 for v in vertices)
    result = [next(iter(candidates[v])) for v in vertices]
    assert len(result) == len(set(result))
    return result


def fill_simple_cycle(tri, pole, cycle):
    pairs = []
    for index, facet, corners in cycle:
        tet = tri.tetrahedron(index)
        assert sorted([facet, *corners]) == list(range(4))
        assert tet.vertex(corners[0]).index() == pole
        pairs.append(ends(tri, (index, facet, corners)))
    assert len({a for a, _ in pairs}) == len(cycle)
    assert all(b == pairs[(j + 1) % len(cycle)][0] for j, (_, b) in enumerate(pairs))
    fill_cycle(tri, cycle)


def check_state(tri, labels, pairs):
    assert tri.isValid() and tri.isOrientable() and tri.isConnected() and tri.isClosed()
    recognized = R.Triangulation3(tri)
    recognized.simplify()
    assert recognized.isSphere()
    q, x, sentinel, *groups = labels
    assert len(groups) == 7
    assert all(joining_edges(tri, groups[i], groups[j]) for i, j in pairs)
    rail, = joining_edges(tri, x, sentinel)
    assert set(groups) <= set(rotation(rail))
    ports = {v for edge in joining_edges(tri, q, x) for v in rotation(edge)}
    assert set(groups) <= ports


def verify():
    path = Path(__file__).with_name("fixtures") / "four-cycle-closure-caps.json"
    data = json.loads(path.read_text())
    tri = R.Triangulation3.tightDecoding(data["table"])
    labels = [tri.tetrahedron(k).vertex(c).index() for k, c in data["marked_corners"]]
    edges = {tuple(p) for p in data["initial_edges"]}
    assert edges == {(0, 3), (0, 4), (0, 5), (1, 4), (2, 3)}
    assert tri.size() == 218
    check_state(tri, labels, edges)
    for step in data["steps"]:
        before = tri.size()
        rows = [[tet.vertex(c).index() for c in range(4)] for tet in tri.tetrahedra()]
        for j, (k, f) in enumerate(step["refine"], 1):
            tri, rows = subdivide_face(tri, rows, k, f, -j)
        q, x, _, *groups = descendants(tri, rows, labels)
        a, b = step["pair"]
        assert not joining_edges(tri, groups[a], groups[b])
        flags = step["flags"]
        ports = []
        for (k, order), tip in zip(flags, (a, b), strict=True):
            tet = tri.tetrahedron(k)
            assert [tet.vertex(c).index() for c in order[:3]] == [q, x, groups[tip]]
            ports.append(tet.edge(*order[:2]).index())
        assert ports[0] != ports[1]
        first = tri.size()
        mixed_pillow(tri, flags)
        for curve, pole_index, cusp_counts in (
            (step["q_cycle"], 0, 2), (step["x_cycle"], 1, 1)
        ):
            assert tri.isValid() and tri.isOrientable()
            assert [v.linkEulerChar() for v in tri.vertices() if v.linkEulerChar() != 2
                    ] == [0] * cusp_counts
            pole = descendants(tri, rows, [labels[pole_index]])[0]
            assert tri.vertex(pole).linkEulerChar() == 0
            fill_simple_cycle(tri, pole, curve)
        labels = descendants(tri, rows, labels)
        receipt = tri.tetrahedron(first).edge(2, 3)
        assert {receipt.vertex(i).index() for i in (0, 1)} == {labels[3 + a], labels[3 + b]}
        edges.add((a, b))
        check_state(tri, labels, edges)
        lengths = [len(step[key]) for key in ("refine", "q_cycle", "x_cycle")]
        assert tri.size() == before + 4 * lengths[0] + 2 + 2 * sum(lengths[1:]) == step["size"]
        print(f"Added {a}-{b}, cap lengths {lengths[1:]}, {tri.size()} tetrahedra")
    assert edges == {(a, b) for a in range(3) for b in range(3, 6)}
    assert tri.size() == 612


if __name__ == "__main__":
    verify()
