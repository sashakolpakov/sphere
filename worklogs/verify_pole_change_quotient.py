"""Check the free difference quotient on fixed words and two twisted roots."""

from itertools import permutations
from random import Random

from verify_independent_pole_transpositions import record
from verify_matching_word_insertions import group, inverse, product, reduced
from verify_three_block_twisted_square import below, word_group


def check(t, v, h):
    # Positive ports use the original column and redirect to the new continuation.
    letter = {a: j for j, c in enumerate(v) for a in c}
    pos = {a: b for i, c in enumerate(v) for a, b in zip(c, v[h[i]])}
    nxt = {a: b for i, c in enumerate(t) for a, b in zip(c, c[1:] + [-1 - i])}
    seen = set()
    rows = []
    for i, c in enumerate(t):
        p = c[0]
        word = []
        while p >= 0:
            assert p not in seen
            seen.add(p)
            word.append(letter[p])
            p = nxt[pos[p]]
        assert p == -1 - h[i]
        rows.append(word)
    assert len(seen) == len(letter)
    s = {i for i, j in enumerate(h) if i != j}
    cc = {i: i + 1 for i in s}

    def join(i, j):
        before, after = cc[i], cc[j]
        for x, value in cc.items():
            if value == before:
                cc[x] = after

    for i, c in enumerate(t):
        hit = ({i} | {letter[a] for a in c}) & s
        for x in hit:
            join(x, min(hit))
    count = len(set(cc.values()))
    val = [[-cc[i], cc[j]] if i in s else [] for i, j in enumerate(h)]
    for i, w in enumerate(rows):
        assert reduced([a for x in w for a in val[x]]) == reduced(val[i])
    for x in s:
        join(x, h[x])
    rank = count - len(set(cc.values()))
    g = group(len(h), [[-i - 1] + [a + 1 for a in row] for i, row in enumerate(rows)])
    assert g.abelianisation().rank() >= rank
    return rank


def main():
    rng = Random(1729)
    for n in range(1, 11):
        t, v = record(n)
        for _ in range(6):
            bits = [rng.randrange(2) for _ in range(n)]
            h = tuple(i ^ bits[i // 2] for i in range(2 * n)) + (2 * n,)
            assert check(t, v, h) == 0
        t = [list(range(3 * i, 3 * i + 3)) for i in range(2 * n)]
        assert check(t, t, [j ^ 1 for j in range(2 * n)]) == n
    y = (1, 5, 4, 3, 2, 0)
    z = (0, 2, 3, 4, 5, 1)
    full = (1, 2, 3, 4, 5, 0)
    assert below(full, y) and below(full, z)
    d = (2, 0, 4, 1, 5, 3)
    q = (4, 3, 5, 0, 2, 1)

    def eq(p):
        return product(p, p) == product(y, product(p, z))

    assert eq(d) and eq(q)
    assert not eq(product(q, product(inverse(d), q)))
    assert all(not word_group(6, p, z).countGenerators() for p in (d, q))
    s = product(d, inverse(z))
    t = [[inverse(z)[i], 6 + s[i]] for i in range(6)]
    v = [[i, 6 + i] for i in range(6)]
    for p in permutations(range(6)):
        if eq(p):
            check(t, v, product(inverse(d), p))
    print("Verified pole-change quotients and the noncoset pair of passing roots.")


if __name__ == "__main__":
    main()
