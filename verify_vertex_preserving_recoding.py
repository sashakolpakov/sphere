"""Check the degree and marked reconstruction arguments on one fixed S³.

Run with Regina 7.4.1: python verify_vertex_preserving_recoding.py
"""

from collections import Counter, defaultdict
from itertools import combinations

import regina


PAIRS = list(combinations(range(4), 2))  # Regina local edge numbers.


def face_step(tri, port):
    tet, face = port
    simplex = tri.tetrahedron(tet)
    mapping = simplex.adjacentGluing(face)
    return (simplex.adjacentTetrahedron(face).index(), mapping[face]), mapping


def make_input():
    tri = regina.Example3.lens(1, 0)
    assert tri.size() == 1 and tri.isSphere()
    assert tri.move02(max(tri.edges(), key=lambda e: e.degree()), 0, 2)
    for _ in range(32):
        centre, = [e for e in tri.edges() if e.degree() == 2 and
                   all(i.simplex().index() >= tri.size() - 2 for i in e.embeddings())]
        assert tri.move02(centre, 0, 1)
    assert tri.size() == 67 and tri.isSphere() and tri.countVertices() == 1
    assert sorted([e.degree() for e in tri.edges()], reverse=True)[:2] == [202, 69]
    return tri


def edge_incidence(edge, index):
    occurrence = edge.embedding(index)
    vertices = occurrence.vertices()
    tet = occurrence.simplex()
    port = (tet.index(), vertices[3])
    sides = [(tet.index(), PAIRS.index(tuple(sorted((vertices[i], vertices[2])))))
             for i in (0, 1)]
    return port, sides


def current_edge(tri, occurrence):
    tet, edge = occurrence
    return tri.tetrahedron(tet).edge(edge).index()


def choose_cuts(tri, edge, original_size):
    # Among the permissible balanced cuts, favour internal faces of earlier
    # pillows, then any earlier pillow face and repeated global side edges.
    d = edge.degree()
    best = None
    for start in range(d):
        for span in range(d // 2 - 1, d // 2 + 2):
            indices = (start, (start + span) % d)
            details = [edge_incidence(edge, i) for i in indices]
            faces = [item[0] for item in details]
            partners = [face_step(tri, p)[0] for p in faces]
            if faces[0] in (faces[1], partners[1]):
                continue
            sides = [side for _, pair in details for side in pair]
            internal = sum(a[0] >= original_size and b[0] >= original_size and
                           (a[0] - original_size) // 2 == (b[0] - original_size) // 2
                           for a, b in zip(faces, partners))
            touched = sum(max(a[0], b[0]) >= original_size for a, b in zip(faces, partners))
            repetitions = 4 - len({current_edge(tri, side) for side in sides})
            score = (internal, touched, repetitions)
            if best is None or score > best[0]:
                best = score, indices, span, faces, sides
    assert best is not None
    return best


def insert_switch(switches, start, end, mapping):
    assert start not in switches and end not in switches
    assert start[0] == end[0] and mapping[start[1]] == end[1]
    switches[start] = end, mapping
    switches[end] = start, mapping.inverse()


def mark_pillow(tri, old_cuts, switches, previous_size):
    """Install the two affine switches on each of the inserted tetrahedra."""
    for source, (target, desired) in old_cuts:
        enter, into = face_step(tri, source)
        leave, backwards = face_step(tri, target)
        assert {enter[0], leave[0]} == {previous_size, previous_size + 1}
        available = [(enter[0], f) for f in range(4)
                     if (enter[0], f) not in switches and
                     face_step(tri, (enter[0], f))[0][0] == leave[0]]
        inner = available[0]
        other_inner, through = face_step(tri, inner)
        first = regina.Perm4(enter[1], inner[1])
        last = backwards * desired * into.inverse() * first.inverse() * through.inverse()
        insert_switch(switches, enter, inner, first)
        insert_switch(switches, other_inner, leave, last)


def decode(tri, original, switches):
    """Use only the final face table and the original/switch markings."""
    table = {}
    longest = 0
    for source in original:
        cursor, composite = face_step(tri, source)
        used = set()
        while cursor not in original:
            assert cursor not in used
            used.add(cursor)
            out, switch = switches[cursor]
            cursor, gluing = face_step(tri, out)
            composite = gluing * switch * composite
        table[source] = cursor, composite
        longest = max(longest, len(used))
    return table, longest


def potential(tri):
    return sum(max(0, e.degree() - 12) for e in tri.edges())


def main():
    tri = make_input()
    n = tri.size()
    original = {(t, f) for t in range(n) for f in range(4)}
    input_table = {p: face_step(tri, p) for p in original}
    switches = {}
    moves = repeated = interrupted = internal = 0
    initial_phi = potential(tri)
    while max(e.degree() for e in tri.edges()) > 24:
        edge = max(tri.edges(), key=lambda e: e.degree())
        score, indices, span, cut_faces, sides = choose_cuts(tri, edge, n)
        old_cuts = [(p, face_step(tri, p)) for p in cut_faces]
        old_size, old_phi, old_id, degree = tri.size(), potential(tri), edge.index(), edge.degree()
        occurrences = {(t, e): current_edge(tri, (t, e))
                       for t in range(old_size) for e in range(6)}
        assert tri.move02(edge, *indices)
        assert tri.size() == old_size + 2 and tri.countVertices() == 1
        assert tri.isClosed() and tri.isValid() and tri.isOrientable()
        # Count only old tetrahedron occurrences first. The sectors of the
        # split have sizes span and degree-span, even when side edges coincide.
        old_to_new = defaultdict(Counter)
        expected = Counter()
        for occurrence, previous_edge in occurrences.items():
            after = current_edge(tri, occurrence)
            expected[after] += 1
            old_to_new[previous_edge][after] += 1
        assert all(len(images) == 1 for e, images in old_to_new.items() if e != old_id)
        children = old_to_new[old_id]
        assert sorted(children.values()) == sorted((span, degree - span))
        for child in children:
            expected[child] += 1
        for side in sides:
            expected[current_edge(tri, side)] += 2
        centre, = [e.index() for e in tri.edges() if e.index() not in expected]
        expected[centre] = 2
        assert expected == {e.index(): e.degree() for e in tri.edges()}
        assert potential(tri) <= old_phi - 2
        mark_pillow(tri, old_cuts, switches, old_size)
        table, longest = decode(tri, original, switches)
        assert table == input_table
        moves += 1
        internal += score[0]
        interrupted += score[1]
        repeated += int(score[2] > 0)

    assert moves <= 3 * n and tri.size() <= 7 * n
    assert repeated >= 1 and interrupted >= 2 and internal >= 1 and longest >= 4
    assert tri.isSphere()
    print(f"One-vertex S³, {n} to {tri.size()} tetrahedra in {moves} moves; "
          f"maximum degree 202 to {max(e.degree() for e in tri.edges())}; "
          f"potential {initial_phi} to {potential(tri)}.")
    print(f"{repeated} moves with repeated side edges; {interrupted} earlier pillow "
          f"faces cut, including {internal} internal faces.")
    print(f"All {len(original)} original directed affine face maps recovered after "
          f"every move; longest final path crosses {longest} switches.")


if __name__ == "__main__":
    main()
