"""Check the four-face birth chain and the ordered cross-linking parities."""

from argparse import ArgumentParser
from collections import Counter

from verify_crossed_ear_portal import incident_faces
from verify_mirrored_clock_disks import cochain
from verify_printed_pair_on_private_radial_pages import true_edges
from verify_split_guard_ear_sequence import construct, rail


def verify(tri, names, history):
    guard = history[-1][3]
    rim = Counter()
    for pair in (("u", "k"), ("k", "t")):
        faces = incident_faces(tri, names, (*pair, guard))
        assert len(faces) == 2
        for index in faces:
            face = tri.triangle(index)
            rim.update(face.edge(k).index() for k in range(3))
    u_edges = true_edges(tri, names["u"], names[guard])
    assert len(u_edges) == 2
    assert {e for e, count in rim.items() if count % 2} == {e.index() for e in u_edges}

    circular, _ = rail(tri, names, "v", "u")
    guards = [printed for _, _, _, printed in history]
    positions = {
        g: [k for k, vertex in enumerate(circular) if vertex == names[g]]
        for g in guards
    }
    assert all(len(pair) == 2 for pair in positions.values())
    intersections = 0
    for i, earlier in enumerate(guards):
        omitted = {names["v"], names[earlier]}
        measuring_loop = true_edges(tri, names["v"], names[earlier])
        assert len(measuring_loop) == 2
        assert all(
            {edge.vertex(k).index() for k in range(2)} == omitted
            for edge in tri.edges()
            if all(edge.vertex(k).index() in omitted for k in range(2))
        )
        cocycle = cochain(tri, omitted)
        a, b = positions[earlier]
        for j, other in enumerate(guards):
            if i == j:
                continue
            c, d = positions[other]
            alternating = (a < c < b) != (a < d < b)
            expected = j < i and alternating
            edges = true_edges(tri, names["u"], names[other])
            assert len(edges) == 2
            parity = sum(edge.index() in cocycle for edge in edges) % 2
            assert parity == expected, (i, j, parity, expected)
            intersections += parity
    return intersections


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("permutation", nargs="*", type=int, default=[1])
    args = parser.parse_args()
    tri, names, history = construct(args.permutation, split=False)
    count = verify(tri, names, history)
    print(f"Rows={len(history)} nonzero ordered cross-linkings={count}")
