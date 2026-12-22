"""Check quotient ranks and tournament residuals for the involution mother."""

from collections import Counter
from random import Random

from verify_binary_four_return_rank import rank
from verify_three_return_cut_spaces import mask
from verify_tree_chord_mother import colours, crossed
from verify_two_hub_rotations import orbs


def parity(u, v):
    return (u & v).bit_count() % 2


def compare(D, u, v):
    return sum(parity(d, v) for i, d in enumerate(D) if u >> i & 1) % 2


def gram(D, S):
    return [mask(j for j, v in enumerate(S) if compare(D, u, v)) for u in S]


def blocks(x, y):
    return [mask(i for i in C) for C in orbs(x, y)]


def clear(D, groups, matching):
    W = D.copy()
    while True:
        pivot = next(((u, v) for u in groups for v in groups if compare(W, u, v)), None)
        if pivot is None:
            break
        u, v = pivot
        a, b = (mask(i for i, d in enumerate(W) if parity(d, w)) for w in (u, v))
        W = [
            d ^ (b if a >> i & 1 else 0) ^ (a if b >> i & 1 else 0)
            for i, d in enumerate(W)
        ]
    for i in range(len(D)):
        assert all((W[i] >> j ^ W[j] >> i) & 1 for j in range(i))
    return rank(gram(W, matching))


def sample(m, rng, stats):
    C = [2, 3, 0, 1]
    while len(C) < 2 * m:
        i = rng.randrange(len(C))

        def shift(x, i=i):
            return x + (x > i) * 2 + (x == i)

        nxt = [None] * (len(C) + 2)
        for j, k in enumerate(C):
            nxt[shift(j)] = shift(k)
        nxt[i] = i + 2
        nxt[i + 2] = i
        C = nxt
    assert crossed(C)
    A = [i ^ 1 for i in range(2 * m)]
    B = [(i + 1 if i % 2 else i - 1) % (2 * m) for i in range(2 * m)]
    bits = [colours(G, H) for G, H in ((A, B), (A, C), (B, C))]
    pat = [sum(b[i] << j for j, b in enumerate(bits)) for i in range(2 * m)]
    D = [
        mask(j for j in range(2 * m) if j > i or (i == j and i % 2 == 0))
        for i in range(2 * m)
    ]
    chords = [(i, k) for i, k in enumerate(C) if i < k]
    lap = []
    for i, (s, t) in enumerate(chords):
        adj = [j for j, (u, v) in enumerate(chords) if (s < u < t) ^ (s < v < t)]
        lap.append(mask(adj) ^ ((len(adj) % 2) << i))
    assert lap == gram(D, [mask(p) for p in chords])
    M = [None] * (2 * m)
    for p in range(4):
        x = [i for i, k in enumerate(pat) if k == p]
        y = [i for i, k in enumerate(pat) if k == 7 - p]
        if len(x) != len(y):
            return
        rng.shuffle(y)
        for i, j in zip(x, y):
            M[i] = j
            M[j] = i
    X, Y, Z = [blocks(h, M) for h in (A, B, C)]
    pairs = blocks(M, M)
    r = rank(gram(D, pairs))
    assert r == m + 1 - len(X) - len(Y)
    assert (r == rank(gram(D, Z))) == (rank(X + Y + Z) == m)
    assert all(compare(D, u, w) == 0 for u in X + Y for w in pairs)
    stats["tested"] += 1
    if rank(X + Y + Z) < m:
        stats["rejected"] += 1
        return
    while True:
        k = r - rank(gram(D, Z))
        assert clear(D, Z, pairs) == k
        stats["residual"] += k > 0
        if len(Z) == 1:
            break
        rng.shuffle(Z)
        u = Z.pop()
        Z[-1] ^= u


def main():
    rng = Random(453018)
    stats = Counter()
    for m in range(3, 20, 2):
        for _ in range(22):
            sample(m, rng, stats)
    assert stats["rejected"] and stats["residual"]
    print("Quotient and coarsening", stats)


if __name__ == "__main__":
    main()
