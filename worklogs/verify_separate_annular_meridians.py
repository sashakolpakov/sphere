"""Cut the two halves of an oblique annular chart on their own swept disks."""

from collections import defaultdict

from verify_interleaved_two_hub_reset import R


def vertex(width, side, axis, across, triangle_index):
    if triangle_index == 0:
        return (side, axis % (2 * width), 0)
    across += triangle_index - 1
    xx, yy = (axis, across) if side == 0 else (across, axis)
    wrap, local_x = divmod(xx, 2 * width)
    return (2, local_x, yy - 2 * width * wrap)


def piece(width, depth, sides, cut=False):
    table = R.Triangulation3()
    faces = defaultdict(list)
    for side in sides:
        for x in range(width):
            for y in range(x, x + depth):
                i, j = (x, y) if side == 0 else (y, x)
                for a in (2 * i, 2 * i + 1):
                    for b in (2 * j, 2 * j + 1):
                        # Staircase tetrahedra of an interval times a triangle.
                        for step in (0, 1, 2):
                            coordinates = [(0, k) for k in range(step + 1)] + [
                                (1, k) for k in range(step, 3)
                            ]
                            vertices = [
                                vertex(width, side, a + u, b, v) for u, v in coordinates
                            ]
                            tet = table.newTetrahedron()
                            for f in range(4):
                                wall = [coordinates[k] for k in range(4) if k != f]
                                exposed = cut and all(
                                    (a + u) % (2 * width) == 1 for u, _ in wall
                                )
                                # Opposite banks of the chosen meridian stay open.
                                if not exposed:
                                    key = tuple(
                                        sorted(vertices[k] for k in range(4) if k != f)
                                    )
                                    faces[key].append((tet, f, vertices))
    for copies in faces.values():
        assert 1 <= len(copies) <= 2
        if len(copies) == 2:
            (a, f, source), (b, g, target) = copies
            mapping = [g if j == f else target.index(v) for j, v in enumerate(source)]
            a.join(f, b, R.Perm4(*mapping))
    assert table.isValid() and table.isOrientable() and table.isConnected()
    return table


def check(width, depth):
    for side in (0, 1):
        half = piece(width, depth, (side,))
        assert half.isSolidTorus()
        ball = piece(width, depth, (side,), cut=True)
        assert ball.isBall()
        # One swept meridian gains two copies of its face triangles.
        assert (
            ball.countBoundaryTriangles() - half.countBoundaryTriangles() == 4 * depth
        )
    together = piece(width, depth, (0, 1))
    assert together.isSolidTorus()
    crossings = sum(j % width == 0 for j in range(depth))
    assert crossings == (depth + width - 1) // width
    print(
        f"period {width}, depth {depth}, perimeter {4 * width}, "
        f"selected intersections {crossings}, joint grid distance at least {depth - 1}"
    )


if __name__ == "__main__":
    check(4, 5)
    check(6, 12)
