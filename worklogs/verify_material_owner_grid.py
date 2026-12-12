"""Build the doubled prism chart and check its sphere and every marked incidence."""

from itertools import combinations

from verify_doubled_fan_pair_merger import from_cells


def crossing(high, low):
    return (1, high, low)


def clipped_prism(vertices, width, side):
    highs = [i for i in vertices if i < width]
    lows = [i for i in vertices if i >= width]
    faces = []
    for boundary in combinations(vertices, 3):
        polygon = []
        for i, j in zip(boundary, boundary[1:] + boundary[:1]):
            if i >= width:
                polygon.append((0, side, i))
            if (i < width) != (j < width):
                polygon.append(crossing(min(i, j), max(i, j)))
        if len(polygon) >= 3:
            faces.append(polygon)
    if len(highs) == 1:
        faces.append([crossing(highs[0], j) for j in lows])
    else:
        a, b = highs
        u, v = lows
        faces.append([crossing(a, u), crossing(b, u), crossing(b, v), crossing(a, v)])
    apex = min(map(min, faces))
    result = []
    for face in faces:
        if apex in face:
            continue
        start = face.index(min(face))
        ring = face[start:] + face[:start]
        for i in range(1, len(ring) - 1):
            result.append((apex, ring[0], ring[i], ring[i + 1]))
    assert len(result) == 3
    return result


def check(width):
    cells = []
    for side in (0, 1):
        for i in range(width + 1):
            for j in range(width):
                vertices = (i, (i + 1) % (width + 1),
                            width + 1 + j, width + 1 + (j + 1) % width)
                cells.extend(clipped_prism(vertices, width, side))
    assert len(cells) == len(set(map(frozenset, cells))) == 6 * width * (width + 1)
    edges = {frozenset(edge) for cell in cells for edge in combinations(cell, 2)}
    for i in range(width):
        for j in range(width):
            owner = width + 1 + j
            station = crossing(i, owner)
            neighbour = crossing(i, width + 1 + (j + 1) % width)
            assert frozenset((station, neighbour)) in edges
            for side in (0, 1):
                assert frozenset((station, (0, side, owner))) in edges
    triangulation = from_cells(cells)
    assert triangulation.isValid() and triangulation.isClosed()
    assert triangulation.countVertices() == width**2 + 2 + 2 * (width + 1)
    triangulation.simplify()
    assert triangulation.isSphere()
    return len(cells)


if __name__ == "__main__":
    for width in (4, 6, 8):
        print(f"Width {width}: {check(width)} tetrahedra; all owner edges and the sphere verified.")
