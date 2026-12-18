"""Verify the angular order of every actual port in the simultaneous comparisons."""

from collections import defaultdict
from itertools import combinations
from verify_phase_port_cyclic_repair import setup


def reverse(edge):
    i, c, sign, lane = edge
    return i, c, -sign, lane


def backwards(path):
    return [reverse(edge) for edge in reversed(path)]


def check(partners):
    k = len(partners)
    _, _, corner, _ = setup(partners)
    paths, circuits = [], []
    m = 6*k
    for i, j in enumerate(partners):
        d, b, c = 6*i, 6*j+2, 6*j+4
        paths.append([(d, 1, 1), (m+b, 1, 1), (2*m+c+1, 1, 1)])
        circuits.append([(d+1, 2, -1, 0), (3*m+c, 2, -1, 0),
                         (d+1, 1, -1, 0), (2*m+c+1, 0, -1, 0)])

    # Order packets by their first hub ends. Lane 1 points to the next
    # packet in this order, and lane 0 to the preceding packet.
    order = sorted(range(k), key=lambda i: corner[paths[i][0]])
    for i, j in zip(order, order[1:]):
        path = [(*edge, 1) for edge in paths[i]]
        following = [(*edge, 0) for edge in paths[j]]
        circuits.append(path + backwards(following))

    # Relative order within the old gap reverses under rt. The turnover
    # joins equal lane names at private vertices of a longitudinal path.
    turns = defaultdict(list)
    for path in circuits:
        for previous, current in zip(path[-1:]+path[:-1], path):
            ends = []
            for edge in (reverse(previous), current):
                old_corner, lane = edge[:3], edge[3]
                face, pos = corner[old_corner]
                ends.append((face, (pos, lane*edge[2])))
            (a, u), (b, v) = ends
            assert a == b
            turns[a].append(tuple(sorted((u, v))))
    for chords in turns.values():
        for (a, b), (c, d) in combinations(chords, 2):
            assert len({a,b,c,d}) == 4
            assert (a<c<b) == (a<d<b)
    assert 2*sum(map(len, circuits)) == 20*k-12


if __name__ == "__main__":
    for partners in ([0], [1, 0], [1, 2, 0], [3, 2, 0, 4, 1], [2, 1, 4, 0, 3]):
        check(partners)
    print("Verified simultaneous turns, reversed repeated ports, and exact dart cost.")
