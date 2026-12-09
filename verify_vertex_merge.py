"""Check a one-tetrahedron vertex merge on the branched-cover construction."""
from itertools import permutations
from math import factorial

from face_pairing_census import canonical_link, count_cycles, link_perms, parity
from recognize import recognize
from two_tet_check import dual, rational_rank
from verify_branched_base import lift, link_signatures


def inverse(p):
    return tuple(p.index(i) for i in range(4))


def insert_arch(gluing, t, face, x, y):
    """Join distinct global vertices at corners x and y of the given face."""
    z = next(v for v in range(4) if v not in (face, x, y))
    target, old = gluing[4*t + face]
    added = len(gluing) // 4
    left = [0] * 4
    left[face], left[z], left[x], left[y] = 0, 1, 2, 3
    if not parity(left):
        left[x], left[y] = left[y], left[x]
    left = tuple(left)
    back = inverse(left)
    right = tuple(old[back[i]] for i in (1, 0, 2, 3))
    fold = (0, 1, 3, 2)
    result = list(gluing) + [(t, back), (target, right), (added, fold), (added, fold)]
    result[4*t + face] = (added, left)
    result[4*target + old[face]] = (added, inverse(right))
    assert tuple(right[(1, 0, 2, 3)[left[i]]] for i in range(4)) == old
    return result


def betti(gluing):
    rank, words = dual(gluing)
    matrix = [[w.count(i) - w.count(-i) for i in range(1, rank+1)] for _, w in words]
    return rank - rational_rank(matrix, rank)


def verify():
    for d in range(1, 5):
        cycle = tuple(range(1, d)) + (0,)
        choices = 0
        for p in permutations(range(d)):
            if count_cycles(p) != 1:
                continue
            gluing, _ = lift(cycle, p)
            signatures, corners = link_signatures(gluing)
            assert len(signatures) == 2
            for f in range(4):
                for x, y in permutations([v for v in range(4) if v != f], 2):
                    if corners[x] == corners[y]:
                        continue
                    merged = insert_arch(gluing, 0, f, x, y)
                    report = recognize(merged)
                    assert report['components'] == 1 and report['is_closed_manifold']
                    assert report['link_euler'] == [2] and report['tetrahedra'] == 3*d + 1
                    assert betti(merged) == d - 1
                    choices += 1
        assert choices == 16 * factorial(d - 1)
        print(f"degree {d}, {choices} one-vertex transfers verified")


def verify_common_link():
    for d in range(1, 7):
        x = tuple(range(1, d)) + (0,)
        reference = None
        checked = 0
        for y in permutations(range(d)):
            if count_cycles(y) != 1:
                continue
            merged = insert_arch(lift(x, y)[0], 0, 0, 1, 2)
            code = canonical_link(*link_perms(merged))
            assert code is not None
            if reference is None:
                reference = code
            assert code == reference
            checked += 1
        assert checked == factorial(d - 1)
        print(f"degree {d}, common oriented link for {checked} meridian choices")


if __name__ == "__main__":
    verify()
    verify_common_link()
