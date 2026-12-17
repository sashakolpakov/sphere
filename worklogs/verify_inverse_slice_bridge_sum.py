"""Check the bridge term independently with open and closed permutation tables."""

from collections import Counter
from itertools import product
from math import gcd

from count_inverse_slice_face_pairs import classify, partial_pairings, tree_labels
from verify_inverse_slice_core_states import face_frame


def open_sectors(faces, turns):
    totals = Counter()
    ports = set(faces[0])
    for connector, edge, pairs in partial_pairings(faces[1:], 1):
        neighbours = [[] for _ in connector]
        for a, b, weight in [(*turn, 0) for turn in turns] + [
            (a, b, edge[a]) for a, b in enumerate(connector) if a < b and a not in ports
        ]:
            neighbours[a].append((b, weight))
            neighbours[b].append((a, -weight))
        visited = set()
        circuits = []
        path = None
        for start in sorted(range(12), key=lambda i: len(neighbours[i])):
            if start in visited:
                continue
            pos, previous, exponent = start, None, 0
            while pos not in visited:
                visited.add(pos)
                exits = neighbours[pos].copy()
                if previous is not None:
                    exits.remove(previous)
                if not exits:
                    break
                dest, weight = exits[0]
                previous = (pos, -weight)
                pos = dest
                exponent += weight
            if pos == start and len(neighbours[start]) == 2:
                circuits.append(exponent)
            elif start in ports and pos in ports and pos != start:
                assert path is None
                path = abs(exponent)
        period = gcd(*circuits)
        assert period <= 1
        free = bool(pairs and period == 0)
        totals[len(pairs), free, path] += 1
    return totals


def predict(sectors):
    counts = Counter()
    for left, right in product(sectors, repeat=2):
        r, free, a = left
        s, other_free, b = right
        if not free and not other_free:
            phases = 3
        elif free and not other_free:
            phases = int(a == 1 and b is not None)
        elif other_free and not free:
            phases = int(b == 1 and a is not None)
        else:
            phases = 0
        counts[r + s] += 16 * phases * sectors[left] * sectors[right]
    return counts


def closed_inventory(faces, turns):
    u = list(range(24))
    v = list(range(24))
    triples = []
    for k in (0, 12):
        for a, b in turns:
            u[k+a], u[k+b] = k+b, k+a
        for face in faces:
            triples.append(tuple(k+a for a in face))
            for a, b in zip(face, (*face[1:], face[0])):
                v[k+a] = k+b
    counts = Counter()
    for x, edge, pairs in partial_pairings(triples, 2):
        if sum(a != b for a, b in pairs) != 1:
            continue
        labels, rank = tree_labels(2, pairs)
        if classify(rank, labels, edge, tuple(u), tuple(v), tuple(x)):
            counts[rank] += 1
    return counts


if __name__ == "__main__":
    faces, turns = face_frame()
    sectors = open_sectors(faces, turns)
    assert sum(sectors.values()) == 54
    expected = Counter({0: 34992, 1: 25632, 2: 5616})
    assert predict(sectors) == closed_inventory(faces, turns) == expected
    print("By rank:", sorted(expected.items()))
    print("Named:", sum(expected.values()), "weighted:", sum(expected.values()) // 12)
