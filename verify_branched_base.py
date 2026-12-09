"""Verify the three-tetrahedron certificate and connected lifts through degree four."""
from collections import Counter
from itertools import combinations, permutations
from math import comb, factorial

from face_pairing_census import count_cycles, link_perms, parity
from two_tet_check import dual, rational_rank

# Source tetrahedron, opposite vertex, target tetrahedron, vertex permutation.
ROWS = [(0, 0, 0, "1023"), (0, 2, 1, "1302"), (0, 3, 1, "0321"),
        (1, 2, 2, "3201"), (1, 3, 2, "3201"), (2, 2, 2, "0132")]


def lift(x, y):
    degree = len(x)
    gluing = [None] * (12 * degree)
    row_ids = [0] * len(gluing)
    identity = tuple(range(degree))
    for row, (a, face, b, chart) in enumerate(ROWS, 1):
        p = tuple(map(int, chart))
        assert parity(p)
        inverse = tuple(p.index(i) for i in range(4))
        action = x if row == 1 else y if row == 5 else identity
        for i, j in enumerate(action):
            source, target = 3 * i + a, 3 * j + b
            left, right = 4 * source + face, 4 * target + p[face]
            assert gluing[left] is None and gluing[right] is None
            gluing[left], gluing[right] = (target, p), (source, inverse)
            row_ids[left], row_ids[right] = row, -row
    return gluing, row_ids


def base_relators(gluing, row_ids):
    seen = set()
    words = {}
    for tet in range(3):
        for edge in combinations(range(4), 2):
            t, e = tet, edge
            face = next(i for i in range(4) if i not in e)
            word = []
            while (t, e) not in seen:
                seen.add((t, e))
                slot = 4 * t + face
                row = row_ids[slot]
                if abs(row) not in (2, 4):
                    word.append(row)
                t, p = gluing[slot]
                e = tuple(sorted(p[i] for i in e))
                face = next(i for i in range(4) if i not in e and i != p[face])
            if word:
                words[tet, edge] = word
    return words


def link_signatures(gluing):
    b, t = link_perms(gluing)
    unseen = set(range(len(b)))
    signatures = []
    corners = {}
    while unseen:
        seed = min(unseen)
        orbit = [seed]
        unseen.remove(seed)
        for i in orbit:
            for j in (b[i], t[i]):
                if j in unseen:
                    orbit.append(j)
                    unseen.remove(j)
        index = {j: k for k, j in enumerate(orbit)}
        cusps = count_cycles([index[b[t[j]]] for j in orbit])
        for j in orbit:
            corners[j // 3] = len(signatures)
        signatures.append((cusps, len(orbit) // 2, len(orbit) // 3))
    return signatures, tuple(corners[i] for i in range(len(corners)))


def transitive(x, y):
    reached, orbit = {0}, [0]
    for i in orbit:
        for j in (x[i], y[i]):
            if j not in reached:
                reached.add(j)
                orbit.append(j)
    return len(orbit) == len(x)


def verify():
    gluing, rows = lift((0,), (0,))
    assert link_signatures(gluing) == (
        [(6, 12, 8), (4, 6, 4)], (0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 0))
    assert base_relators(gluing, rows) == {
        (0, (0, 1)): [-6, -3], (0, (0, 2)): [-1, 3, 1, 5, -6, -5, -3],
        (0, (2, 3)): [1], (1, (0, 1)): [-5], (2, (0, 1)): [6]}
    print("Verified corner classes, both link spheres, and all five base edge words.")
    for d in range(1, 5):
        counts = Counter()
        perms = list(permutations(range(d)))
        for x in perms:
            for y in perms:
                if not transitive(x, y):
                    continue
                gluing, _ = lift(x, y)
                sigs, _ = link_signatures(gluing)
                vertices = count_cycles(x) + count_cycles(y)
                assert len(sigs) == vertices
                assert all(v - e + f == 2 for v, e, f in sigs)
                rank, edges = dual(gluing)
                relations = [[w.count(i) - w.count(-i) for i in range(1, rank + 1)]
                             for _, w in edges]
                h = d + 1 - vertices
                assert rank - rational_rank(relations, rank) == h
                counts[h] += 1
        rooted = {h: count // factorial(d - 1) for h, count in sorted(counts.items())}
        assert all(count % factorial(d - 1) == 0 for count in counts.values())
        assert rooted[0] == comb(2*d, d) // (d + 1)
        print(f"Degree {d}, rooted covers by free rank: {rooted}")


if __name__ == "__main__":
    verify()
