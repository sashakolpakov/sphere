"""Check the two complementary PL balls and the rooted collar used in the random host."""

from itertools import pairwise, product

from regina import engine as regina


def triangulate(facets):
    mesh = regina.Triangulation3()
    pending = {}
    for row in sorted(facets):
        cell = mesh.newTetrahedron()
        for corner in range(4):
            key = (corner, row[:corner] + row[corner + 1 :])
            if key in pending:
                cell.join(corner, pending.pop(key), regina.Perm4())
            else:
                pending[key] = cell
    assert mesh.isValid() and mesh.isConnected() and mesh.isOrientable()
    return mesh


def rank_pair_edges(path):
    return {tuple(sorted(pair)) for pair in pairwise(path)}


def verify():
    # Entries in each factor alternate between its two colour classes.
    short = [(0, 1), (1, 0), (0, 0), (1, 1)]
    long = [short[0], *((i % 2, 2 + (i - 1) // 2) for i in range(1, 9)), short[-1]]
    left, right = map(rank_pair_edges, (short, long))
    cycle = left | right
    assert len(cycle) == 12 and len(right) == 9
    whole = {(*x, *y) for x, y in product(cycle, repeat=2)}
    opposite = {(*x, *y) for x, y in product(right, repeat=2)}
    upper = whole - opposite
    root = ((0, 0), (1, 0), (0, 0), (1, 0))
    sphere, ball, cap, shell = map(
        triangulate, (whole, upper, opposite, upper - {root})
    )
    assert sphere.isSphere() and sphere.size() == 144
    assert ball.isBall() and cap.isBall() and (ball.size(), cap.size()) == (63, 81)
    assert ball.countBoundaryTriangles() == cap.countBoundaryTriangles() == 36
    central = ball.tetrahedron(sorted(upper).index(root))
    assert all(central.vertex(i).buildLink().isSphere() for i in range(4))
    assert shell.size() == 62 and shell.countBoundaryComponents() == 2
    assert sorted(
        (c.countTriangles(), c.eulerChar()) for c in shell.boundaryComponents()
    ) == [(4, 2), (36, 2)]
    print("144-tetrahedron sphere, complementary balls of sizes 63 and 81.")
    print("Rooted collar: 62 tetrahedra, boundary spheres of sizes 4 and 36.")


if __name__ == "__main__":
    verify()
