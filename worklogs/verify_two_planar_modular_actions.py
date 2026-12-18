"""Extract both modular actions and compare the square presentation's integral H1.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_two_planar_modular_actions.py
"""

from verify_ribbon_obstruction_for_one_short_return import compose, inverse, orbits
from verify_two_fourth_powers import cube_flag_rows, regina


def multiply(p, q):
    """Group words are read as walks from left to right."""
    return compose(q, p)


def get_rows(tri):
    flags, ranks = cube_flag_rows(tri)
    colour = {0: 0}
    queue = [0]
    for i in queue:
        for r in ranks:
            j = r[i]
            if j not in colour:
                colour[j] = colour[i] ^ 1
                queue.append(j)
    black = [i for i in queue if not colour[i]]
    indices = {i: j for j, i in enumerate(black)}
    rows = [tuple(indices[ranks[0][ranks[r][i]]] for i in black) for r in (1, 2, 3)]
    even = [j for j, i in enumerate(black) if not flags[i][2].bit_count() % 2]
    names = {j: k for k, j in enumerate(even)}
    to_odd = rows[0]
    to_even = inverse(to_odd)
    return tuple(tuple(names[to_even[row[i]]] for i in even) for row in rows[1:]) + (
        tuple(names[to_odd[to_odd[i]]] for i in even),
    )


def square_presentation(yp, ym, node_plus, node_minus, face):
    d = len(yp)
    forest = {}

    def root(v):
        forest.setdefault(v, v)
        while forest[v] != v:
            forest[v] = forest[forest[v]]
            v = forest[v]
        return v

    chords = {}
    for i in range(d):
        if i != face[i]:
            continue
        a, b = root(("+", node_plus[i])), root(("-", node_minus[i]))
        if a != b:
            forest[a] = b
        else:
            chords[i] = len(chords)
    assert len(chords) == 1 + d // 6
    gp = regina.GroupPresentation(len(chords))
    squares = orbits(range(d), yp, ym)
    assert len(squares) == d // 4
    for square in squares:
        i = square[0]
        darts = (i, yp[i], ym[yp[i]], ym[i])
        assert set(darts) == set(square)
        rel = regina.GroupExpression()
        for j, dart in enumerate(darts):
            edge = face[dart]
            if edge in chords:
                rel.addTermLast(chords[edge], (-1) ** j)
        gp.addRelation(rel)
    return gp


def orbit_labels(blocks, d):
    labels = [None] * d
    for block in blocks:
        for i in block:
            labels[i] = min(block)
    return labels


def verify(tri):
    x, y, h = get_rows(tri)
    d = len(x)
    u = multiply(inverse(x), y)
    xm, ym = multiply(h, x), multiply(h, y)
    assert multiply(inverse(xm), ym) == u
    assert multiply(y, ym) == multiply(ym, y) == h
    assert len(orbits(range(d), x, y, h)) == 1
    for row, order in ((x, 3), (xm, 3), (y, 2), (ym, 2), (h, 2)):
        assert {len(c) for c in orbits(range(d), row)} == {order}
    face = orbit_labels(orbits(range(d), u), d)
    labels = []
    for xp, yp in ((x, y), (xm, ym)):
        nodes = orbits(range(d), xp, yp)
        for node in nodes:
            assert len({face[i] for i in node}) - len(node) // 6 == 2
        labels.append(orbit_labels(nodes, d))
    gp = square_presentation(y, ym, *labels, face)
    assert gp.abelianisation() == tri.homology()
    gp.simplify()
    return d, len(set(labels[0])), len(set(face)), str(gp.abelianisation())


if __name__ == "__main__":
    for sample in (
        regina.Example3.threeSphere(), regina.Example3.lens(5, 2),
        regina.Example3.sphereBundle(), regina.Example3.threeTorus(),
    ):
        print(sample.isoSig(), verify(sample))
