"""Check the integral slope calibration for the printed guard and its red routing proxy."""

from functools import partial

from verify_crossed_ear_portal import cap_word, incident_faces, prepare_ear, switch_ears
from verify_crossing_ear_matchings import chart
from verify_mirrored_clock_disks import linking, path
from verify_printed_pair_on_private_radial_pages import local_move, true_edges
from verify_repeated_radial_splices import bisect_map, link_data


def separating_triangle(tri, names, source, target):
    link, _, labels = link_data(tri, names[target])
    stations = (names["t"], names[source], names["q1"])
    circuit = set()
    for i, a in enumerate(stations):
        b = stations[(i + 1) % 3]
        edge, = [
            edge for edge in link.edges()
            if {labels[edge.vertex(j).index()] for j in range(2)} == {a, b}
        ]
        circuit.add(edge.index())
    chambers = {}
    for face in link.triangles():
        origin = face.index()
        pending = [origin]
        while pending:
            i = pending.pop()
            if i in chambers:
                continue
            chambers[i] = origin
            cell = link.triangle(i)
            pending.extend(
                cell.adjacentTriangle(j).index() for j in range(3)
                if cell.edge(j).index() not in circuit
            )
    assert len(set(chambers.values())) == 2
    for pole in ("v", "u"):
        sides = [
            {chambers[emb.simplex().index()] for emb in v.embeddings()}
            for v in link.vertices() if labels[v.index()] == names[pole]
        ]
        assert len(sides) == 2 and all(len(s) == 1 for s in sides) and not sides[0] & sides[1]


def fixture(which):
    tri, names, _ = chart(8)
    for start in (0, 12):
        names = prepare_ear(tri, names, tuple(f"q{start + k}" for k in range(3)))
    tri, names = switch_ears(tri, names, "q1", "q13")
    base = tri.size()
    tri, names = cap_word(tri, names, "m", ("middle", "q1"))
    names["M"] = tri.tetrahedron(base + 4).vertex(0).index()

    seam = tri.triangle(incident_faces(tri, names, ("t", "middle", "q1"))[which])
    guards = {em.simplex().vertex(em.face()).index() for em in seam.embeddings()}
    source, target = sorted(
        (tag for tag, v in names.items() if v in guards), key=lambda tag: int(tag[1:])
    )
    names = local_move(tri, names, partial(tri.pachner, seam))
    assert names is not None
    for lower, upper in zip("tku", "kuv"):
        faces = [tri.triangle(i) for i in incident_faces(tri, names, (lower, source, "q1"))]
        face, = [
            f for f in faces
            if {em.simplex().vertex(em.face()).index() for em in f.embeddings()}
            == {names[target], names[upper]}
        ]
        names = local_move(tri, names, partial(tri.pachner, face))
        assert names is not None
    separating_triangle(tri, names, source, target)

    base = tri.size()
    opposite = "q12" if target == "q14" else "q14"
    tri, names = cap_word(tri, names, "t", ("middle", "q0", "H", opposite))
    names["R"] = tri.tetrahedron(base + 8).vertex(0).index()
    assert tri.isSphere()
    edge, = true_edges(tri, names["t"], names[target])
    tri, change, proxy = bisect_map(tri, edge)
    names = {tag: change[v] for tag, v in names.items()}
    names["x"] = proxy
    return tri, names, source, target


def check(which):
    tri, names, source, target = fixture(which)

    def bigon(first, second):
        a, b = names[first], names[second]
        edges = [e.index() for e in true_edges(tri, a, b)]
        assert len(edges) == 2
        return [a, b], edges

    def route(*tags):
        return path(tri, [names[tag] for tag in tags])

    m, r, j = bigon("m", "M"), bigon("t", "R"), bigon("v", target)
    other = "q2" if source == "q0" else "q0"
    old = route(source, "q1", other)
    flap = route(source, "q1", "x")
    residual = route(source, "x", "q1", other)
    for knot, expected in ((old, (1, 0, 0)), (flap, (0, 0, 1)), (residual, (1, 0, 1))):
        assert tuple(abs(linking(tri, base, knot)) for base in (m, r, j)) == expected
    assert linking(tri, m, j) == 0
    hopf = linking(tri, m, r)
    jm = linking(tri, j, r)
    d = linking(tri, m, residual)
    d_j = linking(tri, j, residual)
    assert abs(hopf) == abs(jm) == abs(d) == abs(d_j) == 1
    # The first-edge meridian convention is fixed within each of the two rows.
    ratio = (d_j * hopf) / (d * jm)
    assert ratio == 1
    print(f"{source} to {target}: residual={d_j}, m-to-r={hopf}, m-to-D={d}, J-to-r={jm}, ratio={ratio}")


if __name__ == "__main__":
    check(0)
    check(1)
