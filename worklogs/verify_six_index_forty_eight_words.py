"""Induce the six index-48 words and compare their literal flag returns."""

from itertools import permutations

from verify_positive_rotation_padding import pad, transversal
from verify_three_phase_planar_interpolations import (
    binary_nullity,
    cycles,
    inverse,
    product,
    schreier,
    tietze_trivial,
)
from verify_two_opposite_full_cycles import rows


def flag_action(a):
    names = list(permutations(range(4)))

    def white(row):
        return sum(x > y for j, y in enumerate(row) for x in row[:j]) % 2

    table = []
    for row in names:
        for i in range(len(a[0])):
            table.append((row, i))
    index = {item: j for j, item in enumerate(table)}

    def generator(g, cross=False):
        out = []
        for row, i in table:
            if cross:
                m = a[row[3]]
                i = (inverse(m) if white(row) else m)[i]
            out.append(index[(tuple(row[j] for j in inverse(g)), i)])
        return tuple(out)

    alpha = generator((1, 2, 0, 3))
    beta = generator((1, 3, 2, 0))
    t = generator((1, 0, 2, 3), True)
    ab, at = product(alpha, beta), product(alpha, t)
    one = tuple(range(len(table)))
    assert product(alpha, alpha, alpha) == product(beta, beta, beta) == one
    assert product(t, t) == product(ab, ab) == product(at, at) == one
    assert all(len(c) == 2 for c in cycles(at))
    orbits = {0}
    todo = [0]
    while todo:
        i = todo.pop()
        for g in (alpha, beta, t):
            if g[i] not in orbits:
                orbits.add(g[i])
                todo.append(g[i])
    assert len(orbits) == len(table)
    d = len(a[0]) // 2
    assert len({(row, i // d) for row, i in table}) == 48
    edge = product(inverse(beta), t)
    for pos, (row, i) in enumerate(table):
        redge = edge[edge[pos]]
        mate = (
            product(a[row[0]], inverse(a[row[3]]))
            if not white(row)
            else product(inverse(a[row[0]]), a[row[3]])
        )
        assert table[redge] == (row, mate[i])
    return alpha, beta, t


def check(u, v, p, passes):
    k = product(u, v, p)
    a = rows(p, k, u)
    d = len(u)
    alpha, beta, t = flag_action(a)
    coarse = flag_action(rows((0,), (0,), (0,)))
    for g, h in zip((alpha, beta, t), coarse):
        assert all(y // d == h[x // d] for x, y in enumerate(g))
    full = [[1], [2], [3], [-3, 2, -1], [3, 1], [3, 2, 1, -2]]
    four = [[1], [2], [3], [-2, 1, 2, -1, 3]]
    for generators, words in [
        ((p, k, u), full),
        ((p, k, u), full[2:]),
        ((u, v, product(u, p)), four),
    ]:
        rank, rels = schreier(generators, words)
        if passes:
            tietze_trivial(rank, rels)
        else:
            assert binary_nullity(rank, rels) == 1


if __name__ == "__main__":
    for u, v, passes in [
        ((0, 3, 1, 2), (1, 2, 0, 3), True),
        ((0,), (0,), True),
        ((1, 0), (1, 0), False),
        ((1, 2, 3, 0), (1, 2, 3, 0), False),
    ]:
        check(*pad(u, v, transversal(u, v)), passes)
    print(
        "Verified both block actions, the edge returns, and both rank-three presentations."
    )
