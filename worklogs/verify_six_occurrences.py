#!/usr/bin/env python3
"""Check cotree recovery, the integral pivot and the braid-graph parameters."""

from collections import Counter

from verify_original_index_mixed_direction import determinant
from verify_three_phase_planar_interpolations import (
    cycles,
    freely,
    inverse,
    orbits,
    product,
)


def index(parts):
    return {i: j for j, part in enumerate(parts) for i in part}


def cotree(a, b, order):
    ca, cb = cycles(a), cycles(b)
    white, black = index(ca), index(cb)
    components = list(range(len(ca) + len(cb)))
    letters = {}
    for i in order:
        u, v = components[white[i]], components[len(ca) + black[i]]
        if u == v:
            letters[i] = len(letters) + 1
        else:
            components = [u if c == v else c for c in components]
    assert len(set(components)) == 1
    return letters


def projection(faces, moves, letters):
    words = []
    for face in faces:
        i = face[0]
        row = []
        for start in face:
            assert i == start
            for phase, move in enumerate(moves):
                i = move[i]
                if i in letters:
                    row.append((letters[i] if phase % 2 else -letters[i], phase))
        words.append(row)
    return words


def check_recovery(moves, letters, words):
    # Trace between buds using only tree edges. A phase specifies which
    # end of an opened edge we start at and the direction of the next turn.
    tree = {}
    for i, letter in letters.items():
        for h in range(6):
            sheet = i
            phase = h
            while True:
                phase = (phase + 1) % 6
                sheet = moves[phase][sheet]
                if sheet in letters:
                    break
            tree[letter if h % 2 else -letter, h] = (
                -letters[sheet] if phase % 2 else letters[sheet],
                phase,
            )

    # Forget the letter names, then recover the registration from one bud.
    k = len(letters)
    rename = {n: (1 if n > 0 else -1) * (k + 1 - abs(n)) for n in range(-k, k + 1) if n}
    abstract = {}
    for row in words:
        assert row
        for prev, following in zip(row, row[1:] + row[:1]):
            n, phase = prev
            m, next_phase = following
            abstract[rename[n], phase] = (-rename[m], next_phase)
    assert len(tree) == len(abstract) == 6 * k
    matched = {1: k}
    todo = [1]
    while todo:
        n = todo.pop()
        for phase in range(6):
            if (n, phase) not in abstract:
                continue
            m, end = abstract[n, phase]
            image, actual_end = tree[matched[n], phase]
            assert end == actual_end
            if m not in matched:
                matched[m] = image
                todo.append(m)
            assert matched[m] == image
    assert len(matched) == 2 * k
    assert all(matched[rename[n]] == n for n in rename)


def pivot_exists(raw):
    for row in raw:
        row = freely(row)
        while len(row) > 1 and row[0] == -row[-1]:
            row = row[1:-1]
        if 1 in Counter(map(abs, row)).values():
            return True
    return False


def binary_rank(rows):
    pivots = {}
    for row in rows:
        x = sum((v % 2) << i for i, v in enumerate(row))
        while x and x.bit_length() in pivots:
            x ^= pivots[x.bit_length()]
        if x:
            pivots[x.bit_length()] = x
    return len(pivots)


