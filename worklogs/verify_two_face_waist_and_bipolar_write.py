"""Cap a two-face waist and replay a class write through its two polar daughters."""

import json
from collections import defaultdict
from pathlib import Path

from verify_coaxial_class_writes import (
    R,
    add_pocket,
    data_circle,
    fill_cycle,
    reverse,
    station,
    switch,
)
from verify_repeated_radial_splices import link_data


def cap_waist(tri, faces, bank_choice):
    """Use opposite-edge identities to match the three abstract corners."""
    banks = []
    for number in faces:
        embedding = tri.triangle(number).embedding(0)
        tetra = embedding.simplex()
        corners = [embedding.vertices()[j] for j in range(4)]
        opposite_edges = [
            tetra.edge(corners[(j + 1) % 3], corners[(j + 2) % 3]).index()
            for j in range(3)
        ]
        assert len(set(opposite_edges)) == 3
        if not banks:
            first_edges = opposite_edges
        else:
            assert set(opposite_edges) == set(first_edges)
            corners = [corners[opposite_edges.index(e)] for e in first_edges] + corners[3:]
        face = corners[3]
        peer, gluing = tetra.adjacentTetrahedron(face), tetra.adjacentGluing(face)
        banks.append([(tetra.index(), corners), (peer.index(), [gluing[c] for c in corners])])

    for (index, corners), _ in banks:
        tri.tetrahedron(index).unjoin(corners[3])
    for side in (0, 1):
        first, second = tri.newTetrahedra(2)
        for corner in range(3):
            first.join(corner, second, R.Perm4())
        for j, cap in enumerate((first, second)):
            index, corners = banks[j][side ^ (bank_choice if j else 0)]
            cap.join(3, tri.tetrahedron(index), R.Perm4(*corners))


def polar_routes(tri, pole, donor_pole, target_pole, marks, donors, targets):
    """Keep actual directions in the link and one three-panel route per pair."""
    link, inclusion, material = link_data(tri, pole)
    adjacent = defaultdict(dict)
    bridges = []
    for edge in link.edges():
        emb = edge.embedding(0)
        face_id = emb.simplex().index()
        perm = inclusion.facetPerm(face_id)
        corners = [perm[emb.vertices()[j]] for j in range(3)]
        tetra_id = inclusion.simpImage(face_id)
        flag = (tetra_id, corners[2], (perm[3], *corners[:2]))
        tetra = tri.tetrahedron(tetra_id)
        a, b = (tetra.edge(perm[3], c).index() for c in corners[:2])
        adjacent[a][b] = flag
        adjacent[b][a] = reverse(flag)
        ends = [material[edge.vertex(j).index()] for j in (0, 1)]
        if ends == [donor_pole, target_pole]:
            bridges.append((a, b, flag))
        elif ends == [target_pole, donor_pole]:
            bridges.append((b, a, reverse(flag)))

    tips = {j: station(tri, mark)[1] for j, mark in marks.items()}
    routes = {}
    for d in donors:
        for t in targets:
            for left, right, middle in bridges:
                if left in adjacent[tips[d]] and tips[t] in adjacent[right]:
                    routes[d, t] = [adjacent[tips[d]][left], middle, adjacent[right][tips[t]]]
                    break
    return routes


def verify():
    fixture = Path(__file__).with_name("fixtures") / "two-face-waist-and-bipolar-write.json"
    data = json.loads(fixture.read_text())
    tri = R.Triangulation3.tightDecoding(data["table"])
    assert tri.isValid() and tri.isOrientable() and tri.isClosed() and tri.isConnected()
    assert tri.size() == data["tetrahedra"] == 325
    standard = R.Triangulation3(tri)
    standard.simplify()
    assert standard.isoSig() == R.Example3.sphereBundle().isoSig()

    poles = data["poles"]

    def vertex(mark):
        return tri.tetrahedron(mark[0]).vertex(mark[1]).index()

    original = vertex(poles["donor"])
    assert original == vertex(poles["target"])
    assert all(sum(tri.triangle(f).vertex(i).index() == original for i in range(3)) == 2
               for f in data["waist_faces"])
    cap_waist(tri, data["waist_faces"], data["bank_choice"])
    assert tri.size() == 329
    assert tri.isValid() and tri.isOrientable() and tri.isClosed() and tri.isConnected()
    sphere = R.Triangulation3(tri)
    sphere.simplify()
    assert sphere.isSphere()
    donor_pole, target_pole = vertex(poles["donor"]), vertex(poles["target"])
    assert donor_pole != target_pole

    marks = {int(j): (v[0], tuple(v[1])) for j, v in data["live"].items()}
    donors, targets = data["donors"], data["targets"]
    td, cs = marks[donors[0]]
    pole = tri.tetrahedron(td).vertex(cs[0]).index()
    routes = polar_routes(tri, pole, donor_pole, target_pole, marks, donors, targets)
    assert len(routes) == len(donors) * len(targets) == 49

    d, t = donors[0], targets[0]
    register = data["register"][0], tuple(data["register"][1])
    before = data_circle(tri, register)
    source, target = marks[d], marks[t]
    assert before[d] == station(tri, source)[0] and before[t] == station(tri, target)[0]
    assert before[d] != before[t]
    seam = add_pocket(tri, source) + [station(tri, target)[2]]
    written = switch(tri, source, seam)
    fill_cycle(written, routes[d, t])
    assert written.size() == 339
    after = data_circle(written, register)
    assert [i for i, value in enumerate(after) if value == after[d]] == [d, t]
    recognized = R.Triangulation3(written)
    recognized.simplify()
    assert recognized.isSphere()
    print(f"325 -> 329 -> 339 tetrahedra. Both capped outputs are spheres. "
          f"{len(routes)} live polar routes. The final numerical register identifies {d} and {t}.")


if __name__ == "__main__":
    verify()
