#!/usr/bin/env python3
"""Forest rank and pairing propagation, without individual alpha names.

The decoder gets rooted cyclic face charts, an arc involution, ONE/TWO
roles, and the exceptional pairs. It never receives the forest or beta
names. This tests reconstruction, not planarity of a surface diagram.
"""
from itertools import combinations
from random import Random


def components(n, edges):
    parent = list(range(n))
    def root(v):
        while parent[v] != v:
            v = parent[v]
        return v
    forest = True
    for a, b in edges:
        a, b = root(a), root(b)
        if a == b:
            forest = False
        parent[a] = b
    groups = {}
    for v in range(n):
        groups.setdefault(root(v), []).append(v)
    return forest, list(groups.values())


def binary_rank(columns):
    basis = {}
    for x in columns:
        while x:
            p = x.bit_length() - 1
            if p not in basis:
                basis[p] = x
                break
            x ^= basis[p]
    return len(basis)


def decode(faces, arc, role, exceptions):
    owner = {p: f for f, cycle in faces.items() for p in cycle}
    partner, queue = {}, []
    def install(a, b):
        assert a != b
        if a in partner or b in partner:
            assert partner.get(a) == b and partner.get(b) == a
            return
        partner[a], partner[b] = b, a
        queue.append((a, b))
    for a, b in exceptions:
        install(a, b)
    for p, q in arc.items():
        if role[p] == 1:
            install(owner[p], owner[q])
    while queue:
        a, b = queue.pop()
        assert len(faces[a]) == len(faces[b])
        for j, p in enumerate(faces[a]):
            q = faces[b][-j % len(faces[b])]
            assert role[p] == role[q]
            if role[p] == 2:
                install(owner[arc[p]], owner[arc[q]])
    return partner


def check_forest(m, edges, rng):
    ok, groups = components(m + 1, edges)
    columns = [sum(1 << (v - 1) for v in e if v) for e in edges]
    assert (binary_rank(columns) == len(edges)) == ok
    if not ok:
        return False
    roots = [min(group) for group in groups if 0 not in group]
    assert len(roots) == m - len(edges)
    face_ids = list(range(2 * m))
    rng.shuffle(face_ids)
    actual = {face_ids[2 * i]: face_ids[2 * i + 1] for i in range(m)}
    actual.update({v: k for k, v in list(actual.items())})
    faces, role, port, arc = {}, {}, {}, {}
    next_port = 0
    for v in range(1, m + 1):
        local = [e for e, ends in enumerate(edges) if v in ends]
        local += [None] * rng.randrange(1, 4)
        rng.shuffle(local)
        cycles = [[], []]
        for side in (0, 1):
            for e in local:
                p = next_port
                next_port += 1
                cycles[side].append(p)
                role[p] = 0 if e is None else 1 + (0 not in edges[e])
                if e is not None:
                    port[v, e, side] = p
        cycles[1] = cycles[1][:1] + cycles[1][:0:-1]
        faces[face_ids[2 * (v - 1)]] = cycles[0]
        faces[face_ids[2 * (v - 1) + 1]] = cycles[1]
    for e, (a, b) in enumerate(edges):
        if a == 0:
            pairs = [(port[b, e, 0], port[b, e, 1])]
        else:
            s = rng.randrange(2)
            pairs = [(port[a, e, j], port[b, e, j ^ s]) for j in (0, 1)]
        for p, q in pairs:
            arc[p], arc[q] = q, p
    exceptions = [(face_ids[2 * (v - 1)], face_ids[2 * (v - 1) + 1])
                  for v in roots]
    assert decode(faces, arc, role, exceptions) == actual
    return True


def main():
    rng = Random(830915)
    forests = matrices = 0
    for m in range(1, 6):
        all_edges = list(combinations(range(m + 1), 2))
        for r in range(m + 1):
            for edges in combinations(all_edges, r):
                matrices += 1
                forests += check_forest(m, edges, rng)
    for m in range(6, 31):
        for _ in range(100):
            all_edges = list(combinations(range(m + 1), 2))
            rng.shuffle(all_edges)
            edges = []
            target = rng.randrange(m + 1)
            for e in all_edges:
                if len(edges) == target:
                    break
                if components(m + 1, edges + [e])[0]:
                    edges.append(e)
            forests += check_forest(m, edges, rng)
    print(f"{matrices} small-column matrices; {forests} unnamed-germ pair decodings passed")


if __name__ == "__main__":
    main()
