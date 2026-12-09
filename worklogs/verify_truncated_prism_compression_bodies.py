#!/usr/bin/env python3
"""Check the homology predicted by the geometric pivot cancellations."""

from random import Random

from verify_edge_orbit_sphere_registration import components, cycles, relative, triangulation
from verify_signed_plane_face_groups import face_presentation


def prism_rows(n):
    k = n - 1
    rotations = {}
    for i in range(k):
        rotations[i] = ((i + 1) % k, i + k, (i - 1) % k)
        rotations[i + k] = ((i - 1) % k + k, i, (i + 1) % k + k)
    marked = set(range(n + 1))

    def endpoint(v, w):
        return (v, rotations[v].index(w) if v in marked else -1)

    chart = {}
    triangles = []
    for v, neighbours in rotations.items():
        if v in marked:
            triangle = []
            for j, w in enumerate(neighbours):
                here = (v, j)
                after = (v, (j + 1) % 3)
                chart[here] = [endpoint(w, v), after, (v, (j - 1) % 3)]
                triangle.append((here, after))
            triangles.append(triangle)
        else:
            chart[v, -1] = [endpoint(w, v) for w in neighbours]
    darts = [(v, w) for v in chart for w in chart[v]]
    index = {dart: i for i, dart in enumerate(darts)}
    A = tuple(index[v, chart[v][(chart[v].index(w) + 1) % 3]] for v, w in darts)
    U = tuple(index[w, v] for v, w in darts)
    faces = cycles(relative(A, U))
    face_sets = {frozenset(min(i, U[i]) for i in face) for face in faces}
    triangles = [[min(index[d], U[index[d]]) for d in t] for t in triangles]
    assert all(frozenset(t) in face_sets for t in triangles)
    assert len(faces) == 2 * n + 2
    return A, U, triangles


def generate(n, rng):
    A, U, triangles = prism_rows(n)
    pivots = [t[0] for t in triangles]
    erased = [i for t in triangles for i in t[1:]]
    reserved = set(pivots + erased)
    ordinary = [i for i, j in enumerate(U) if i < j and i not in reserved]
    rng.shuffle(ordinary)
    erased += ordinary[:n - 5]
    ordinary = ordinary[n - 5:]
    rng.shuffle(erased)
    paths = [erased[i:i+3] for i in range(0, len(erased), 3)]
    closed = [[p] + ordinary[2*i:2*i+2] for i, p in enumerate(pivots)]
    T = list(range(len(U)))
    for wrap, parts in ((False, paths), (True, closed)):
        for part in parts:
            rng.shuffle(part)
            darts = [i if rng.randrange(2) else U[i] for i in part]
            for j in range(3 if wrap else 2):
                a, b = darts[j], U[darts[(j+1) % 3]]
                T[a], T[b] = b, a
    return tuple(range(len(A))), A, U, tuple(U[j] for j in T)


def links(rows):
    left, middle, right = rows
    a, b = relative(left, middle), relative(left, right)
    count = len(components((a, b)))
    chi = len(cycles(a)) + len(cycles(b)) + len(cycles(relative(middle, right))) - len(a)
    assert (2 * count - chi) % 2 == 0
    return count, count - chi // 2


def main():
    rng = Random(20261209)
    for n in (5, 7, 11, 16):
        observed = []
        for _ in range(4):
            I, A, U, C = rows = generate(n, rng)
            assert links((I, A, U)) == (1, 0)
            assert links((I, U, C)) == (2 * n, 0)
            k, h = links((I, A, C))
            c, h_minus = links((A, U, C))
            assert k == 1 and h_minus == h - n - 1 + c
            group = face_presentation(rows)
            group.simplify()
            assert group.countGenerators() == 0
            native = triangulation(rows)
            assert native.isValid() and native.isOrientable()
            homology = native.homology()
            assert homology.countInvariantFactors() == 0 and homology.rank() == h + h_minus
            observed.append((h, h_minus))
        print(f"n={n}, (outer genus, total lower genus): {observed}", flush=True)


if __name__ == "__main__":
    main()
