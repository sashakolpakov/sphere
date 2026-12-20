"""Check signed responses, the determinant formula and two families with p<q."""

from fractions import Fraction as Fr
from itertools import combinations
from math import prod
from random import Random

from verify_alternating_register_layers import cycles, reduce_word
from verify_two_cubic_banks import det
from verify_two_square_powers import check_lift, doubled_cycles, power, prefix
from verify_uniform_eight_cycle import inv, mul, perm


def inverse(matrix):
    n = len(matrix)
    rows = [
        list(map(Fr, row)) + [Fr(i == j) for j in range(n)]
        for i, row in enumerate(matrix)
    ]
    for j in range(n):
        k = next(k for k in range(j, n) if rows[k][j])
        rows[j], rows[k] = rows[k], rows[j]
        t = rows[j][j]
        rows[j] = [x / t for x in rows[j]]
        for i in range(n):
            if i != j and (t := rows[i][j]):
                rows[i] = [x - t * y for x, y in zip(rows[i], rows[j], strict=True)]
    return [row[n:] for row in rows]


def orbit_types(r, v):
    paired, preserved = [], []
    for row in cycles(r):
        if v[row[0]] in row:
            preserved.append(row)
        elif min(row) < min(v[i] for i in row):
            paired.append(row)
    return paired, preserved


