"""Check the conjugacy-sum projection against actual face gluings and exact minors.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_conjugated_matching_projection.py
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import prod
from random import Random

import numpy as np
from regina import engine as regina
from verify_face_inventory_moments import FLAGS, LOCAL_MATCH


def registrations(m):
    if m == 1:
        for faces in permutations(range(4)):
            for offsets in product(range(3), repeat=4):
                yield faces, offsets
    else:
        random = Random(20261217)
        for _ in range(240):
            yield random.sample(range(4*m), 4*m), random.choices(range(3), k=4*m)


def data(faces, offsets):
    m = len(faces)//4
    r_to_l = [3*faces[i] + (j+offsets[i]) % 3 for i in range(4*m) for j in range(3)]
    u = [12*t + mate for t in range(m) for mate in LOCAL_MATCH]
    w = list(u)
    for i, left in enumerate(r_to_l):
        w[left] = r_to_l[u[i]]
    return u, w, r_to_l


def manifold(r_to_l):
    m = len(r_to_l)//12
    tri = regina.Triangulation3()
    tets = tri.newTetrahedra(2*m)
    dual = []
    for right in range(0, len(r_to_l), 3):
        left = r_to_l[right]
        right_tet, left_tet = m + right//12, left//12
        source, target = FLAGS[right % 12], FLAGS[left % 12]
        permutation = [target[source.index(v)] for v in range(4)]
        tets[right_tet].join(source[3], tets[left_tet], regina.Perm4(*permutation))
        dual.append((left_tet, right_tet, 1))
    return tri, dual


def signed_columns(u, w):
    n = len(u)
    used = set()
    columns, lengths = [], []
    for i in range(n):
        if i in used:
            continue
        col = [0]*(n//3)
        site, length = i, 0
        while site not in used:
            other = u[site]
            used.update([site, other])
            col[site//3] += 1
            col[other//3] -= 1
            length += 2
            site = w[other]
        assert site == i
        columns.append(col)
        lengths.append(length)
    return columns, lengths


def exact_coefficient(columns, lengths, d):
    result = Fraction(0)
    for col_ids in combinations(range(len(columns)), d):
        scale = 3**d * prod(lengths[j] for j in col_ids)
        for rows in combinations(range(len(columns[0])), d):
            minor = [[columns[j][i] for j in col_ids] for i in rows]
            det = regina.MatrixInt(minor).det().pythonValue()
            result += Fraction(det**2, scale)
    return result


def tree_sum(vertices, edges):
    if vertices == 1:
        return 1
    laplacian = [[0]*vertices for _ in range(vertices)]
    for a, b, weight in edges:
        laplacian[a][a] += weight
        laplacian[b][b] += weight
        laplacian[a][b] -= weight
        laplacian[b][a] -= weight
    return regina.MatrixInt([row[:-1] for row in laplacian[:-1]]).det().pythonValue()


def check(m):
    stats = Counter()
    weights = Counter()
    seen = set()
    for faces, offsets in registrations(m):
        u, w, register = data(faces, offsets)
        key = tuple(w)
        if key in seen:
            continue
        seen.add(key)
        tri, dual = manifold(register)
        if not tri.isConnected():
            continue
        n = len(u)
        identity = np.eye(n)
        s = identity[u] @ identity[w]
        power, factor_sum, projection = identity.copy(), identity.copy(), identity.copy()
        for r in range(2, 6*m+1):
            power = power @ s
            factor_sum += power
            projection = projection @ (factor_sum/r)
        projection = (identity - identity[u]) @ projection/2
        face_projected = projection.reshape(n//3, 3, n//3, 3).sum(axis=(1, 3))/3
        columns, lengths = signed_columns(u, w)
        cols = np.array(columns).T
        assert np.allclose(face_projected, (cols/(3*np.array(lengths))) @ cols.T)
        d = 2*m+1
        rank = np.linalg.matrix_rank(face_projected, tol=1e-8)
        assert rank <= d
        assert (rank == d) == (tri.isValid() and not tri.isIdeal() and tri.homology().rank() == 0)
        stats['connected'] += 1
        if rank != d:
            continue
        stats['full rank'] += 1
        group = tri.homology()
        torsion = prod(group.invariantFactor(i).pythonValue() for i in range(group.countInvariantFactors()))
        primal = [(e.vertex(0).index(), e.vertex(1).index(), e.degree()) for e in tri.edges()]
        assert sorted(lengths) == sorted(wt for _, _, wt in primal)
        expected = Fraction(torsion**2 * tree_sum(2*m, dual) * tree_sum(tri.countVertices(), primal),
                            prod(lengths) * 3**d)
        actual = exact_coefficient(columns, lengths, d)
        assert actual == expected
        assert Fraction(1, 18**d) <= actual <= 1
        weights[torsion] += actual
    print(f'm={m}, {dict(stats)}, sums by integral homology order {dict(sorted(weights.items()))}')
    if m == 1:
        assert len(seen) == 162 and stats['full rank'] == 14
        assert weights == {1: Fraction(8, 27), 2: Fraction(2, 9),
                           3: Fraction(4, 3), 4: Fraction(2, 27)}
        assert sum(weights.values()) / 162 == Fraction(26, 2187)


if __name__ == '__main__':
    check(1)
    check(2)
