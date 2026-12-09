"""Check the two-tetrahedron branched cover with knot group Z * C3."""
from itertools import permutations
from math import factorial

from face_pairing_census import canonical_link, count_cycles, link_perms, parity
from two_tet_check import dual, rational_rank, simplify


# Source tetrahedron and face, target tetrahedron, simplicial chart, sheet action.
ROWS = (
    (0, 0, 0, (1, 0, 2, 3), 'a'),
    (0, 2, 1, (3, 2, 0, 1), 'tree'),
    (0, 3, 1, (3, 2, 0, 1), 'x'),
    (1, 2, 1, (2, 0, 3, 1), 'z'),
)


def lift(x, z):
    """The row a has identity sheet action in the two-permutation model."""
    d = len(x)
    identity = tuple(range(d))
    table = [None] * (8 * d)
    actions = dict(a=identity, tree=identity, x=x, z=z)
    for t, f, other, p, row in ROWS:
        assert parity(p) == 1
        inverse = tuple(p.index(i) for i in range(4))
        for i, j in enumerate(actions[row]):
            src, dst = 2 * i + t, 2 * j + other
            start, end = 4 * src + f, 4 * dst + p[f]
            assert table[start] is None and table[end] is None
            table[start], table[end] = (dst, p), (src, inverse)
    assert all(entry is not None for entry in table)
    return table


def check_base():
    g = lift((0,), (0,))
    n, edge_words = dual(g)
    assert n == 3 and edge_words == [
        ((0, 0, 1), [-2]),
        ((0, 0, 2), [-1, 2, -3, -3, -1, -3, -2]),
        ((0, 2, 3), [1]),
    ]
    gens, rels = simplify([1, 2, 3], [w for _, w in edge_words[1:]])
    assert gens == [2, 3] and rels == [[-3, -3, -3]]
    b, t = link_perms(g)
    assert canonical_link(b, t) is not None  # a single global vertex
    assert count_cycles([b[t[i]] for i in range(len(t))]) - 12 + 8 == 2


def check_links(d):
    x = tuple(range(1, d)) + (0,)
    reference = None
    successes = 0
    for z in permutations(range(d)):
        if any(z[z[z[i]]] != i for i in range(d)):
            continue
        g = lift(x, z)
        b, t = link_perms(g)
        code = canonical_link(b, t)
        assert code is not None
        assert count_cycles([b[t[i]] for i in range(len(t))]) - 12 * d + 8 * d == 2
        if reference is None:
            reference = code
        assert code == reference
        r, edges = dual(g)
        fixed = sum(i == z[i] for i in range(d))
        k = (d - fixed) // 3
        matrix = [[w.count(i) - w.count(-i) for i in range(1, r + 1)] for _, w in edges]
        assert r - rational_rank(matrix, r) == 2 * k
        successes += 1
    expected = sum(factorial(d) // (factorial(d - 3*k) * 3**k * factorial(k))
                   for k in range(d//3 + 1))
    assert successes == expected
    print(f'd={d}: same oriented spherical link and predicted first Betti number '
          f'for all {successes} choices of z with z^3=1')


if __name__ == '__main__':
    check_base()
    print('Base has one spherical vertex link and marked complement group Z * C3.')
    for degree in range(1, 7):
        check_links(degree)
