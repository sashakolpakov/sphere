"""Read the signed matrices on the 18-state quotient graph of the amalgam."""

from itertools import product
from math import gcd

from verify_cubic_two_full_returns import J, W, Z, n, p
from verify_original_index_mixed_direction import determinant
from verify_three_phase_planar_interpolations import cycles, orbits


def return_words():
    block = {i: n + k for k, orb in enumerate(orbits([Z, J])) for i in orb}
    labels = {}
    comp = list(range(2 * n))
    count = 0
    for i in range(6 * n):
        if i > J[i]:
            continue
        a, b = i // 6, block[i]
        assert block[J[i]] == b
        if comp[a] == comp[b]:
            count += 1
            labels[i] = labels[J[i]] = count
        else:
            comp = [comp[a] if v == comp[b] else v for v in comp]
            labels[i] = labels[J[i]] = 0
    assert count == n + 1 and len(set(comp)) == 1
    rows = {
        r[0]: [x for k in r for x in (labels[k], -labels[W[k]]) if x] for r in cycles(p)
    }
    assert all(sum(row.count(i) for row in rows.values()) == 2 for i in range(1, n + 2))
    assert all(
        sum(row.count(-i) for row in rows.values()) == 2 for i in range(1, n + 2)
    )
    return rows


def signed(rows):
    ordinary = [
        [word.count(i) - word.count(-i) for i in range(1, n + 2)]
        for k, word in rows.items()
        if k != 91
    ]
    det = determinant(ordinary)
    assert abs(det) == 1
    rhs = [int(k == 2) for k in rows if k != 91]
    signs = [
        (-1)
        ** (
            determinant(
                [
                    row[:j] + [b] + row[j + 1 :]
                    for row, b in zip(ordinary, rhs, strict=True)
                ]
            )
            % 2
        )
        for j in range(n + 1)
    ]
    result = {}
    for k, word in rows.items():
        eps = 1
        row = [0] * (n + 1)
        for x in word:
            j = abs(x) - 1
            row[j] += eps if x > 0 else -eps * signs[j]
            eps *= signs[j]
        assert (eps == -1) == (k in (2, 91))
        if k != 91:
            result[k] = row
    mat = list(result.values())
    assert abs(determinant(mat)) == 165
    for col in zip(*mat, strict=True):
        assert sum(map(abs, col)) <= 4 and sum(x * x for x in col) <= 10
    return result


def affine_periods():
    for m in (4, 8, 9, 16, 25, 27, 32, 49, 81):
        for a, b in product(range(m), repeat=2):
            if gcd(a, m) > 1:
                continue
            perm = [(a * x + b) % m for x in range(m)]
            c = cycles(perm)
            if m % 2 == 0 and b % 2:
                assert len({len(r) for r in c}) == 1
                if len(c) == m // 2:
                    assert a == m - 1
            if m % 2 == 1:
                l = next(d for d in range(3, m + 1) if m % d == 0)
                if a % l == 1 and b % l:
                    assert len(c) == 1
                if a % l == l - 1:
                    assert len(c) <= (m + 1) // 2
                    if len(c) == (m + 1) // 2:
                        assert a == m - 1


def target_order(rows, name):
    mat = list(rows.values())
    skip = list(rows).index(name)
    cofactors = [
        determinant([row[:j] + row[j + 1 :] for i, row in enumerate(mat) if i != skip])
        for j in range(n + 1)
    ]
    return 165 // gcd(165, *cofactors)


if __name__ == "__main__":
    rows = signed(return_words())
    assert target_order(rows, 0) == 165
    assert target_order(rows, 21) == 5
    affine_periods()
    print(
        "Signed determinant 165, all chord bounds and prime-power lift checks passed."
    )
