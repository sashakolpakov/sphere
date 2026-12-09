#!/usr/bin/env python3
"""Exact face-band identities; optionally check universal native dipoles.

Ordinary run needs only Python.  --native additionally needs Regina and the
runtime documented in verify_edge_orbit_sphere_registration.py.
"""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
import json
from random import Random

from verify_open_alternating_face_forests import (
    connected, cycles, from_cycles, inverses, involutions,
)


def components(*rows):
    unseen = set(range(len(rows[0])))
    answer = []
    while unseen:
        found, todo = set(), [min(unseen)]
        while todo:
            x = todo.pop()
            if x not in found:
                found.add(x)
                todo.extend(row[x] for row in rows)
        unseen -= found
        answer.append(found)
    return answer


def rank(matrix):
    if not matrix or not matrix[0]:
        return 0
    a = [[Fraction(x) for x in row] for row in matrix]
    pivot = 0
    for col in range(len(a[0])):
        found = next((i for i in range(pivot, len(a)) if a[i][col]), None)
        if found is None:
            continue
        a[pivot], a[found] = a[found], a[pivot]
        for i in range(pivot + 1, len(a)):
            if a[i][col]:
                ratio = a[i][col] / a[pivot][col]
                a[i] = [x - ratio*y for x, y in zip(a[i], a[pivot])]
        pivot += 1
    return pivot


def band_data(F, T):
    faces = cycles(F)
    face_of = {x: i for i, row in enumerate(faces) for x in row}
    parent = list(range(len(faces)))
    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    pairs = [(x, y) for x, y in enumerate(T) if x < y]
    for x, y in pairs:
        parent[root(face_of[x])] = root(face_of[y])
    classes = {}
    for i in range(len(faces)):
        classes.setdefault(root(i), set()).add(i)
    b = len(cycles([F[T[x]] for x in range(len(F))]))
    twice_h = 2*len(classes)-len(faces)+len(pairs)-b
    assert twice_h >= 0 and twice_h % 2 == 0
    return face_of, list(classes.values()), twice_h // 2, b


def check(A, T, U=None):
    size = len(A)
    if U is None:
        U = [x ^ 1 for x in range(size)]
    ai = inverses(A)
    F, C = [ai[U[x]] for x in range(size)], [U[T[x]] for x in range(size)]
    f = len(cycles(F))
    face_of, bands, h, b = band_data(F, T)
    r, c = sum(x < y for x, y in enumerate(T)), len(bands)
    closed = [part for part in components(U, T) if all(T[x] != x for x in part)]
    q = len(closed)
    B = [[0]*q for _ in range(f)]
    B_band = [[0]*q for _ in range(f)]
    T0 = list(T)
    for j, part in enumerate(closed):
        x, positive = min(part), set()
        while x not in positive:
            positive.add(x)
            x = C[x]
        assert len(positive)*2 == len(part)
        sign = {x: (1 if x in positive else -1) for x in part}
        for x in part:
            B[face_of[x]][j] += sign[x]
            assert sign[U[x]] == -sign[x] and sign[T[x]] == -sign[x]
            if x < T[x]:
                B_band[face_of[x]][j] += sign[x]
                B_band[face_of[T[x]]][j] -= sign[x]
        x = min(part)
        y = T[x]
        T0[x], T0[y] = x, y
    assert B == B_band
    for part in bands:
        assert all(sum(B[i][j] for i in part) == 0 for j in range(q))
    rho = rank(B)
    assert rho <= f-c
    k = len(components(A, C))
    twice_g = 2*k-len(cycles(A))-len(cycles(C))-b+size
    assert twice_g >= 0 and twice_g % 2 == 0
    g = twice_g // 2
    assert g == k-1+f-c+h-q
    if rho == q:
        assert k == 1
        assert (g == 0) == (h == 0 and c == f-q)
    _, bands0, h0, b0 = band_data(F, T0)
    C0 = [U[T0[x]] for x in range(size)]
    assert connected(A, C0)
    g0 = (2-len(cycles(A))-len(cycles(C0))-b0+size)//2
    assert g0 == f-len(bands0)+h0
    assert (q+b0-b) % 2 == 0
    jclose = (q+b0-b)//2
    if k == 1:
        assert g == g0-q+jclose
    if rho == q and g == 0:
        assert h0 == 0
        assert q-(len(bands0)-c) == g0
    return rho == q, rho == q and g == 0


def ordinary():
    results = []
    for m in range(1, 4):
        U = [x ^ 1 for x in range(2*m)]
        counts = Counter()
        for A in permutations(range(2*m)):
            if not connected(A, U):
                continue
            ai = inverses(A)
            F = [ai[U[x]] for x in range(2*m)]
            if len(cycles(A))+m+len(cycles(F))-2*m != 2:
                continue
            counts['plane_charts'] += 1
            for T in involutions(2*m):
                full, good = check(A, T)
                counts['tables'] += 1
                counts['full_rank'] += full
                counts['full_rank_planar'] += good
        results.append({'edges': m, **counts})
    for m in (4, 5):
        fixtures = {
            'path': [[0]]+[[2*i-1,2*i] for i in range(1,m)]+[[2*m-1]],
            'star': [list(range(0,2*m,2))]+[[i] for i in range(1,2*m,2)],
            'cycle': [[2*i,(2*i-1)%(2*m)] for i in range(m)],
        }
        for name, rows in fixtures.items():
            counts = Counter()
            for T in involutions(2*m):
                full, good = check(from_cycles(rows,2*m), T)
                counts['tables'] += 1
                counts['full_rank'] += full
                counts['full_rank_planar'] += good
            results.append({'fixture':name, 'edges':m, **counts})
    return results


def native():
    import verify_edge_orbit_sphere_registration as v
    rng, summary = Random(104729), []
    fixtures = v.sphere_fixtures(6) + [('poincare_homology_sphere_negative',v.regina.Example3.poincare())]
    for case, source in fixtures:
        rows, by_face = v.flag_rows(source,104729)
        _, A, U, initial_C = rows
        F = v.relative(A,U)
        initial_T = v.relative(U,initial_C)
        of, parts0, h, _ = band_data(F,initial_T)
        expected = {frozenset(part) for part in parts0}
        assert len(expected) == source.countEdges()
        assert h == 0 and all(len(part)==2 for part in expected)
        assert all(of[x] != of[y] for x,y in enumerate(initial_T) if x<y)
        edges = v.dual_edges(source)
        trees = [tree for tree in combinations(edges,source.size()-1)
                 if v.is_tree(tree,edges,source.size())]
        count = 0
        selected = trees if source.size()<=3 else [rng.choice(trees) for _ in range(8)]
        for tree in selected:
            choices = product(range(3),repeat=len(tree)) if source.size()<=3 else [tuple(rng.randrange(3) for _ in tree)]
            for indices in choices:
                pairs = [by_face[edge][index] for edge,index in zip(tree,indices)]
                result = v.join_tree(rows,pairs)
                T = v.relative(U,result[3])
                _, parts, h, _ = band_data(F,T)
                assert h == 0 and {frozenset(part) for part in parts} == expected
                assert all(of[x] != of[y] for x,y in enumerate(T) if x<y)
                full, good = check(A,T,U)
                if case == 'poincare_homology_sphere_negative':
                    assert full and good and str(source.homology()) == '0'
                    assert not source.isSphere()
                count += 1
        summary.append({'fixture':case,'tetrahedra':source.size(),'dipole_checks':count})
    return summary


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--native',action='store_true')
    args = parser.parse_args()
    print(json.dumps(native() if args.native else ordinary(),indent=2))
