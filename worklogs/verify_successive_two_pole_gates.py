"""Check the two flips that present a newly printed edge at the original poles."""

from argparse import ArgumentParser

try:
    from regina import Example3, Perm4
except ImportError:
    from regina.engine import Example3, Perm4


def edge_between(tri, names, pair):
    endpoints = {names[key] for key in pair}
    return [edge for edge in tri.edges()
            if {edge.vertex(i).index() for i in range(2)} == endpoints]


def gate_face(tri, names, gate, pole):
    edge, = edge_between(tri, names, gate)
    vertices = {names[key] for key in (*gate, pole)}
    return next(face for face in tri.triangles()
                if {face.vertex(j).index() for j in range(3)} == vertices
                and any(face.edge(j).index() == edge.index() for j in range(3)))


def insert_pillow(tri, face):
    flag = face.embedding(0)
    cell, facet = flag.simplex(), flag.face()
    other, gluing = cell.adjacentTetrahedron(facet), cell.adjacentGluing(facet)
    cell.unjoin(facet)
    near, far = tri.newTetrahedra(2)
    for j in range(4):
        if j != facet:
            near.join(j, far, Perm4())
    cell.join(facet, near, Perm4())
    far.join(facet, other, gluing)
    return near.vertex(facet).index()


def surviving_corners(tri, names, removed=()):
    lookup = {index: name for name, index in names.items()}
    corners = {}
    for cell in tri.tetrahedra():
        if cell.index() in removed:
            continue
        for j in range(4):
            index = cell.vertex(j).index()
            if index in lookup:
                corners[lookup[index]] = cell, j
    assert corners.keys() == names.keys()
    return corners


def transport(corners):
    return {name: cell.vertex(j).index() for name, (cell, j) in corners.items()}


def flip_bank(tri, names, core, opposite, pole):
    facet = next(j for j in range(4) if core.vertex(j).index() == names[opposite])
    bank = core.adjacentTetrahedron(facet)
    assert bank.vertex(core.adjacentGluing(facet)[facet]).index() == names[pole]
    saved = surviving_corners(tri, names, (core.index(), bank.index()))
    assert tri.pachner(core.triangle(facet))
    return transport(saved)


def unary_disk(tri, names, pole, leaf):
    """Insert a pillow on the two triangles sharing the given pole-to-a edge."""
    banks = []
    for corner in (leaf, 'b'):
        face = gate_face(tri, names, (pole, 'a'), corner)
        flag = face.embedding(0)
        cell, facet = flag.simplex(), flag.face()
        local = tuple(next(j for j in range(4) if cell.vertex(j).index() == names[key])
                      for key in (pole, 'a', corner)) + (facet,)
        perm = cell.adjacentGluing(facet)
        banks.append([(cell, local),
                      (cell.adjacentTetrahedron(facet), tuple(perm[j] for j in local))])
    for (cell, local), _ in banks:
        cell.unjoin(local[3])
    shores = []
    for pair in banks:
        sheets = []
        for cell, local in pair:
            new = tri.newTetrahedron()
            direction = cell.edge(local[0], local[1]).index()
            sheets.append((new, direction, cell, local))
        shores.append(sheets)
    for sheets in shores:
        left, right = sheets[0][0], sheets[1][0]
        for facet in (0, 1):
            left.join(facet, right, Perm4())
    for new, direction, _, _ in shores[0]:
        other, = (right for right, axis, _, _ in shores[1] if axis == direction)
        new.join(2, other, Perm4())
    for sheets in shores:
        for new, _, old, local in sheets:
            new.join(3, old, Perm4(*local))
    return shores[0][0][0].vertex(3).index()


def check_four_corners():
    tri = Example3.simplicialSphere()
    names = dict(zip(('A', 'B', 'a', 'b', 'spare'), range(5)))
    for pole, leaf in [('A', 'L'), ('B', 'R')]:
        face = gate_face(tri, names, (pole, 'a'), 'spare')
        saved = surviving_corners(tri, names)
        fresh = insert_pillow(tri, face)
        names = transport(saved)
        names[leaf] = fresh
    for pole, leaf, tip in [('A', 'L', 'x'), ('B', 'R', 'y')]:
        saved = surviving_corners(tri, names)
        fresh = unary_disk(tri, names, pole, leaf)
        names = transport(saved)
        names[tip] = fresh
    old_size = tri.size()
    edge, = edge_between(tri, names, ('a', 'b'))
    word = [flag.simplex().vertex(flag.vertices()[2]).index() for flag in edge.embeddings()]
    saved = surviving_corners(tri, names)
    assert tri.move02(edge, word.index(names['x']), word.index(names['y']))
    names = transport(saved)
    xy, = edge_between(tri, names, ('x', 'y'))
    removed = {flag.simplex().index() for flag in xy.embeddings()}
    saved = surviving_corners(tri, names, removed)
    assert tri.collapseEdge(xy)
    names = transport(saved)
    assert names['x'] == names['y']
    names['z'] = names.pop('x')
    del names['y']
    assert tri.size() == old_size and tri.isSphere()
    assert len(edge_between(tri, names, ('a', 'b'))) == 2
    arc, = edge_between(tri, names, ('a', 'z'))
    for pole in ('A', 'B'):
        daughters = {direction.index() for direction in edge_between(tri, names, (pole, 'a'))}
        assert len(daughters) == 2
        touched = set()
        for face in tri.triangles():
            edge_ids = {face.edge(j).index() for j in range(3)}
            if arc.index() in edge_ids:
                touched.update(daughters & edge_ids)
        assert touched == daughters
    assert all(edge_between(tri, names, ('z', leaf)) for leaf in ('L', 'R'))
    return tri.size()


