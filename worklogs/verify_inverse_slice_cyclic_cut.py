"""Close a six-terminal partial matching around a cycle and compute the winding quotient."""

from collections import Counter
from math import gcd


def matchings(free, state):
    if not free:
        yield tuple(state)
        return
    first, *rest = free
    yield from matchings(rest, state)
    for other in rest:
        state[first], state[other] = other, first
        yield from matchings([v for v in rest if v != other], state)
        state[first] = state[other] = -1


def period(state, phase):
    # With the seam open, left-to-right passage along an internal path has
    # weight zero. Only the seam, oriented from right to left, has weight one.
    seam = [3 + (phase - i) % 3 for i in range(3)] + [(phase - i) % 3 for i in range(3)]
    unseen = set(range(6))
    winds = []
    while unseen:
        start = min(unseen, key=lambda x: state[x] != -1)
        i = start
        weight = 0
        by_seam = state[i] == -1
        while i in unseen:
            unseen.remove(i)
            if by_seam:
                weight += 1 if i >= 3 else -1
                i = seam[i]
            else:
                i = state[i]
                if i == -1:
                    break
            by_seam = not by_seam
        if i == start and state[start] != -1:
            winds.append(abs(weight))
    assert sum(winds) <= 3
    result = gcd(*winds)
    assert (result == 1) == (1 in winds)
    return result


def verify_windings():
    states = list(matchings(list(range(6)), [-1] * 6))
    assert len(states) == 76
    census = Counter()
    for state in states:
        through = sum(j >= 3 for j in state[:3])
        for phase in range(3):
            census[through, period(state, phase)] += 1
    table = [[census[through, i] for i in range(4)] for through in range(4)]
    assert table == [[48, 0, 0, 0], [54, 54, 0, 0], [18, 27, 9, 0], [0, 12, 0, 6]]
    for through, row in enumerate(table):
        print(through, row)


def two_tetrahedra():
    from itertools import permutations, product
    from math import comb

    from count_inverse_slice_face_pairs import classify, partial_pairings
    from verify_inverse_slice_core_states import face_frame

    faces, turns = face_frame()
    u = list(range(24))
    v = u.copy()
    for offset in (0, 12):
        for i, j in turns:
            u[offset + i], u[offset + j] = offset + j, offset + i
        for face in faces:
            for i, j in zip(face, face[1:] + face[:1]):
                v[offset + i] = offset + j
    counts = []
    for cut in (2, 3, 4):
        sides = [(tuple(x), tuple(e), len(p)) for x, e, p in partial_pairings(faces[cut:], 1)]
        successful = Counter()
        cyclic_quotient = Counter()
        for left, right in product(sides, repeat=2):
            x = list(left[0]) + [12 + i for i in right[0]]
            edge = []
            for sector, offset in ((left, cut), (right, cut + left[2])):
                for value in sector[1]:
                    sign = (value > 0) - (value < 0)
                    edge.append(sign * (offset + abs(value)))
            labels = [0, 0] + list(range(1, cut + left[2] + right[2]))
            rank = len(labels) - 2
            for order in permutations(range(cut)):
                for phases in product(range(3), repeat=cut):
                    for j, (target, phase) in enumerate(zip(order, phases)):
                        for pos, a in enumerate(faces[j]):
                            b = 12 + faces[target][(phase - pos) % 3]
                            x[a], x[b] = b, a
                            edge[a], edge[b] = j + 1, -(j + 1)
                    if classify(rank, labels, edge, u, v, x):
                        successful[rank] += 1
                    if cut == 2:
                        projected = [0, 0, 1] + [0] * (len(labels) - 3)
                        if classify(1, projected, edge, u, v, x):
                            cyclic_quotient[rank] += 1
        if cut == 2:
            assert successful == {1: 486, 2: 148, 3: 26}
            assert cyclic_quotient == {1: 486, 2: 468, 3: 114}
        numerator = sum(successful.values()) * comb(4, cut) ** 2
        assert numerator % 12 == 0
        counts.append(numerator // 12)
    assert counts == [1980, 180, 1]
    print('Two tetrahedra, by cut size 2, 3, 4:', counts)


if __name__ == '__main__':
    verify_windings()
    two_tetrahedra()
