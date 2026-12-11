"""Check both pairings of the four triangular mouths on their own four-cell template."""

from verify_local_meridian_fan_edits import R


# Names refer to the four parameter faces. Within each face the order is the
# native triangular ordering in the height-three fixture; the cone tip is 3.
FACES = ('A', 'B', 'C', 'D')
#               Triangles meet across these six edges on the boundary sphere.
RIM = (
    ('A', 0, 'B', (0, 2, 1, 3)),
    ('A', 1, 'C', (1, 0, 2, 3)),
    ('A', 2, 'B', (0, 2, 1, 3)),
    ('B', 2, 'D', (2, 1, 0, 3)),
    ('C', 1, 'D', (0, 2, 1, 3)),
    ('C', 2, 'D', (0, 2, 1, 3)),
)
OLD = (('A', 'C', (1, 0, 2)), ('B', 'D', (2, 1, 0)))
NEW = (('A', 'B', (0, 2, 1)), ('C', 'D', (0, 2, 1)))


def check(pairs):
    model = R.Triangulation3()
    cells = {name: model.newTetrahedron() for name in FACES}
    for left, opposite, right, perm in RIM:
        cells[left].join(opposite, cells[right], R.Perm4(*perm))
    assert model.isBall()
    boundary = model.boundaryComponent(0)
    assert (boundary.countVertices(), boundary.countEdges(), boundary.countTriangles()) == (4, 6, 4)
    for i, (left, right, perm) in enumerate(pairs):
        cells[left].join(3, cells[right], R.Perm4(*perm, 3))
        if i == 0:
            assert model.isBall() and model.countBoundaryTriangles() == 2
    assert model.isClosed() and model.isValid() and model.isSphere()
    return model.isoSig()


if __name__ == '__main__':
    print('original', check(OLD))
    print('switched', check(NEW))
