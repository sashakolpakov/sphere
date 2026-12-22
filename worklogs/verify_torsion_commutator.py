"""Rank tests in the two-generator mother. Permutations act on the right."""

from collections import Counter
from itertools import product
from random import Random

from verify_extra_word_ranks import mul, orbits, rank
from verify_positive_to_three import face
from verify_residue_complements import cycles, inv
from verify_three_bank_positive_conjugator import INV, MUL


def heisenberg():
    def times(x, y):
        a, b, c = x
        d, e, f = y
        return ((a + d) % 3, (b + e) % 3, (c + f + a * e) % 3)

    p, t = (1, 0, 0), (0, 1, 0)

    def power(x, i):
        z = (0, 0, 0)
        for _ in range(i):
            z = times(z, x)
        return z

    turns = (power(p, 2), t, p, power(t, 2))
    reverse = tuple(power(x, 2) for x in turns[::-1])
    assert len({(r[i - 1], x) for r in (turns, reverse) for i, x in enumerate(r)}) == 8
    x = (0, 0, 0)
    word = []
    for i in range(12):
        word.append(x)
        x = times(x, turns[i % 4])
    assert x == word[0] and len(set(word)) == 12
    assert word[4] == (0, 0, 2)


def word_test(p, t, f, stats):
    m = len(p)
    # All normalized solutions on the t arrows with p labels set to one.
    # In every group these are ordinary edge labels of the split graph.
    if m > 5 or stats["nonabelian"] >= 75:
        return
    stats["nonabelian"] += 1
    left = orbits(p, mul(t, p, inv(t)))
    pc = cycles(p)
    ids = {i: j for j, r in enumerate(pc) for i in r}

    def solve(words):
        z = 0
        for w in words:
            z = MUL[z][w]
        return z == 0

    def positives(seq):
        return all(solve(seq[i] for i in r) for r in cycles(t))

    fc = cycles(f)
    pi = inv(p)

    # Mixed word y_{iP^-1} y_{iF}^-1
    def mixed(seq):
        return all(
            solve(x for i in r for x in (seq[pi[i]], INV[seq[f[i]]])) for r in fc
        )

    lifted = sum(positives(y) and mixed(y) for y in product(range(6), repeat=m))
    free = sum(
        positives([w[ids[i]] for i in range(m)])
        for w in product(range(6), repeat=len(pc))
    )
    # After pinning p arrows, q-1 coordinate changes remain. The positive
    # group before tree normalization has u-1 free letters.
    assert lifted * 6 ** (len(left) - 1) == free * 6 ** (len(set(ids.values())) - 1)


def test(p, t, stats):
    if len(orbits(p, t)) != 1:
        return
    f = face(p, t)
    m = len(p)
    pc, tc, fc = map(cycles, (p, t, f))
    q, h, d = map(len, (pc, tc, fc))
    k = (m - d) // 2
    u, v = len(orbits(p, f)), len(orbits(t, f))
    pi = inv(p)
    matrix = [[len(set(a) & set(b)) for a in pc] for b in tc]
    rows = [[int(j in a) for j in range(2 * m)] for a in pc]
    rows.extend([[int(j - m in a) for j in range(2 * m)] for a in tc])
    for a in fc:
        row = [0] * (2 * m)
        for i in a:
            row[pi[i]] -= 1
            row[m + pi[i]] += 1
            row[t[pi[i]]] += 1
            row[m + f[i]] -= 1
        rows.append(row)
    planar = q - u == h - v == k
    assert len(orbits(p, mul(t, p, inv(t)))) == u
    for prime in [2, 3, 1000003]:
        r = rank(matrix, prime)
        b = m + 1 - rank(rows, prime)
        assert r <= min(q - u + 1, h - v + 1) <= k + 1
        assert b >= 2 * k - q - h + u + v
        assert (r == k + 1) == (b == 0)
        if planar:
            assert b == k + 1 - r
    stats["checks"] += 1
    if planar and all(len(c) in [1, 3] for c in fc):
        stats["unequal"] += int(q != h)
        stats["multiple on both sides"] += int(min(u, v) > 1)
        word_test(p, t, f, stats)


def main():
    heisenberg()
    rng = Random(122)
    stats = Counter()
    for n in range(2, 13):
        line = tuple((i + 1) % n for i in range(n))
        test(line, tuple(range(n)), stats)
        for _ in range(80):
            test(tuple(rng.sample(range(n), n)), tuple(rng.sample(range(n), n)), stats)
    for a, b in ((2, 3), (3, 3)):
        test(
            tuple(((i + 1) % a) + a * (i // a) for i in range(a * b)),
            tuple((i + a) % (a * b) for i in range(a * b)),
            stats,
        )
    print(dict(stats))


if __name__ == "__main__":
    main()
