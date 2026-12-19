"""Check four-copy source routing and its planar decoder without external packages."""

from itertools import pairwise
from random import Random

from verify_adjacent_cubic_clock_cuts import cycles, inverse, mul


def binary_inverse(rows):
    n = len(rows)
    aug = [row | 1 << (n + i) for i, row in enumerate(rows)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if aug[i] >> j & 1)
        aug[j], aug[pivot] = aug[pivot], aug[j]
        for i in range(n):
            if i != j and aug[i] >> j & 1:
                aug[i] ^= aug[j]
    return [value >> n for value in aug]


def check(m, xi, rng):
    n = len(m)
    pairs = [(i, j) for i, j in enumerate(m) if i < j]
    k = len(pairs)
    edge = {i: e for e, pair in enumerate(pairs) for i in pair}
    f = [(m[i] + 1) % n for i in range(n)]
    roots = set()
    reordered = list(f)
    for cyc in cycles(f):
        h = rng.randrange(len(cyc))
        seq = cyc[h:] + cyc[:h]
        roots.add(seq[0])
        out = [i for i in reversed(seq) if xi[i]] + [i for i in seq if not xi[i]]
        for i, j in zip(out, out[1:] + out[:1]):
            reordered[i] = j
    planar = k + len(cycles(reordered)) + len(cycles(mul(m, reordered))) == n + 2

    # A signed nonzero integer identifies a chord end; each zero is a fresh fixed site.
    lists = [[] for _ in m]
    for e, (i, j) in enumerate(pairs):
        first = [4 * e + h + 1 for h in range(4)]
        for site, active in ((i, first), (j, [-a for a in reversed(first)])):
            if site in roots:
                lists[site].append(0)
            for h, a in enumerate(active):
                lists[site].append(a)
                if h < 3 and (h != 0 or xi[site]):
                    lists[site].append(0)
    word = [a for seq in lists for a in seq]
    position = {a: i for i, a in enumerate(word) if a}
    large_m = tuple(position[-a] if a else i for i, a in enumerate(word))
    l = tuple(range(1, len(word))) + (0,)
    z = mul(large_m, l)
    y = mul(l, mul(large_m, inverse(l)))
    passes = len(cycles(z)) + len(cycles(mul(y, z))) == 4 * k + 2
    assert passes == planar

    internal = [[int(i == j) for j in range(4 * k)] for i in range(4 * k)]
    for seq in lists:
        for a, b in pairwise(seq):
            if a and b:
                internal[abs(a) - 1][abs(b) - 1] += 1 if a * b > 0 else -1
    for e, (i, j) in enumerate(pairs):
        first = 4 * e
        for a in range(4):
            for b in range(4):
                expect = int(a == b)
                expect += int((a, b) == (0, 1) and not xi[i])
                expect += int((a, b) == (3, 2) and not xi[j])
                assert internal[first + a][first + b] == expect

    rows = [1 << i for i in range(4 * k)]
    for a, b in zip(word, word[1:] + word[:1]):
        if a and b:
            rows[abs(a) - 1] ^= 1 << (abs(b) - 1)
    hinv = binary_inverse(rows)
    for e in range(k):
        rhs = 15 << (4 * e)
        actual = [(row & rhs).bit_count() % 2 for row in hinv]
        x = []
        for i in range(n):
            bit = 0
            while True:
                bit ^= int(edge[i] == e and xi[i])
                i = f[i]
                if i in roots:
                    break
            x.append(bit)
        for j, (a, b) in enumerate(pairs):
            assert sum(actual[4 * j : 4 * j + 4]) % 2 == x[a] ^ x[b]


def main():
    rng = Random(1815)
    count = 0
    for n in range(2, 48, 2):
        for _ in range(12):
            names = list(range(n))
            rng.shuffle(names)
            m = list(range(n))
            for i, j in zip(names[::2], names[1::2]):
                m[i], m[j] = j, i
            for xi in ([0] * n, [1] * n, [rng.randrange(2) for _ in m]):
                check(m, xi, rng)
                count += 1
    print(f"{count} signed block, inverse response and planar rotation checks")


if __name__ == "__main__":
    main()
