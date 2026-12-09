"""Check the free meridian base and its one-vertex nonorientable branched covers."""
from itertools import permutations

from recognize import recognize
from two_tet_check import dual, simplify, tetrahedron_orientations


# Face slot i is paired to the listed target tetrahedron, using its corner permutation.
BASE = (
    (1, (0, 1, 2, 3)), (2, (0, 1, 2, 3)), (1, (2, 0, 3, 1)), (2, (1, 3, 0, 2)),
    (0, (0, 1, 2, 3)), (1, (0, 2, 1, 3)), (1, (0, 2, 1, 3)), (0, (1, 3, 0, 2)),
    (2, (3, 1, 2, 0)), (0, (0, 1, 2, 3)), (0, (2, 0, 3, 1)), (2, (3, 1, 2, 0)),
)

# In the dual spanning-tree coordinates of two_tet_check.dual, a,b are the
# two surviving free generators. Omitted face rows act trivially on sheets.
A_SIGN = (0, 0, 1, 0, 0, 0, 0, -1, 0, 0, 0, 0)
B_SIGN = (0, 0, 0, 1, 0, 0, 0, 0, 0, 0, -1, 0)


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def lift(a):
    d = len(a)
    identity = tuple(range(d))
    meridian = tuple(range(1, d)) + (0,)
    ai, mi = inverse(a), inverse(meridian)
    # Reading b^{-1} a^{-1} from left to right must give the chosen meridian.
    b = tuple(mi[ai[i]] for i in range(d))
    bi = inverse(b)
    assert tuple(ai[bi[i]] for i in range(d)) == meridian
    table = []
    for i in range(d):
        for f, (tet, perm) in enumerate(BASE):
            actions = {1: a, -1: ai, 0: identity}
            q = actions[A_SIGN[f]]
            if B_SIGN[f]:
                q = b if B_SIGN[f] > 0 else bi
            table.append((3*q[i]+tet, perm))
    return table


if __name__ == '__main__':
    assert recognize(BASE)['link_euler'] == [2] and not tetrahedron_orientations(BASE)
    rank, edges = dual(BASE)
    assert rank == 4 and edges == [
        ((0, 0, 1), [1, 3, -1, -3, 4, 2, -4, -2]),
        ((0, 0, 3), [-2, -1]), ((1, 0, 3), [3]), ((2, 1, 2), [4])]
    assert simplify([1, 2, 3, 4], [w for i, (_, w) in enumerate(edges) if i != 1]) == ([1, 2], [])
    for d in range(1, 7):
        count = 0
        for a in permutations(range(d)):
            table = lift(a)
            report = recognize(table)
            assert report['is_closed_manifold'] and report['link_euler'] == [2]
            assert not tetrahedron_orientations(table)
            rank, words = dual(table)
            gens, rels = simplify(list(range(1, rank+1)), [w for _, w in words])
            assert not rels and len(gens) == d
            count += 1
        print(d, count)
