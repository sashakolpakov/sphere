"""Enumerate small paired-circle hulls from exact orientation determinants."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import cos, pi, sin
from random import Random


def circle(m, seed):
    """Rational points on the circle in the specified nearly regular order."""
    rng = Random(seed)
    points = []
    for i in range(m):
        angle = 2 * pi * (i + 0.19) / m + rng.uniform(-0.007, 0.007) / m
        # Use the stereographic chart centred on the nearer coordinate pole.
        sign = 1 if cos(angle) >= 0 else -1
        slope = Fraction(sin(angle) / (1 + sign * cos(angle))).limit_denominator(10**6)
        a, b = slope.numerator, slope.denominator
        points.append((sign * (b*b - a*a), 2*a*b, a*a + b*b))
    return points


def determinant(rows):
    """Bareiss elimination on a small homogeneous integer determinant."""
    a = [row.copy() for row in rows]
    sign, previous = 1, 1
    for j in range(len(a)-1):
        pivot = next((s for s in range(j, len(a)) if a[s][j] != 0), None)
        if pivot is None:
            return 0
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            sign = -sign
        for i in range(j+1, len(a)):
            for k in range(j+1, len(a)):
                a[i][k] = (a[j][j]*a[i][k] - a[i][j]*a[j][k]) // previous
        previous = a[j][j]
    return sign * a[-1][-1]


def sphere_table(polygon, second, perm):
    m = len(perm)
    points = []
    for i, j in enumerate(perm):
        x, y, d = polygon[i]
        u, v, e = second[j]
        points.append([x*e, y*e, u*d, v*d, d*e])
    orientation = {}
    for five in combinations(range(m), 5):
        det = determinant([points[i] for i in five])
        assert det, ('non-generic fixture', five)
        orientation[five] = 1 if det > 0 else -1
    facets = []
    for face in combinations(range(m), 4):
        sides = set()
        for j in range(m):
            if j not in face:
                ordered = tuple(sorted((*face, j)))
                sides.add(orientation[ordered] * (-1)**sum(i > j for i in face))
        if len(sides) == 1:
            facets.append(face)
    ridges = Counter(ridge for face in facets for ridge in combinations(face, 3))
    incidence = Counter(e for face in facets for e in combinations(face, 2))
    third_vertices = Counter(e for triangle in ridges for e in combinations(triangle, 2))
    assert incidence == third_vertices
    edges = set(incidence)
    selected = {e for e, _ in incidence.most_common(m - 1)}
    touched = sum(any(e in selected for e in combinations(face, 2)) for face in facets)
    assert touched * touched <= len(selected) * sum(degree * degree for degree in incidence.values())
    assert set(ridges.values()) == {2}
    assert len(facets) == len(edges) - m
    red = list(range(m))
    green = sorted(range(m), key=perm.__getitem__)
    for route in (red, green):
        assert all(tuple(sorted((a, b))) in edges for a, b in zip(route, route[1:]+route[:1]))
    recovered = [green.index(i) for i in red]
    assert recovered == perm
    return len(edges), len(facets)


if __name__ == '__main__':
    rng = Random(47381)
    for m in (6, 9, 13, 17):
        p = circle(m, 577)
        q = circle(m, 733)
        counts = [sphere_table(p, q, rng.sample(range(m), m)) for _ in range(6)]
        print(m, 'vertices; facets', [f for _, f in counts], flush=True)
