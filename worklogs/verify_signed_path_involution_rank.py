"""Compare the signed path matrices to direct permutation and group calculations."""

from itertools import pairwise, product
from random import Random


def rank(rows):
    pivots = {}
    for z in rows:
        while z:
            k = z.bit_length()
            if k not in pivots:
                pivots[k] = z
                break
            z ^= pivots[k]
    return len(pivots)


def cycle_count(p):
    seen = set()
    count = 0
    for i in range(len(p)):
        if i not in seen:
            count += 1
        while i not in seen:
            seen.add(i)
            i = p[i]
    return count


def compose(p, q):
    return [p[i] for i in q]


def direct(p, q, e, f):
    m = len(p)
    a = [i ^ 1 for i in range(2 * m)] + [2 * m]
    b = [0] + [1 + (i ^ 1) for i in range(2 * m)]
    upper_a = [2 * j + h for j, s in zip(p, e) for h in (s, 1 - s)] + [2 * m]
    upper_b = [0] + [1 + 2 * j + h for j, s in zip(q, f) for h in (s, 1 - s)]
    first = compose(upper_b, a)
    second = compose(b, upper_a)
    third = compose(compose(b, upper_b), compose(a, upper_a))
    # Binary version of every triple row. Position 0 is the first odd edge.
    rows = []
    for i in range(2 * m):
        permutation = (p, q)[i % 2]
        j = 2 * permutation[i // 2] + i % 2
        z = (1 << j) ^ (1 << i)
        if i > 0:
            z ^= 1 << (i - 1)
        if i < 2 * m - 1:
            z ^= 1 << (i + 1)
        rows.append(z)
    return tuple(map(cycle_count, [first, second, third])), 2 * m - rank(rows)


def chords(p, e, parity):
    edges = [(2 * i + parity, 2 * j + parity, e[i]) for i, j in enumerate(p) if i < j]
    singletons = [2 * i + parity for i, j in enumerate(p) if i == j and e[i]]
    return edges, singletons


def gap_cycles(p, e):
    # Cycle-space dimension of a graph of maximum degree two.
    rows = []
    for i, j in enumerate(p):
        if i < j:
            rows.extend(
                [(1 << i) ^ (1 << (j + e[i])), (1 << (i + 1)) ^ (1 << (j + 1 - e[i]))]
            )
        elif i == j and e[i]:
            rows.append(3 << i)
    return len(rows) - rank(rows)


def matrix(edges):
    return [
        sum(
            1 << j
            for j, (x, y, _) in enumerate(edges)
            if j != r and ((i < x < k) ^ (i < y < k))
        )
        | (s << r)
        for r, (i, k, s) in enumerate(edges)
    ]


def doubled(edges, singletons, m):
    first = [(i, j if not z else 4 * m - 1 - j, 0) for i, j, z in edges]
    second = [(4 * m - 1 - j, 4 * m - 1 - i, 0) for i, j, _ in first]
    rungs = [(i, 4 * m - 1 - i, 0) for i in singletons]
    return matrix(first + second + rungs)


def components(size, edges):
    ids = list(range(size))
    for u, v in edges:
        left, right = ids[u], ids[v]
        if left != right:
            ids = [left if j == right else j for j in ids]
    return ids


def path_gaps(p, signs):
    edges = []
    for i, j in enumerate(p):
        if i == j:
            edges.append((i, i + 1))
        elif i < j:
            edges.extend([(i, j + signs[i]), (i + 1, j + 1 - signs[i])])
    ids = components(len(p) + 1, edges)
    assert ids[0] == ids[-1]
    return [j == ids[0] for j in ids]


def check_intervals(p, q, e, f, edges):
    left, right = path_gaps(p, e), path_gaps(q, f)
    cuts = [i for i in range(2 * len(p) + 1) if left[(i + 1) // 2] and right[i // 2]]
    intervals = [k for k, (a, b) in enumerate(pairwise(cuts)) for _ in range(a, b)]
    parts = components(
        len(cuts) - 1, [(intervals[i], intervals[j]) for i, j, _ in edges]
    )
    for i, j, _ in edges:
        for x, y, _ in edges:
            if i < x < j < y:
                assert parts[intervals[i]] == parts[intervals[x]]


def check(p, q, e, f):
    m = len(p)
    (u, v, w), nullity = direct(p, q, e, f)
    k, l = gap_cycles(p, e), gap_cycles(q, f)
    left, left_fixed = chords(p, e, 0)
    right, right_fixed = chords(q, f, 1)
    edges = left + right
    singletons = left_fixed + right_fixed
    assert v == m + 1 - 2 * len(left) - len(left_fixed) + 2 * k
    assert u == m + 1 - 2 * len(right) - len(right_fixed) + 2 * l
    j = matrix(edges)
    big = doubled(edges, singletons, m)
    d = len(edges)
    for i, row in enumerate(j):
        column_sum = big[i] ^ big[i + d]
        assert column_sum == row | (row << d)
    assert rank(big) >= 2 * rank(j)
    assert w == 1 + 2 * d + len(singletons) - rank(big)
    assert 2 * m + 3 - u - v - w == rank(big) - 2 * (k + l)

    mask = (1 << len(left)) - 1
    diagonal = [
        (x & (mask if i < len(left) else ~mask)) ^ (1 << i) for i, x in enumerate(j)
    ]
    assert d - rank(diagonal) == gap_cycles(
        p, [s if p[i] != i else 1 for i, s in enumerate(e)]
    ) + gap_cycles(q, [s if q[i] != i else 1 for i, s in enumerate(f)])
    assert d - rank(diagonal) >= k + l
    assert d - rank([x ^ y for x, y in zip(j, diagonal)]) == nullity
    if nullity == 0:
        assert u + v + w <= 2 * m + 3
        if u + v + w == 2 * m + 3:
            assert rank(j) == k + l
            assert rank(diagonal) == d - k - l
            assert rank(j + diagonal) == d
            check_intervals(p, q, e, f, edges)
            return 1
    return 0


def signed_involutions(m):
    p = [None] * m
    e = [None] * m

    def generate():
        if None not in p:
            yield tuple(p), tuple(e)
            return
        i = p.index(None)
        for j in range(i, m):
            if p[j] is not None:
                continue
            p[i], p[j] = j, i
            for s in (0, 1):
                e[i] = e[j] = s
                yield from generate()
            p[i] = p[j] = None

    return list(generate())


def random_involution(n, rng):
    p = list(range(n))
    e = [rng.randrange(2) for _ in p]
    order = rng.sample(p, n)
    for i in range(rng.randrange(n // 2 + 1)):
        j, k = order[2 * i : 2 * i + 2]
        p[j], p[k] = k, j
        e[j] = e[k]
    return p, e


def packets(rng):
    # Two packet pairs on four cells. Reserve the first and last
    # position of each colour as positive singletons.
    for crossing in (False, True):
        pairs = [(0, 2), (1, 3)] if crossing else [(0, 3), (1, 2)]
        for _ in range(48):
            sides = []
            for _ in range(2):
                p = list(range(24))
                e = [0] * 24
                for i, j in pairs:
                    names = [6 * cell + x for cell in (i, j) for x in range(1, 5)]
                    p[names[0]], p[names[4]] = names[4], names[0]
                    e[names[0]] = e[names[4]] = rng.randrange(2)
                    rest = names[1:4] + names[5:]
                    order, bits = random_involution(6, rng)
                    for u, v, s in zip(rest, order, bits):
                        p[u] = rest[v]
                        e[u] = s
                sides.append((p, e))
            (p, e), (q, f) = sides
            assert not check(p, q, e, f) or not crossing


def main():
    rng = Random(841)
    passes = tests = 0
    for m in range(1, 5):
        for (p, e), (q, f) in product(signed_involutions(m), repeat=2):
            passes += check(p, q, e, f)
            tests += 1
    for m in range(5, 30):
        for _ in range(20):
            p, e = random_involution(m, rng)
            q, f = random_involution(m, rng)
            passes += check(p, q, e, f)
            tests += 1
    packets(rng)
    print(
        f"{tests} matrix checks, {passes} full binary and plane. Packet checks passed."
    )


if __name__ == "__main__":
    main()
