"""Compute ordinary and lifted polygonal linking numbers by generic projection."""

from itertools import combinations
from math import atan2, cos, hypot, pi, sin


def polygonal_tangle(strands, braid):
    labels = list(range(strands))
    paths = [[(4 * i, 0, 0), (4 * i, 0, 0.5), (4 * i, 1, 1)] for i in labels]
    for level, generator in enumerate(braid, 1):
        left = abs(generator) - 1
        for slot, label in enumerate(labels):
            crossing = slot == left or slot == left + 1
            other_side = 1 if slot == left else -1
            rise = other_side * (1 if generator > 0 else -1)
            mid = 4 * slot + (2 * other_side if crossing else 0)
            end = 4 * slot + (4 * other_side if crossing else 0)
            paths[label].append((mid, 1 + (0.5 * rise if crossing else 0), level + 0.5))
            paths[label].append((end, 1, level + 1))
        labels[left], labels[left + 1] = labels[left + 1], labels[left]
    assert labels == list(range(strands)), "The active braid must be pure."
    for i, path in enumerate(paths):
        x = 4 * i + 1
        path.extend([(x, -2, len(braid) + 2), (x, -2, 1), (x, 0, 0.5), (x, 0, 0)])
    return paths


def ribbon_boundary(path, width=0.08):
    extended = [(path[0][0], 0, -width), *path, (path[-1][0], 0, -width)]
    left = [(x, y + width, z) for x, y, z in extended]
    right = [(x, y - width, z) for x, y, z in reversed(extended)]
    return left + right


def cyclic_lift(polygon, degree, sheet, samples):
    result = []
    angle = 0
    for i, (x, y, z) in enumerate(polygon):
        end = polygon[(i + 1) % len(polygon)]
        for j in range(samples):
            t = j / samples
            xx, yy, zz = (start + t * (stop - start) for start, stop in zip((x, y, z), end))
            polar = atan2(zz, yy)
            angle += (polar - angle + pi) % (2 * pi) - pi
            radius = hypot(yy, zz)
            assert radius > 0
            theta = (angle + 2 * pi * sheet) / degree
            result.append((xx, radius * cos(theta), radius * sin(theta)))
    return result


def project_edges(curve, projection):
    a, b = projection
    vertices = [(x + a * z, y + b * z, z) for x, y, z in curve]
    edges = []
    for i, (x, y, z) in enumerate(vertices):
        xx, yy, zz = vertices[(i + 1) % len(vertices)]
        edges.append((x, y, z, xx - x, yy - y, zz - z, min(x, xx), max(x, xx)))
    return edges


def linking(first, second):
    signed = 0
    for x, y, z, dx, dy, dz, xmin, xmax in first:
        for xx, yy, zz, ddx, ddy, ddz, xxmin, xxmax in second:
            if xmax < xxmin or xxmax < xmin:
                continue
            det = dx * ddy - dy * ddx
            if abs(det) < 1e-11:
                continue
            t = ((xx - x) * ddy - (yy - y) * ddx) / det
            u = ((xx - x) * dy - (yy - y) * dx) / det
            if 0 < t < 1 and 0 < u < 1:
                height = z + t * dz - zz - u * ddz
                assert abs(height) > 1e-8
                signed += 1 if (det * height > 0) else -1
    assert signed % 2 == 0, "Use a projection without vertex crossings."
    return signed // 2


def check(braid, projection, samples):
    paths = polygonal_tangle(3, braid)
    original = [project_edges(path, projection) for path in paths]
    pairs = list(combinations(range(len(paths)), 2))
    base = {(i, j): linking(original[i], original[j]) for i, j in pairs}
    assert max(map(abs, base.values())) >= 2
    ribbons = [ribbon_boundary(path) for path in paths]
    for degree in (1, 2, 3, 4):
        lifts = [
            [project_edges(cyclic_lift(ribbon, degree, sheet, samples), projection)
             for sheet in range(degree)]
            for ribbon in ribbons
        ]
        for i, j in pairs:
            for sheet in range(degree):
                coefficient = (2 * (sheet == 0) - (sheet == 1 % degree)
                               - (sheet == -1 % degree))
                assert linking(lifts[i][0], lifts[j][sheet]) == coefficient * base[i, j]
    return list(base.values())


if __name__ == "__main__":
    braid = [1, 1, 2, 2, 2, 2, -1, -2, -2, 1]
    for projection, samples in [((0.2317, -0.3419), 4), ((-0.7349, 0.4173), 7)]:
        matrix = check(braid, projection, samples)
        print(f"input pair linkings {matrix}; degrees 1–4 passed at {samples} samples per edge")
