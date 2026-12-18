"""Compare the quaternion, six-return and square presentations on two-grade actions."""

from regina import engine as regina
from verify_tetrahedral_face_pairs_in_two_planar_maps import after, components, inverse
from verify_three_independent_packet_offsets import verify as quaternion_words
from verify_two_block_cubic_six_words import filled_group


def orbit_indices(*rows):
    return {site: min(part) for part in components(*rows) for site in part}


def square_group(x, r, y, s):
    n = len(x)
    black, white = orbit_indices(x, r), orbit_indices(y, s)
    parent = list(range(2*n))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    rank = 0
    edges = []
    for i in range(n):
        a, b = root(black[i]), root(n + white[i])
        if a == b:
            rank += 1
            edges.append(rank)
        else:
            parent[a] = b
            edges.append(0)
    group = regina.GroupPresentation(rank)
    xi, yi = inverse(x), inverse(y)
    for i in range(n):
        j = yi[i]
        assert s[xi[i]] == r[j]
        relation = regina.GroupExpression()
        for edge in (edges[i], -edges[j], edges[r[j]], -edges[xi[i]]):
            if edge:
                relation.addTermLast(abs(edge) - 1, 1 if edge > 0 else -1)
        group.addRelation(relation)
    return group


def doubled(a, b, flips=False):
    n = len(a)
    return [n * flips + j for j in a] + [n * (not flips) + j for j in b]


def check(x, r, y, abelian):
    n = len(x)
    unit = list(range(n))
    z = after(x, r)
    s = after(r, after(inverse(y), x))
    assert len(components(x, r, y, s)) == 1
    grade = dict(u=doubled(x, r), v=doubled(z, unit),
                 w=doubled(y, after(inverse(y), z)), t=doubled(unit, unit, True))
    # filled_group reads in path order, so reverse each displayed product.
    native = ('u', 't', 'ut', 'wtV', 'v', 'vwtV', 'tVu', 'w',
              'tVuw', 'Twtt', 'Vuwt', 'wtVu')
    original = filled_group(grade, [word[::-1] for word in native])
    reduced = filled_group(dict(x=x, y=y, z=z), ('x', 'y', 'z', 'zX', 'zY', 'YzXyx'))
    square = square_group(x, r, y, s)
    for group in (original, reduced, square):
        assert str(group.abelianisation()) == abelian, group.abelianisation()
        group.simplify()
        if abelian == '0':
            assert group.countGenerators() == 0


if __name__ == '__main__':
    quaternion_words()
    for n in (2, 3, 5):
        cycle = [(i+1) % n for i in range(n)]
        check(cycle, list(range(n)), cycle, '0')
        check(cycle, inverse(cycle), cycle, f'Z_{n}')
    for y in ([1, 0, 2], [2, 1, 0]):
        check([1, 0, 2], [2, 1, 0], y, '0')
    print('Eight comparisons passed for the native, six-return and square presentations.')