def response(r, v, y, exponent):
    assert mul(r, v) == mul(v, r)
    assert mul(v, y, v) == inv(y) and power(y, exponent) == perm(len(v))
    selected, preserved = orbit_types(r, v)
    cols, none = orbit_types(y, v)
    assert not none and exponent % 2
    p, a, q = len(selected), len(preserved), len(cols)
    levels = [exponent // len(col) for col in cols]
    slots = [i for i, j in enumerate(v) if i < j]
    assert len(slots) * 2 == len(v) and inv(v) == v
    e = [[int(i in col) - int(v[i] in col) for col in cols] for i in slots]
    incidence = [
        [sum(int(i in col) - int(v[i] in col) for i in row) for col in cols]
        for row in selected
    ]
    gram = [
        [
            sum(u * w * t for u, w, t in zip(row, other, levels, strict=True))
            for row in incidence
        ]
        for other in incidence
    ]
    matrix = [
        [int(i == j) - int(r[i] == j) + int(r[i] == v[j]) for j in slots]
        + [-b for b in row]
        for i, row in zip(slots, e, strict=True)
    ] + [
        [levels[i] * row[i] for row in e]
        + [-(exponent + 1) // 2 * (i == j) for j in range(q)]
        for i in range(q)
    ]
    delta = det(matrix)
    bound = (2**a) * det(gram)
    if not delta:
        assert not bound
        return (p, a, q), delta
    o = [
        [x + (i == j) for j, x in enumerate(row[-q:])]
        for i, row in enumerate(inverse(matrix)[-q:])
    ]
    for i in range(q):
        for j in range(q):
            assert sum(
                row[i] * row[j] / t for row, t in zip(o, levels, strict=True)
            ) == Fr(i == j, levels[i])
        for row in incidence:
            assert (
                sum(row[k] * levels[k] * o[i][k] for k in range(q))
                == levels[i] * row[i]
            )
    # All principal minors of I-O are nonnegative by the diagonal isometry.
    leading = sum(
        det([[int(i == j) - o[i][j] for j in subset] for i in subset])
        for subset in combinations(range(q), q - p)
    )
    assert delta * leading == bound and 0 < leading <= 2 ** (q - p)
    if delta == 1:
        assert all(x in (-1, 0, 1) for row in o for x in row)
        image = [next(i for i in range(q) if o[i][j]) for j in range(q)]
        assert sorted(image) == list(range(q))
        zeros = 0
        positive = []
        ext = incidence + [
            [len(set(row).intersection(col)) for col in cols] for row in preserved
        ]
        groups = cycles(image)
        for group in groups:
            j = group[0]
            assert all(levels[i] == levels[j] for i in group)
            assert all((row[j] - row[i]) % 2 == 0 for row in ext for i in group)
            if prod(o[image[i]][i] for i in group) < 0:
                zeros += 1
                assert all(row[i] == 0 for row in incidence for i in group)
            else:
                positive.append(j)
                assert levels[j] == 1
                for i in group:
                    assert any(
                        all(row[i] == sign * row[j] for row in incidence)
                        for sign in [-1, 1]
                    )
        assert len(positive) == p and zeros == a
        assert det([[row[i] for i in positive] for row in incidence]) == 1
        assert det([[row[g[0]] for g in groups] for row in ext]) % 2 == 1
    return (p, a, q), delta


def examples(exponent, paired):
    b = exponent
    m = b * (4 if paired else 2)
    if paired:
        r = perm(m, list(range(2 * b)), list(range(2 * b, 4 * b)))
        v = tuple((i + 2 * b) % m for i in range(m))
        rows = [[start + j + 2 * b * (j % 2) for j in range(b)] for start in (0, b)]
        y = perm(m, *rows, *[[v[i] for i in reversed(row)] for row in rows])
        d = mul(y, v)
        order = [
            0,
            *range(3 * b, 4 * b),
            *range(b + 1, 2 * b),
            *range(1, b + 1),
            *range(2 * b, 3 * b),
        ]
        names = [i + 1 for i in range(2 * b)]
        values = names + [-x for x in names]
    else:
        r = perm(m, list(range(m)))
        v = power(r, b)
        d = tuple(i ^ 1 for i in range(m))
        y = mul(d, v)
        order = list(range(m))
        values = [i + 1 if i % 2 else -v[i] - 1 for i in range(m)]
    p = mul(r, d)
    c = perm(m, order)
    assert prefix(p, c) and prefix(d, c)
    assert response(r, v, y, b) == ((int(paired), int(not paired), 1 + int(paired)), 1)
    if b == 7:
        assert check_lift(d, p, c, power(y, 2), incidence=True) == 1

    # The two unreduced sides of w_{Yi} = v_i^-1 w_i v_i.
    def conjugation(i, x):
        return [x[y[i]], -x[r[y[i]]]], [-x[r[i]], x[i]]

    if paired:
        for row in rows:
            for i in row[:-1]:
                left, right = conjugation(i, values)
                assert left[0] == right[0] and left[1] == values[r[r[i]]]
                assert right[1] == values[i]
        values = [(1 + i % 2) * (1 if i < 2 * b else -1) for i in range(m)]
        assert conjugation(rows[0][-1], values) == ([1, -2], [-2, 1])
    else:
        for i in range(0, m, 2):
            left, right = conjugation(i, values)
            assert left[1] == right[1] == values[i]
            assert left[0] == -values[(i - 1) % m] and right[0] == -values[r[i]]
        values = [1 if i % 2 else -1 for i in range(m)]
        rows = [[power(y, j)[1] for j in range(b)]]
    for row in rows:
        i = row[0]
        w = [values[i], -values[r[i]]]
        rel = [values[j] for j in row] + [-w[1], -w[0]] * ((b + 1) // 2)
        if paired:
            assert [rel.count(i) - rel.count(-i) for i in (1, 2)] == [
                int(k != values[row[0]]) for k in (1, 2)
            ]
        else:
            assert reduce_word(rel) == [-1]


def main():
    rng = Random(451)
    for exponent in (3, 5, 7, 9):
        for paired in (False, True):
            examples(exponent, paired)
    two = perm(2, (0, 1))
    assert response(two, two, perm(2), 7) == ((0, 1, 1), 1)
    values = []
    for exponent, lengths in [(7, [7, 7]), (7, [7, 1, 1]), (9, [1, 3, 3, 9])]:
        d, y, v, _ = doubled_cycles(lengths)
        for k in range(12):
            slots = list(range(0, len(v), 2))
            rng.shuffle(slots)
            rows = []
            for j in range(1 + k % 5):
                take = [i if rng.randrange(2) else v[i] for i in slots[j :: 1 + k % 5]]
                mate = [v[i] for i in take]
                rows.extend([take, mate] if rng.randrange(2) else [take + mate])
            r = perm(len(v), *rows)
            _, delta = response(r, v, y, exponent)
            values.append(delta)
            if exponent == 7:
                c = perm(len(v), list(range(len(v))))
                assert check_lift(d, mul(r, d), c, power(y, 2), incidence=True) == delta
    assert 0 in values and any(v > 1 for v in values)
    print("Two nonabelian deductions for each of r=3,5,7,9 and the singleton checked")
    print(
        "Mixed blocks",
        len(values),
        "singular",
        values.count(0),
        "distinct orders",
        len(set(values)),
    )


if __name__ == "__main__":
    main()
