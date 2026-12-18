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


if __name__ == '__main__':
    check([1, 0, 3, 2], '0', 0)
    check([0, 1, 2, 3], '0', 1)
    check([3, 2, 1, 0], 'Z_4', 1)
    check([0, 2, 1, 3], 'Z', 2)
    contours = check([6, 3, 4, 5, 2, 7, 0, 1], 'Z_2', 1)
    assert sorted(row[0] for row in contours) == [-1, 1]
    print('Five independent native/Gram comparisons, including opposite primitive contours.')
