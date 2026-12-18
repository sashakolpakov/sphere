"""Compare quartet Gram matrices with the independent native square presentation."""

from regina import engine as regina
from verify_rectangle_return_group import square_group
from verify_two_cyclic_return_splittings import after, components, defect, inverse, seam


def check(p, expected, rank):
    n = len(p)
    r = [i ^ 1 for i in range(n)]
    s = [i ^ 2 for i in range(n)]
    x, y = after(p, r), after(p, s)
    assert len(components(x, r, y, s)) == 1
    assert defect(x, r) == defect(y, s) == 0
    u = after(x, after(s, inverse(x)))
    edge, cotree = seam(x, r, u, y)
    assert len(cotree) == rank
    matrix = []
    for a in range(0, n, 4):
        row = [0]*rank
        for i, sign in ((a, -1), (r[a], 1), (r[s[a]], -1), (s[a], 1)):
            if edge[i]:
                row[edge[i]-1] += sign
        matrix.append(row)
    gram = regina.GroupPresentation(rank)
    for i in range(rank):
        relation = regina.GroupExpression()
        for j in range(rank):
            coefficient = sum(row[i]*row[j] for row in matrix)
            if coefficient:
                relation.addTermLast(j, coefficient)
        gram.addRelation(relation)
    native = square_group(x, r, y, s)
    assert str(native.abelianisation()) == expected
    assert gram.abelianisation() == native.abelianisation()
    return matrix


def dihedral(k, expected_order):
    r = [k*(1-b) + (-j) % k for b in (0, 1) for j in range(k)]
    s = [k*(1-b) + (1-j) % k for b in (0, 1) for j in range(k)]
    turn = after(r, s)
    p = after(turn, turn)
    b = after(p, p)
    assert {frozenset(c) for c in components(p)} == {frozenset(c) for c in components(b)}
    x, y = after(p, r), after(p, after(r, after(s, r)))
    assert defect(x, r) == defect(y, s) == 0
    native = square_group(x, r, y, s)
    assert str(native.abelianisation()) == f'Z_{expected_order}'
    _, cotree = seam(x, r, after(x, after(s, inverse(x))), y)
    assert len(cotree) == 1


if __name__ == '__main__':
    check([1, 0, 3, 2], '0', 0)
    check([0, 1, 2, 3], '0', 1)
    check([3, 2, 1, 0], 'Z_4', 1)
    check([0, 2, 1, 3], 'Z', 2)
    contours = check([6, 3, 4, 5, 2, 7, 0, 1], 'Z_2', 1)
    assert sorted(row[0] for row in contours) == [-1, 1]
    for m in (3, 5):
        dihedral(m, 2*m)
        dihedral(2*m, m)
    print('Five Klein comparisons and four native checks of both nontrivial dihedral weights.')
