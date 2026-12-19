"""Verify the inner nine returns and their core/plane incidence tests."""

from collections import deque

from verify_cyclic_periodic_anchor import free_reduce, tietze_trivial
from verify_three_phase_full_contour import cycles, inverse, product


def perm(size, *loops):
    p = list(range(size))
    for loop in loops:
        for i, j in zip(loop, loop[1:] + loop[:1]):
            p[i] = j
    return tuple(p)


def word_inverse(w):
    return [-x for x in reversed(w)]


def freely(w):
    out = []
    for x in w:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return out


def transport_words():
    b = [1, 2, 3]
    s = [4, 5, 6]
    r = [[-b[i - 1], -b[i - 2], s[i - 2]] for i in range(3)]
    assert all(
        freely([b[i], b[(i + 1) % 3]] + r[(i + 2) % 3]) == [s[i]] for i in range(3)
    )
    for i in range(3):
        assert freely([b[i]] + r[(i + 1) % 3] + word_inverse(r[i])) == [
            -b[i - 1],
            s[i - 1],
            -s[i - 2],
            b[i - 2],
            b[i - 1],
        ]
    return [[x] for x in s + b] + [[s[(i + 1) % 3], -s[i], b[i]] for i in range(3)]


def schreier(perms, words):
    n = len(perms[0])
    directed = {i + 1: p for i, p in enumerate(perms)}
    directed.update({-i: inverse(p) for i, p in list(directed.items())})
    reached = {0}
    todo = deque([0])
    tree = set()
    while todo:
        x = todo.popleft()
        for j, p in directed.items():
            y = p[x]
            if y not in reached:
                tree.add((abs(j), x if j > 0 else y))
                reached.add(y)
                todo.append(y)
    assert len(reached) == n
    letters = {}
    for j in range(1, len(perms) + 1):
        for x in range(n):
            if (j, x) not in tree:
                letters[j, x] = len(letters) + 1
    rels = []
    for w in words:
        for orbit in cycles(product(*(directed[j] for j in w))):
            x = orbit[0]
            rel = []
            for old in orbit:
                assert x == old
                for j in w:
                    y = directed[j][x]
                    label = letters.get((abs(j), x if j > 0 else y))
                    if label:
                        rel.append(label if j > 0 else -label)
                    x = y
            reduced = free_reduce(rel)
            if reduced:
                rels.append(reduced)
    return len(letters), rels


def binary_nullity(g, rels):
    pivots = {}
    for w in rels:
        row = 0
        for x in w:
            row ^= 1 << (abs(x) - 1)
        while row and row.bit_length() in pivots:
            row ^= pivots[row.bit_length()]
        if row:
            pivots[row.bit_length()] = row
    return g - len(pivots)


def orbits(perms):
    size = len(perms[0])
    remain = set(range(size))
    out = []
    while remain:
        seed = min(remain)
        active = {seed}
        stack = [seed]
        while stack:
            x = stack.pop()
            for p in perms:
                if p[x] not in active:
                    active.add(p[x])
                    stack.append(p[x])
        remain -= active
        out.append(active)
    return out


def check(s, b, expected, nine):
    m = len(s[0])
    identity = perm(m)
    r = [product(inverse(b[i - 1]), inverse(b[i - 2]), s[i - 2]) for i in range(3)]
    rims = [product(s[(i + 1) % 3], inverse(s[i])) for i in range(3)]
    core = orbits(s)
    peripheral_count = edge_count = genus = 0
    for i, l in enumerate(rims):
        piece = orbits([l, b[i]])
        peripheral_count += len(piece)
        edge_count += len(cycles(l))
        genus += (
            m
            + 2 * len(piece)
            - sum(len(cycles(w)) for w in [l, b[i], product(l, b[i])])
        ) // 2
    excess = edge_count - len(core) - peripheral_count + 1

    def advance(rows):
        return tuple(((i + 1) % 3) * m + y for i, row in enumerate(rows) for y in row)

    V = advance([identity] * 3)
    B, R = advance(b), advance(r)
    U = product(inverse(R), inverse(B))
    span = 3 * m
    x = tuple(k * span + y for k, p in [(1, U), (0, V), (2, B)] for y in p)
    contour = tuple(
        k * span + y for k, p in [(1, range(span)), (2, range(span)), (0, R)] for y in p
    )
    assert all(len(loop) == 3 for loop in cycles(V))
    assert product(U, B, R) == perm(span)
    assert sorted(map(len, cycles(contour))) == sorted(
        9 * len(loop) for loop in cycles(product(*r))
    )

    g1, w1 = schreier(b + s, nine)
    g2, w2 = schreier([x, contour], [[1, 2], [1, 1, 2, 2, 2]])
    b1 = binary_nullity(g1, w1)
    assert b1 == binary_nullity(g2, w2)
    assert (len(core), excess, genus, b1) == expected
    if b1 == 0:
        tietze_trivial(g1, w1)
        tietze_trivial(g2, w2)
    return len(cycles(contour))


def main():
    nine = transport_words()
    id7 = perm(7)
    clock = perm(7, tuple(range(7)))
    assert check([clock, id7, id7], [id7] * 3, (1, 0, 0, 0), nine) == 1
    check(
        [clock, id7, id7],
        [perm(7, (0, 1), (3, 4)), id7, perm(7, (1, 5))],
        (1, 0, 0, 0),
        nine,
    )
    assert (
        check(
            [perm(5)] * 3,
            [perm(5, (0, 1), (3, 4)), perm(5, (1, 2)), perm(5, (2, 3))],
            (5, 0, 0, 0),
            nine,
        )
        == 1
    )
    id3, t = perm(3), perm(3, (0, 1, 2))
    check(
        [id3] * 3,
        [perm(3, (0, 1)), perm(3, (1, 2)), perm(3, (2, 0))],
        (3, 1, 0, 1),
        nine,
    )
    check([t, id3, id3], [inverse(t), id3, id3], (1, 0, 1, 2), nine)
    print(
        "Both native words and the nine compressed returns agree on three passing and two obstructed charts."
    )


if __name__ == "__main__":
    main()
