"""Signed common rooted forests compared with the filled square presentation."""

from itertools import combinations
from math import prod

from regina import engine as regina
from verify_rectangle_return_group import square_group
from verify_two_cyclic_return_splittings import after, components, defect, inverse, seam


def minor(matrix, sites):
    if not sites:
        return 1
    block = regina.MatrixInt(len(sites), len(sites))
    for i, site in enumerate(sites):
        for j, value in enumerate(matrix[site]):
            block.set(i, j, value)
    return int(str(block.det()))


def counts(x, r, y):
    d = len(x)
    s = after(r, after(inverse(y), x))
    u = after(x, after(s, inverse(x)))
    v = after(inverse(y), after(x, y))
    assert len(components(x, r, s, y)) == 1
    assert all(defect(a, b) == 0 for a, b in ((x, r), (u, y), (s, y), (r, v)))
    p_label, p_cotree = seam(x, r, u, y)
    q_label, q_cotree = seam(s, y, r, v)
    rank = len(p_cotree)
    assert rank == len(q_cotree)
    b_label = [q_label[s[i]] for i in range(d)]
    ri, si = inverse(r), inverse(s)
    matrix_r = [[int(p_label[ri[i]] == j) - int(p_label[i] == j)
                 for j in range(1, rank+1)] for i in range(d)]
    matrix_s = [[int(b_label[i] == j) - int(b_label[si[i]] == j)
                 for j in range(1, rank+1)] for i in range(d)]
    signs = [minor(matrix_r, sites)*minor(matrix_s, sites)
             for sites in combinations(range(d), rank)]
    assert set(signs) <= {-1, 0, 1}
    return s, rank, signs.count(1), signs.count(-1)


def check(x, r, y, forests):
    s, rank, plus, minus = counts(x, r, y)
    assert forests == plus + minus
    group = square_group(x, r, y, s)
    abelian = group.abelianisation()
    order = 0 if abelian.rank() else prod(
        int(str(abelian.invariantFactor(i))) for i in range(abelian.countInvariantFactors()))
    assert order == abs(plus - minus)
    if forests == 1:
        group.simplify()
        assert group.countGenerators() == 0
    return rank, plus, minus


if __name__ == '__main__':
    assert check([2, 0, 3, 1], [3, 1, 0, 2], [0, 2, 3, 1], 1)[0] == 2
    check([3, 2, 0, 1], [2, 1, 0, 3], [3, 2, 0, 1], 2)
    check([3, 2, 1, 0], [3, 2, 0, 1], [2, 3, 0, 1], 2)
    check([1, 4, 0, 3, 2], [2, 0, 3, 1, 4], [4, 3, 1, 2, 0], 3)
    print('Checked a rank-two unique forest and three signed forest controls.')
