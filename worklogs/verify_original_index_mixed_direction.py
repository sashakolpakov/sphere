"""Choose directions in a signed occurrence system, without listing cycles."""

from random import Random

from verify_cyclic_periodic_anchor import free_reduce, tietze_trivial
from verify_three_phase_planar_interpolations import cycles, product


def determinant(rows):
    a = [list(row) for row in rows]
    n = len(a)
    if not n:
        return 1
    scale = sign = 1
    for i in range(n - 1):
        pivot = next((k for k in range(i, n) if a[k][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            sign *= -1
            a[i], a[pivot] = a[pivot], a[i]
        for j in range(i + 1, n):
            for k in range(i + 1, n):
                value = a[i][i] * a[j][k] - a[i][k] * a[j][i]
                assert value % scale == 0
                a[j][k] = value // scale
        scale = a[i][i]
    return sign * a[-1][-1]


def has_matching(rows, available):
    owner = {}

    def assign(i, seen):
        for j, _ in rows[i]:
            if j not in available or j in seen:
                continue
            seen.add(j)
            if j not in owner or assign(owner[j], seen):
                owner[j] = i
                return True
        return False

    return all(assign(i, set()) for i in range(len(rows)))


def minor(rows, cols):
    return determinant(
        [[sum(s for j, s in row if j == k) for k in cols] for row in rows]
    )


def positive_cycle(rows, block):
    remaining = sorted(block)
    # The pivot is first. Work in the chosen sink, keeping signed multiplicities.
    sub = [rows[i] for i in remaining]
    assert abs(minor(sub, remaining)) == 1
    arcs = {}
    prefix = 1
    started = False
    for row_idx, i in enumerate(sorted(block)):
        for index, (j, s) in enumerate(sub[row_idx]):
            if j not in remaining or (not started and not index):
                continue
            k = remaining.index(j)
            factor = prefix * s * (-1) ** k
            rest = remaining[:k] + remaining[k + 1 :]
            later = sub[row_idx + 1 :]
            if has_matching(later, rest) and factor * minor(later, rest) <= 0:
                started = True
                prefix = factor
                arcs[i] = (j, -s)
                remaining = rest
                break
        else:
            # Before the first change we can skip this pivot and go to the next row.
            assert not started and remaining[0] == i
            remaining.pop(0)
    assert prefix == -1
    while arcs:
        x = min(arcs)
        values = {x: 1}
        i = x
        while True:
            j, s = arcs.pop(i)
            if j == x:
                if values[i] * s == 1:
                    return values
                break
            values[j] = values[i] * s
            i = j
    raise AssertionError("missing positive cycle")


def orient(rows):
    # Signed pairs (column, coefficient), with a designated diagonal pivot.
    rows = [[(j, s * row[0][1]) for j, s in row] for row in rows]
    n = len(rows)
    assert all(row[0] == (i, 1) and len(row) >= 2 for i, row in enumerate(rows))
    assert abs(minor(rows, range(n))) == 1
    reach = [{j for j, _ in row} for row in rows]
    for i in range(n):
        for r in reach:
            if i in r:
                r.update(reach[i])
    values = {}
    for i, r in enumerate(reach):
        if min(r) == i and all(reach[j] == r for j in r):
            values.update(positive_cycle(rows, r))
    while len(values) < n:
        previous = len(values)
        for i, row in enumerate(rows):
            if i not in values:
                for j, s in row[1:]:
                    if j in values:
                        values[i] = -s * values[j]
                        break
        assert len(values) > previous
    assert all({values[j] * s for j, s in row} == {-1, 1} for row in rows)
    return values


def native():
    w = tuple((i // 3) * 3 + (i + 1) % 3 for i in range(12))
    turns = (3, 6, 9, 0, 11, 7, 1, 5, 10, 2, 8, 4)
    j = (3, 5, 4, 0, 2, 1, 10, 9, 11, 7, 6, 8)
    assert len(cycles(product(w, turns))) == 4
    # First choose directions with three equal signs in the first row.
    directed = cycles(product(j, turns))[:2]
    assert set(directed[0] + directed[1]) | {j[i] for a in directed for i in a} == set(
        range(12)
    )
    rows = [[] for _ in directed]
    for col, orbit in enumerate(directed):
        for i in orbit:
            rows[i // 6].append((col, 1 if i % 6 < 3 else -1))
    assert rows[0] == [(0, 1), (1, 1), (1, 1)]
    directions = orient(rows)
    a = {
        i if directions[col] == 1 else j[i]
        for col, orbit in enumerate(directed)
        for i in orbit
    }
    assert all((i in a) != (turns[i] in a) for i in range(12))
    names = {
        i: k
        for k, c in enumerate([c for c in cycles(product(j, turns)) if c[0] in a], 1)
        for i in c
    }
    relations = []
    for triple in cycles(w):
        assert 1 <= len(a.intersection(triple)) <= 2
        if len(a.intersection(triple)) == 2:
            k = next(i for i in triple if i not in a)
            relations.append([names[w[k]], names[w[w[k]]], -names[j[k]]])
    assert len(relations) == 2
    tietze_trivial(2, [free_reduce(row) for row in relations])


if __name__ == "__main__":
    native()
    rng = Random(844)
    for n in (1, 2, 4, 6, 12, 19):
        # Every row has two opposite contributions on the cyclic successor.
        rows = [[(i, 1), ((i + 1) % n, 1), ((i + 1) % n, -1)] for i in range(n)]
        orient(rows)
        for _ in range(40):
            trial = [
                [(i, rng.choice((-1, 1)))]
                + [(rng.randrange(n), rng.choice((-1, 1))) for _ in range(2)]
                for i in range(n)
            ]
            if abs(minor(trial, range(n))) == 1:
                orient(trial)
    print(
        "Verified polynomial direction selection, cancelling occurrences and the native four-triple product test."
    )
