"""Matching expansion, signed interval rows and first returns for commuting registers."""

from itertools import pairwise, permutations
from random import Random

from verify_braid_order_three import solve
from verify_five_directed_returns import parts
from verify_full_cycle_isometries import minus, plus, prod, rank, transpose
from verify_two_cubic_banks import det
from verify_uniform_eight_cycle import cycles, inv, inverse, mul


def reduce_word(word):
    # Prefix products require free reduction without cyclic cancellation.
    out = []
    for a in word:
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return out


def shift(n, j):
    return tuple((i + j) % n for i in range(n))


def tests(r, k):
    n = len(r)
    s = shift(n, k + 1)
    return mul(shift(n, -1), r), mul(shift(n, -1), s, r, inv(s), r)


def first_return(expanded):
    seen = set()
    out = []
    for i in range(3, len(expanded), 4):
        j = i
        while True:
            assert j not in seen
            seen.add(j)
            j = expanded[j]
            if j % 4 == 3:
                break
        out.append(j // 4)
    assert len(seen) == len(expanded)
    return tuple(out)


def prefix(words, k):
    return [
        reduce_word([a for j in range(i - k, i) for a in words[j % len(words)]])
        for i in range(len(words))
    ]


def recover(expanded):
    n = len(expanded) // 4
    arrow = {}
    for i in range(n):
        j = expanded[4 * i + 3]
        if j != 4 * i + 3:
            assert j % 4 == 2
            arrow[i] = j // 4
    for i in set(range(n)) - set(arrow.values()):
        j = i
        while j in arrow:
            j = arrow[j]
        arrow[j] = i
    return tuple(arrow[i] for i in range(n))


def incidence(edges, kernel):
    return [
        [kernel(a, c) - kernel(b, c) - kernel(a, d) + kernel(b, d) for c, d in edges]
        for a, b in edges
    ]


def check_matrices(edges, n, k, d, first, second):
    q = len(edges)
    a = plus(d, incidence(edges, lambda i, j: j < i))
    m = plus(d, incidence(edges, lambda i, j: (k + (j - i) % n) // n))
    assert a == [[-v for v in row] for row in transpose(a)]
    assert q - rank(a) == cycles(first) - 1
    assert det(a) == int(cycles(first) == 1)
    if cycles(first) == 1:
        right = minus(transpose(m), m)
        assert (prod(transpose(m), solve(a, m)) == right) == (cycles(second) == q + 1)
        if cycles(second) == q + 1:
            assert det(m) ** 2 == det(right)
            if det(m):
                unit = [[int(i == j) for j in range(q)] for i in range(q)]
                im = solve(m, unit)
                assert solve(a, unit) == minus(im, transpose(im))
    return a, m


def check_double(edges, n, k, a, m, second):
    full = [(2 * i + 1, 2 * j + 1) for i, j in edges]
    full += [(2 * ((i + k + 1) % n), 2 * ((j + k + 1) % n)) for i, j in edges]
    q = len(edges)
    unit = [[int(i == j) for j in range(2 * q)] for i in range(2 * q)]
    doubled = plus(unit, incidence(full, lambda i, j: j < i))
    assert [row[:q] for row in doubled[:q]] == a
    assert [row[q:] for row in doubled[q:]] == a
    assert [row[q:] for row in doubled[:q]] == minus(a, m)
    assert 2 * q - rank(doubled) == cycles(second) - 1


def check(r, k, blocks):
    n = len(r)
    edges = [e for block in blocks for e in pairwise(block)]
    assert all(r[i] == j for i, j in edges)
    q = len(edges)
    expanded_edges = [(4 * i + 3, 4 * j + 2) for i, j in edges]
    expanded = list(range(4 * n))
    slots = [[] for _ in expanded]
    for h, (x, y) in enumerate(expanded_edges, 1):
        assert expanded[x] == x and expanded[y] == y
        expanded[x], expanded[y] = y, x
        slots[x], slots[y] = [h], [-h]
    expanded = tuple(expanded)
    assert recover(expanded) == r
    assert 4 * n - cycles(expanded) == q
    old = tests(r, k)
    new = tests(expanded, 4 * k + 1)
    assert tuple(map(first_return, new)) == old
    words = [slots[4 * i + 2] + slots[4 * i + 3] for i in range(n)]
    for block in blocks:
        assert reduce_word([v for i in block for v in words[i]]) == []
    words_q = prefix(words, k)
    slots_q = prefix(slots, 4 * k + 1)
    for i in range(n):
        assert slots_q[4 * i + 2] == words_q[i]
        assert slots_q[4 * i + 3] == reduce_word(words_q[i] + slots[4 * i + 2])
    rows = []
    for h, (i, j) in enumerate(edges, 1):
        original = reduce_word(words_q[i] + words[i] + inverse(words_q[j]))
        expanded_row = reduce_word(
            slots_q[4 * i + 3] + [h] + inverse(slots_q[4 * j + 2])
        )
        assert original == expanded_row
        rows.append([original.count(v) - original.count(-v) for v in range(1, q + 1)])
    if not q:
        return
    unit = [[int(i == j) for j in range(q)] for i in range(q)]
    d = [
        [unit[i][j] - int(edges[i][0] == edges[j][1]) for j in range(q)]
        for i in range(q)
    ]
    a, m = check_matrices(edges, n, k, d, *old)
    assert m == rows
    assert (a, m) == check_matrices(expanded_edges, 4 * n, 4 * k + 1, unit, *new)
    check_double(expanded_edges, 4 * n, 4 * k + 1, a, m, new[1])
    if all(len(block) <= 2 for block in blocks):
        check_double(edges, n, k, a, m, old[1])


def main():
    rng = Random(8771)
    for n in range(1, 6):
        for r in permutations(range(n)):
            for k in range(n + 1):
                check(r, k, parts(r))
    for n in (6, 7, 9, 11, 13):
        for _ in range(8):
            r = tuple(rng.sample(range(n), n))
            blocks = []
            for block in parts(r):
                j = rng.randrange(len(block))
                blocks.append(block[j:] + block[:j])
            rng.shuffle(blocks)
            check(r, rng.randrange(4 * n), blocks)
    print(
        "Four-slot returns, path recovery, exact free words and signed matrices verified."
    )


if __name__ == "__main__":
    main()
