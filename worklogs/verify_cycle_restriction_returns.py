"""Compare the cycle criterion with the original nine Schreier relation families."""

from itertools import combinations
from fractions import Fraction


def permutation(cycles, degree):
    images = list(range(degree))
    for cycle in cycles:
        for i, j in zip(cycle, cycle[1:] + cycle[:1]):
            images[i] = j
    return tuple(images)


def cycles(p):
    seen = set()
    result = []
    for i in range(len(p)):
        if i in seen:
            continue
        orbit = []
        while i not in seen:
            orbit.append(i)
            seen.add(i)
            i = p[i]
        result.append(orbit)
    return result


def matrix_rank(rows):
    pivots = {}
    for row in rows:
        row = list(map(Fraction, row))
        for k in range(len(row)):
            if not row[k]:
                continue
            if k not in pivots:
                leading = row[k]
                pivots[k] = [a / leading for a in row]
                break
            leading = row[k]
            row = [a - leading*b for a, b in zip(row, pivots[k])]
    return len(pivots)


def raw_betti(rows):
    degree = len(rows[0])
    inverses = [tuple(p.index(i) for i in range(degree)) for p in rows]
    relations = []
    for a, b in combinations(range(5), 2):
        if (a, b) == (3, 4):
            continue
        step = [inverses[b][j] for j in rows[a]]
        for orbit in cycles(step):
            row = [0] * (4*degree)
            for i in orbit:
                if a:
                    row[(a-1)*degree+i] += 1
                row[(b-1)*degree+step[i]] -= 1
            relations.append(row)
    return 3*degree + 1 - matrix_rank(relations)


def check_case(degree, p_cycles, mask_i, mask_j, expected):
    def restricted(mask):
        return permutation([c for k, c in enumerate(p_cycles) if k in mask], degree)

    def defect(p):
        ps = tuple((j+1) % degree for j in p)
        return degree+1-len(cycles(p))-len(cycles(ps))

    p = permutation(p_cycles, degree)
    left, right = restricted(mask_i), restricted(mask_j)
    result = defect(left) == defect(right) == 0 and defect(restricted(mask_i | mask_j)) == defect(p)
    assert result == expected, (degree, p_cycles, mask_i, mask_j)
    back = tuple((i-1) % degree for i in range(degree))
    assert (raw_betti([tuple(range(degree)), back, p, left, right]) == 0) == result


if __name__ == "__main__":
    check_case(1, [], set(), set(), True)
    check_case(6, [(0, 3), (1, 4)], {0}, {1}, True)
    check_case(6, [(0, 3), (1, 4)], {0, 1}, {1}, False)
    check_case(6, [(0, 3), (1, 4)], {0}, set(), False)
    check_case(8, [(0, 4), (2, 6), (1, 3)], {0, 2}, {1}, True)
    check_case(8, [(0, 5, 2), (1, 6, 3)], {0}, {1}, True)
    check_case(8, [(0, 5, 2), (1, 6, 3)], {0, 1}, {0}, False)
    check_case(9, [(0, 4), (1, 5), (6, 8, 7)], {0, 2}, {1, 2}, True)
    print("Nine original return families agree on crossing, overlapping and long-cycle tests.")
