"""Verify the conjugator test directly on the six words, including S3 labels."""

from itertools import product
from random import Random

from verify_commuting_tree_slope import ONE, S3
from verify_double_coset_paths import clock, valid
from verify_shift_four_plane_pairs import count, cycles, orbits, rank
from verify_uniform_eight_cycle import inv, mul, perm, transitive

WORDS = [[1], [2], [3], [-2, 1], [3, -2], [-3, -1, 3, -2, 1]]


def local():
    word = [x for row in WORDS for x in row]
    pairs = []
    for w in WORDS:
        k = len(pairs)
        pairs.extend([(k + i, k + (i + 1) % len(w)) for i in range(len(w))])
    turn = perm(2 * len(word), *[(2 * i, 2 * j + 1) for i, j in pairs])
    blocks = []
    for order in [(0, 4, 11, 8), (1, 6, 10, 3), (2, 7, 9, 5)]:
        g = [2 * i + int(word[i] < 0) for i in order]
        blocks.extend([g, [i ^ 1 for i in g[::-1]]])
    rot = perm(2 * len(word), *blocks)
    assert transitive(rot, turn)
    assert list(cycles(mul(rot, turn))) == [
        [0, 16, 14],
        [1, 8, 2, 6],
        [3, 13, 4, 11],
        [5, 15, 17],
        [7, 22, 18],
        [9, 20],
        [10, 21],
        [12, 19, 23],
    ]


def system(p, q, k):
    n = len(p)
    h = mul(p, inv(q))
    r = mul(k, p, inv(k))
    j = mul(inv(q), k)
    l = mul(p, j, inv(p))
    d = mul(inv(k), h, k, inv(p))
    assert count(h) == 1 and count(d) == count(mul(h, inv(r))) and d == mul(inv(k), l)
    b = len(list(orbits(k, q)))
    a = len(list(orbits(k, l)))
    H = n + 2 * b - count(k) - count(q) - count(j)
    E = n + 1 - count(r) - count(d)
    G = n + 2 * a - count(k) - count(l) - count(d)
    rows = [[i + 1 for i in group] for u in [k, j] for group in cycles(u)]
    oldrank = rank(rows)
    assert oldrank == count(k) + count(j) - b
    rows += [[w for i in group for w in [-1 - i, 1 + inv(p)[i]]] for group in cycles(d)]
    assert all(x >= 0 and x % 2 == 0 for x in [G, E, H])
    assert n - rank(rows) >= n - oldrank - count(d) + a == (E + H + G) // 2
    if rank(rows) == n:
        assert a == b
    if not E:
        assert rank(rows) == rank(rows + [[i + 1, p[i] + 1] for i in p])
    return d, E, H


def directly(p, q, k, y, word):
    moves = [None, p, q, k]
    ends = []
    values = []
    for i in range(len(k)):
        v = ONE
        for a in word:
            t = moves[abs(a)]
            if a < 0:
                i = inv(t)[i]
            if a == 3:
                v = mul(v, y[i])
            if a == -3:
                v = mul(v, inv(y[i]))
            if a > 0:
                i = t[i]
        ends.append(i)
        values.append(v)
    return valid(tuple(ends), values)


def nonabelian(p, q, k):
    d, e, h = system(p, q, k)
    n = len(p)
    mapped = set()
    if not h:
        parts = list(cycles(q))
        for f in product(S3, repeat=len(parts)):
            u = {i: x for c, x in zip(parts, f) for i in c}
            if all(u[min(c)] == ONE for c in orbits(k, q)):
                vals = tuple(mul(inv(u[i]), u[k[i]]) for i in range(n))
                assert vals not in mapped
                mapped.add(vals)
    for y in product(S3, repeat=n):
        z = [mul(inv(y[i]), y[inv(p)[i]]) for i in range(n)]
        ok = valid(k, y) and valid(mul(inv(q), k), y)
        assert (ok and valid(d, z)) == all(directly(p, q, k, y, w) for w in WORDS)
        assert valid(d, z) == directly(p, q, k, y, WORDS[-1])
        if not h:
            assert ok == (y in mapped)
        if not e:
            assert valid(d, z) == all(y[i] == y[p[i]] for i in p)


if __name__ == "__main__":
    rng = Random(41032)
    local()
    for n in range(2, 22):
        h = clock(n)
        for j in range(20):
            subset = sorted(rng.sample(range(n), rng.randrange(1, n + 1)))
            p = perm(n, subset)
            if j % 2:
                p = perm(n, *[subset[i : i + 2] for i in range(0, len(subset), 2)])
            q = mul(inv(h), p)
            assert count(p) + count(q) == n + 1
            k = tuple(rng.sample(range(n), n))
            if j % 3 == 0:
                k = tuple((i + j) % n for i in range(n))
            if j % 5 == 0:
                k = perm(n)
            system(p, q, k)
            if n <= 4 and j < 6:
                nonabelian(p, q, k)
    print("Checked the turns, rank bound, ordered six returns and potentials.")