def angular_word(edge):
    return [em.simplex().vertex(em.vertices()[2]).index() for em in edge.embeddings()]


def common_face_axis(face, names, key):
    pair = {names['a'], names[key]}
    return next(face.edge(j) for j in range(3)
                if {face.edge(j).vertex(i).index() for i in (0, 1)} == pair)


def cohort_test():
    tri = Example3.simplicialSphere()
    names = dict(zip(('A', 'B', 'a', 'g'), range(4)))
    labels = tuple(f'q{i}' for i in range(16))
    for label in labels:
        face = gate_face(tri, names, ('a', 'g'), 'A')
        saved = surviving_corners(tri, names)
        fresh = insert_pillow(tri, face)
        names = transport(saved)
        names[label] = fresh

    parents = ['g']
    for group in [labels[::4], labels[1::4], labels[2::4], labels[3::4]]:
        for leaf in group:
            current = gate_face_for_tip(tri, names, leaf, parents[0])
            for parent, successor in zip(parents, parents[1:]):
                axis = common_face_axis(current, names, parent)
                word = angular_word(axis)
                start = tri.size()
                saved = surviving_corners(tri, names)
                assert tri.move02(axis, word.index(names[leaf]), word.index(names[successor]))
                names = transport(saved)
                # This is the true destination specified by the actual transferred panel.
                cell = tri.tetrahedron(start)
                opposite = next(j for j in range(4) if cell.vertex(j).index() == names[parent])
                current = cell.triangle(opposite)
                assert common_face_axis(current, names, successor)
        top = parents[-1]
        live = set(group)
        representative = None
        while len(live) > 1:
            tip = min(live - {representative})
            axis = common_face_axis(gate_face_for_tip(tri, names, tip, top), names, top)
            word = angular_word(axis)
            index_names = {names[name]: name for name in live}
            sequence = [index_names[v] for v in word if v in index_names]
            assert set(sequence) == live
            left = representative if representative is not None else sequence[0]
            right = sequence[(sequence.index(left) + 1) % len(sequence)]
            saved = surviving_corners(tri, names)
            assert tri.move02(axis, word.index(names[left]), word.index(names[right]))
            names = transport(saved)
            merge, = edge_between(tri, names, (left, right))
            removed = {em.simplex().index() for em in merge.embeddings()}
            saved = surviving_corners(tri, names, removed)
            assert tri.collapseEdge(merge)
            names = transport(saved)
            assert names[left] == names.pop(right)
            live.remove(right)
            representative = left
        representative, = live
        parents.append(representative)
        assert tri.isSphere()
    return tri.size()


def gate_face_for_tip(tri, names, tip, endpoint):
    wanted = {names['a'], names[tip], names[endpoint]}
    return next(face for face in tri.triangles()
                if {face.vertex(j).index() for j in range(3)} == wanted)


def check(rounds):
    tri = Example3.simplicialSphere()
    initial = tri.size()
    names = dict(zip(('A', 'B', 'a', 'b'), range(4)))
    gate = ('a', 'b')
    records = []
    for i in range(rounds):
        x, y = f'x{i}', f'y{i}'
        for tip, pole in [(x, 'A'), (y, 'B')]:
            face = gate_face(tri, names, gate, pole)
            saved = surviving_corners(tri, names)
            index = insert_pillow(tri, face)
            names = transport(saved)
            names[tip] = index
        edge, = edge_between(tri, names, gate)
        word = [em.simplex().vertex(em.vertices()[2]).index() for em in edge.embeddings()]
        start = tri.size()
        saved = surviving_corners(tri, names)
        assert tri.move02(edge, word.index(names[x]), word.index(names[y]))
        names = transport(saved)
        left, right = tri.tetrahedron(start), tri.tetrahedron(start + 1)
        names = flip_bank(tri, names, left, y, 'A')
        names = flip_bank(tri, names, right, x, 'B')
        for successor in [(x, y), (gate[0], x), (gate[0], y), (gate[1], x), (gate[1], y)]:
            for pole in ('A', 'B'):
                gate_face(tri, names, successor, pole)
        gate = (x, y)
        records.append(gate)
        assert all(edge_between(tri, names, pair) for pair in records)
        assert tri.size() == initial + 8 * (i + 1)
        assert tri.isValid() and tri.isSphere()
    return tri.size()


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('rounds', type=int, nargs='?', default=12)
    rounds = parser.parse_args().rounds
    if rounds < 1:
        parser.error('the number of rounds must be positive')
    print(f'Four interleaved cohorts collected in a {cohort_test()}-tetrahedron sphere')
    print(f'Four daughter combinations on a shared edge in a {check_four_corners()}-tetrahedron sphere')
    print(f'{rounds} successive pairs retained in a {check(rounds)}-tetrahedron sphere')
