"""Replay the four Euler tests and the free words of the auxiliary matching construction."""

from collections import Counter
from dataclasses import dataclass
from itertools import pairwise, product
from random import Random

from verify_split_three_bank_cycle import cyclic
from verify_unrestricted_dihedral_returns import (
    cycles,
    inv_word,
    inverse,
    mul,
    orbit_labels,
    permutation,
    regina_group,
)


@dataclass
class Table:
    p: tuple
    q: tuple
    r: tuple
    s: tuple
    marks: list


def table(pi, layers):
    """The prescribed fixed point is 0 and the numerical clock adds 1."""
    n, depth = len(pi), len(layers[0])
    unit = tuple(range(n))
    assert pi == inverse(pi) and pi[0] == 0
    assert all(len(bank) == depth and bank[0] == bank[-1] == unit for bank in layers)
    marks = list(product(range(2), range(depth), "AB", range(n)))
    ids = {mark: i for i, mark in enumerate(marks)}
    role_cycles = [
        [ids[sign, layer, role, i] for sign, layer in product(range(2), range(depth))]
        for role, i in product("AB", range(n))
    ]
    p = inverse(permutation(len(marks), role_cycles[:n]))
    q = inverse(permutation(len(marks), role_cycles[n:]))
    clock = list(range(1, n)) + [0]
    order = []
    r = [None] * len(marks)
    for sign, bank in enumerate(layers):
        step = 1 if sign == 0 else -1
        for i in clock[::step]:
            for layer in range(depth):
                order.extend((ids[sign, layer, "A", i], ids[sign, layer, "B", pi[i]]))
        for layer, g in enumerate(bank):
            back = inverse(g)
            for i in range(n):
                r[ids[sign, layer, "B", i]] = ids[sign, layer, "A", g[i]]
                prev = (i - step) % n if layer == 0 else back[i]
                r[ids[sign, layer, "A", i]] = ids[sign, (layer - 1) % depth, "B", prev]
    return Table(p, q, tuple(r), permutation(len(marks), [order]), marks)


def count(perm):
    return len(cycles(perm))


def deficit(u, v):
    return (
        len(u)
        + 2 * orbit_labels(u, v)[1]
        - count(u)
        - count(v)
        - count(mul(inverse(u), v))
    )


def unsigned_cyclic(word):
    return min(cyclic(word), cyclic(inv_word(word)))


def word_rows(pi, layers, data):
    """Check the original split rows before and after the noncommutative substitution."""
    n = len(pi)
    # a_0 is pinned. The other a and b labels occupy [1,2n-1].
    labels = [i if role == "A" else n + i for _, _, role, i in data.marks]
    prev = inverse(data.s)
    raw = []
    actual = Counter()
    edge_letters = [0] * n
    for gen, (i, j) in enumerate((c for c in cycles(pi) if len(c) == 2), 1):
        edge_letters[i], edge_letters[j] = gen, -gen
    for row in cycles(mul(data.s, data.r)):
        split, by_r = [], []
        for d in reversed(row):
            split.extend((-labels[d], labels[prev[d]]))
            by_r.extend((labels[data.r[d]], -labels[d]))
        split = [x for x in split if x]
        assert cyclic(split) == cyclic([x for x in by_r if x])
        raw.append(split)
        edge_word = [
            (1 if x > 0 else -1) * edge_letters[abs(x) - n]
            for x in split
            if abs(x) >= n and edge_letters[abs(x) - n]
        ]
        actual[unsigned_cyclic(edge_word)] += 1

    expected = Counter()
    for bank in layers:
        for g in bank[1:]:
            for row in cycles(mul(pi, g)):
                word = [-edge_letters[i] for i in reversed(row) if edge_letters[i]]
                expected[unsigned_cyclic(word)] += 2
    actual.pop((), None)
    expected.pop((), None)
    assert actual == expected
    return raw, actual


def check(pi, layers, require_plane=False):
    data = table(pi, layers)
    size, n = len(data.s), len(pi)
    t = permutation(n, [list(range(n))])
    sp, sq, v = [mul(data.s, x) for x in (data.p, data.q, data.r)]
    assert orbit_labels(data.p, data.q)[1] == 2 * n
    assert orbit_labels(data.p, data.q, data.r)[1] == 1
    assert [len(c) for c in cycles(data.r)] == [size // 2] * 2
    assert count(data.p) + count(sp) == count(data.q) + count(sq) == size + 1
    fixed = sum(i == j for i, j in enumerate(pi))
    wrap = 2 * (orbit_labels(pi, mul(inverse(t), mul(pi, t)))[1] - fixed)
    extra_deficit = sum(
        deficit(mul(g, pi), mul(prev, pi))
        for bank in layers
        for prev, g in pairwise(bank)
    )
    if require_plane:
        assert wrap == extra_deficit == 0
    assert deficit(sq, v) == wrap
    assert deficit(sp, v) == wrap + extra_deficit
    added = sum(count(mul(pi, g)) for bank in layers for g in bank[1:])
    assert count(v) == 4 * count(pi) - 1 + 2 * added
    assert count(v) - 2 * n == 2 * fixed - 1 + 2 * added
    return word_rows(pi, layers, data)


def on_padded_names(perm):
    n = 2 * len(perm) + 1
    image = list(range(n))
    for i, j in enumerate(perm):
        image[2 * i + 2] = 2 * j + 2
    return tuple(image)


def certify_free(pi, layers, expected_rank):
    raw, residual = check(pi, layers, require_plane=True)
    group = regina_group(2 * len(pi) - 1, raw)
    assert group.countGenerators() == expected_rank and group.countRelations() == 0
    return residual


def main():
    rng = Random(96)
    for n in range(3, 12):
        unit = tuple(range(n))
        for _ in range(35):
            shuffled = rng.sample(range(1, n), n - 1)
            num_pairs = rng.randrange((n - 1) // 2 + 1)
            pi = permutation(
                n, [shuffled[k : k + 2] for k in range(0, 2 * num_pairs, 2)]
            )
            banks = [
                [unit, tuple(rng.sample(unit, n)), tuple(rng.sample(unit, n)), unit]
                for _ in range(2)
            ]
            check(pi, banks)

    # The alternating-path case. The group simplify pass must exhibit a free presentation.
    path = permutation(7, [(1, 2), (3, 4), (5, 6)])
    unit = tuple(range(7))
    certify_free(path, [[unit], [unit]], 3)

    # The two-matching row is a cyclically reduced four-letter word.
    pairs = [(0, 1), (2, 3), (4, 5), (6, 7)]
    pi = on_padded_names(permutation(8, pairs))
    unit = tuple(range(len(pi)))
    ring = on_padded_names(permutation(8, [(1, 2), (3, 4), (5, 6), (7, 0)]))
    rows = certify_free(pi, [[unit, ring, unit], [unit] * 3], 3)
    assert any(len(w) == len(set(map(abs, w))) == 4 for w in rows)
    # Each auxiliary matching by itself leaves two free generators. Together they kill all.
    half = [on_padded_names(permutation(8, bank)) for bank in [pairs[:2], pairs[2:]]]
    for g in half:
        certify_free(pi, [[unit, g, unit], [unit] * 3], 2)
    certify_free(pi, [[unit, g, unit] for g in half], 0)
    print(
        "Verified 315 Euler and cyclic-word comparisons and five explicit free presentations."
    )


if __name__ == "__main__":
    main()