def braid_parameters(a, b, w, k, s):
    q = len(a)
    y, x = product(a, inverse(b)), product(a, inverse(b), a)
    z, zp = product(x, x), product(y, y, y)
    e = product(z, inverse(zp))
    assert sorted(map(len, cycles(e))) == sorted(map(len, cycles(w)))
    assert zp == product(inverse(e), z)
    zz, pp, joint = cycles(z), cycles(zp), orbits([z, zp])
    u, v, h = len(zz), len(pp), len(joint)
    a0, b0 = len(cycles(x)), len(cycles(y))
    rank = u + v - a0 - b0 - h + 1
    defect = sum(
        len(comp)
        + 2
        - sum(c[0] in comp for c in zz)
        - sum(c[0] in comp for c in pp)
        - sum(c[0] in comp for c in cycles(e))
        for comp in joint
    )
    direct = q + 2 - len(cycles(a)) - len(cycles(b)) - b0
    assert defect == s + 2 * h - u - v and 0 <= defect <= s
    assert direct == k + 1 - b0 and direct >= 0
    assert rank + defect == s + 1 + h - a0 - b0
    assert direct + rank + defect == q + 1 + h - a0 - 2 * b0
    assert 6 * (direct + rank + defect) <= 6 * (q + 1) - h
    assert min(direct, rank + defect) <= q // 2

    # Check the two separate integral dependencies on the actual graph
    # edges. Each a or b step is a negative Y power followed by one X.
    x_edge, y_edge = index(zz), index(pp)
    rows = []
    for perm, shift in ((a, inverse(y)), (b, inverse(product(y, y)))):
        family = []
        for cycle in cycles(perm):
            row = [0] * (u + v)
            for i in cycle:
                j = shift[i]
                assert x[j] == perm[i]
                row[u + y_edge[i]] += 1
                row[u + y_edge[j]] -= 1
                row[x_edge[j]] += 1
                row[x_edge[perm[i]]] -= 1
            family.append(row)
        assert not any(map(sum, zip(*family)))
        rows.extend(family)
    assert len(rows) == s + 2
    return rank, defect, direct, binary_rank(rows)


def check(a, b):
    q = len(a)
    moves = (inverse(b), a, b, inverse(a), b, a)
    w = product(*moves)
    faces = cycles(w)
    k, s = len(faces) - 1, q - len(faces)
    assert len(cycles(a)) + len(cycles(b)) + len(faces) == q + 2
    rank, defect, direct, projected_rank = braid_parameters(a, b, w, k, s)
    for order in (range(q), reversed(range(q))):
        letters = cotree(a, b, order)
        assert len(letters) == k
        words = projection(faces, moves, letters)
        raw = [[n for n, _ in row] for row in words]
        counts = Counter(n for row in raw for n in row)
        assert all(counts[n] == counts[-n] == 3 for n in letters.values())
        matrix = [
            [row.count(n) - row.count(-n) for n in letters.values()] for row in raw
        ]
        assert not any(map(sum, zip(*matrix)))
        det = abs(determinant(matrix[:-1])) if k else 1
        if det % 2:
            assert projected_rank == rank <= s and rank + defect <= 2 * s
            if k:
                check_recovery(moves, letters, words)
        if k and det == 1:
            assert pivot_exists(raw)
    return k, s, det, rank, defect, direct


def main():
    # Both ends of the parameter range, attained positive rank l=s,
    # positive joint defect, and examples separating the rank hypotheses.
    fixtures = (
        ((0, 1, 2), (1, 2, 0), (0, 2, 1, 2, 0, 0)),
        ((1, 2, 3, 4, 0), (4, 0, 1, 2, 3), (4, 0, 1, 0, 0, 4)),
        ((0, 4, 2, 5, 3, 1), (2, 5, 1, 3, 4, 0), (1, 4, 1, 4, 0, 0)),
        ((3, 0, 1, 2, 4, 5), (1, 0, 5, 4, 3, 2), (1, 4, 1, 1, 2, 0)),
        ((5, 0, 1, 3, 4, 2), (4, 3, 0, 5, 2, 1), (2, 3, 1, 2, 0, 2)),
        ((2, 3, 1, 0), (3, 2, 1, 0), (2, 1, 3, 0, 0, 0)),
        ((1, 3, 0, 2, 5, 4), (2, 0, 4, 5, 1, 3), (3, 2, 0, 3, 0, 2)),
    )
    for a, b, expected in fixtures:
        result = check(a, b)
        assert result == expected, (result, expected)
    print(
        "Verified cotree recovery, integral pivots, both braid dependencies and all parameter bounds."
    )


if __name__ == "__main__":
    main()
