"""Compare the free mother, all six matching returns and the directed walks."""

from itertools import permutations, product
from random import Random

from verify_nine_k33_returns import first_words
from verify_uniform_eight_cycle import cycles, inv, inverse, mul, perm, transitive


def parts(*gens):
    unseen = set(range(len(gens[0])))
    result = []
    while unseen:
        new = [min(unseen)]
        unseen.remove(new[0])
        for i in new:
            for g in gens:
                if g[i] in unseen:
                    unseen.remove(g[i])
                    new.append(g[i])
        result.append(new)
    return result


def orbits(p):
    return {i: min(o) for o in parts(p) for i in o}


def plane(p, q):
    return cycles(p) + cycles(q) + cycles(mul(p, inv(q))) == len(p) + 2 * len(
        parts(p, q)
    )


def verify(m, c, j, rng):
    n = len(m)
    one = perm(n)
    b = m + tuple(n + i for i in inv(c))
    swap = tuple(n + i for i in one) + one
    d = tuple(n + i for i in j) + inv(j)
    assert transitive(m, c, j) == transitive(b, swap, d)
    assert mul(swap, d)[:n] == j
    assert mul(swap, inv(b), swap)[:n] == c
    right = mul(j, m, inv(j))
    for z, h in ((swap, m), (d, right)):
        assert len(parts(b, z)) == len(parts(c, h))
        assert cycles(mul(z, b)) == cycles(mul(inv(c), h))
        assert plane(b, z) == plane(h, c)
    cols = [perm(2 * n), b, swap, d]

    def native(words):
        def step(i, s):
            g = (m, c, j)[abs(s) - 1]
            k = i if s > 0 else inv(g)[i]
            return (g[i] if s > 0 else k), words[s > 0, abs(s), k]

        def walk(i, letters):
            w = []
            for s in letters:
                i, r = step(i, s)
                w.extend(r)
            return i, w

        return [
            first_words(one, lambda i, letters=letters: walk(i, letters))
            for letters in ((1,), (2,), (3,), (1, -2), (1, 3, -2, -3))
        ]

    def compare(words):
        arrow = [[[] for _ in b] for _ in cols]
        for i in one:
            arrow[1][i] = words[True, 1, i]
            arrow[1][n + c[i]] = words[False, 2, i]
            arrow[3][i] = words[True, 3, i]
            arrow[3][n + j[i]] = words[False, 3, i]

        def returns(g, h):
            r = mul(inv(cols[h]), cols[g])
            return sorted(
                first_words(
                    range(2 * n),
                    lambda i: (r[i], arrow[g][i] + inverse(arrow[h][r[i]])),
                )
            )

        x, y, t, s, u = native(words)
        assert returns(1, 0) == sorted(x + y)
        assert returns(2, 0) == returns(3, 0) == [()] * n
        assert returns(3, 2) == sorted(t + t)
        assert returns(1, 2) == sorted(s)
        assert returns(1, 3) == sorted(u)
        return t

    def both(vals):
        return {
            (positive, r, i): (w if positive else inverse(w))
            for (r, i), w in vals.items()
            for positive in (True, False)
        }

    compare(both({(r, i): [r * n + i + 1] for r in (1, 2, 3) for i in one}))
    p, v = orbits(m), orbits(c)
    label = {(r, i): [] for r in (1, 2) for i in one}
    label.update({(3, i): [1 + p[i], 1 + n + v[j[i]]] for i in one})
    read = compare(both(label))
    assert sorted(read) == sorted(
        first_words(one, lambda i: (j[i], [1 + n + v[i], 1 + p[i]]))
    )
    if not transitive(m, c, j):
        return
    order = list(range(2 * n))
    rng.shuffle(order)
    z = inv(order)
    B, S, D = [mul(z, h, order) for h in (b, swap, d)]
    sign = {z[0]: True}
    queue = [z[0]]
    for i in queue:
        for h, flip in ((B, False), (S, True), (D, True)):
            if h[i] not in sign:
                sign[h[i]] = sign[i] ^ flip
                queue.append(h[i])
            assert sign[h[i]] == sign[i] ^ flip
    assert {i for i in queue if sign[i]} == set(z[:n])
    assert [mul(order, h, z)[:n] for h in (B, mul(S, inv(B), S), mul(S, D))] == [
        m,
        c,
        j,
    ]


def main():
    rng = Random(417)
    for n in range(1, 4):
        for m, c, j in product(permutations(range(n)), repeat=3):
            verify(m, c, j, rng)
    for n in (4, 5, 7, 11, 24):
        for _ in range(50):
            verify(*(tuple(rng.sample(range(n), n)) for _ in range(3)), rng)
    m, c, j = perm(4, (1, 2, 3)), perm(4, (0, 1, 2, 3)), perm(4, (0, 2, 1))
    assert plane(m, c) and plane(mul(j, m, inv(j)), c)
    assert mul(m, inv(c)) == perm(4, (0, 1))
    assert not transitive(mul(m, inv(c)), j)
    assert parts(j) == [[0, 2, 1], [3]]
    assert parts(m) == [[0], [1, 2, 3]]
    verify(m, c, j, rng)
    print(
        "Five free returns, the two planar pairs, walks and two-block readback passed."
    )


if __name__ == "__main__":
    main()
