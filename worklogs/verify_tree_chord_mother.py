"""Test the tree of crossing chords directly against the one-involution mother."""

from collections import Counter
from itertools import combinations
from random import Random

from verify_binary_four_return_rank import rank
from verify_half_turn_group import actual
from verify_register_first_return import hom
from verify_residue_complements import cycles
from verify_two_hub_rotations import c, mul


def colours(g, h):
    bits = {}
    i = 0
    while i not in bits:
        bits[i] = 0
        bits[g[i]] = 1
        i = h[g[i]]
    assert len(bits) == len(g) and i == 0
    return tuple(bits[j] for j in range(len(g)))


def alternating(M, T, labels):
    free = set(range(len(M)))
    while free:
        i = min(free)
        row = []
        while i in free:
            row.append(labels[i])
            free.remove(i)
            free.remove(M[i])
            i = T[M[i]]
        yield row


def crossed(C):
    chords = [(i, j) for i, j in enumerate(C) if i < j]
    links = {i: set() for i in range(len(chords))}
    for (i, (a, b)), (j, (u, v)) in combinations(enumerate(chords), 2):
        if a < u < b < v:
            links[i].add(j)
            links[j].add(i)
    seen = {0}
    queue = [0]
    for i in queue:
        for j in links[i] - seen:
            seen.add(j)
            queue.append(j)
    return len(seen) == len(chords) and sum(map(len, links.values())) == len(C) - 2


def reduce_tree(C):
    while len(C) > 4:
        i = next(j for j in range(len(C)) if C[j] == (j + 2) % len(C))
        keep = [j for j in range(len(C)) if j not in (i, C[i])]
        C = tuple(keep.index(C[j]) for j in keep)
        assert crossed(C)
    assert C == (2, 3, 0, 1)


def sample(q, rng, stats):
    # End types 0,1 are outgoing, 2,3 incoming. A,B,C use xor 2,3,1.
    tree = {}
    free = list(range(4))
    part = [0]
    for v in range(1, q):
        x = free.pop(rng.randrange(len(free)))
        y = 4 * v + (rng.randrange(2) if x % 4 >= 2 else 2 + rng.randrange(2))
        tree[x] = y
        tree[y] = x
        free.extend(j for j in range(4 * v, 4 * v + 4) if j != y)
        part.append(1 - part[x // 4])

    def end(i, k):
        i ^= k
        while i in tree:
            i = tree[i] ^ k
        return i

    poles = [free[0]]
    while True:
        i = end(poles[-1], 2 if len(poles) % 2 else 3)
        if i == poles[0]:
            break
        assert i not in poles
        poles.append(i)
    assert len(poles) == len(free)
    A, B, C = [tuple(poles.index(end(i, k)) for i in poles) for k in (2, 3, 1)]
    assert crossed(C)
    reduce_tree(C)
    bits = [colours(g, h) for g, h in combinations((A, B, C), 2)]
    sig = [sum(b[i] for b in bits) % 2 for i in range(len(free))]
    assert all(
        sig[i] ^ sig[0] == part[x // 4] ^ part[poles[0] // 4]
        for i, x in enumerate(poles)
    )
    stats["trees"] += 1
    m = q + 1
    if sum(sig) != m:
        return
    assert m % 2
    stats["balanced"] += 1
    patterns = [sum((b[i] << j) for j, b in enumerate(bits)) for i in range(2 * m)]
    for strict in (True, False):
        M = [None] * (2 * m)
        for p in range(4 if strict else 1):
            left = [
                i for i in range(2 * m) if (patterns[i] == p if strict else sig[i] == 0)
            ]
            right = [
                i
                for i in range(2 * m)
                if (patterns[i] == 7 - p if strict else sig[i] == 1)
            ]
            assert len(left) == len(right)
            rng.shuffle(right)
            for i, j in zip(left, right):
                M[i], M[j] = j, i
        labels = [0] * (2 * m)
        for j, i in enumerate(k for k in range(2 * m) if k < M[k]):
            labels[i] = j + 1
            labels[M[i]] = -j - 1
        words = [row for T in (A, B, C) for row in alternating(M, T, labels)]
        full = rank([sum(1 << (abs(i) - 1) for i in row) for row in words]) == m
        if full:
            stats["full"] += 1
            assert all(patterns[i] ^ patterns[M[i]] == 7 for i in range(2 * m))
        if not strict:
            continue
        pi = tuple(A[M[i]] // 2 for i in range(0, 2 * m, 2))
        S = tuple((i + 1) % m for i in range(m))
        assert tuple(B[M[i]] // 2 for i in range(0, 2 * m, 2)) == mul(S, pi)
        assert len(words) == c(pi) + c(mul(S, pi)) + len(
            list(alternating(M, C, labels))
        )
        for i, j in enumerate(pi):
            assert bits[1][2 * i] == bits[1][2 * j]
            assert bits[2][2 * i] == bits[2][2 * S[j]]
        edge = tree | {poles[i]: poles[j] for i, j in enumerate(M)}
        v = tuple(
            2 * (edge[4 * (i // 2) + i % 2] // 4) + edge[4 * (i // 2) + i % 2] % 2
            for i in range(2 * q)
        )
        b = tuple(i ^ 1 for i in range(2 * q))
        assert all(len(r) % 2 == 0 for g in (v, mul(b, v)) for r in cycles(g))
        literal = actual(v, b, None)
        assert len(literal) == q - 1 + len(words)
        if q <= 8:
            nh = hom(m, words, {})
            assert nh == hom(2 * q, literal, {})
            stats["words"] += 1
            stats["nontrivial"] += nh > 1


def main():
    rng = Random(44451295)
    stats = Counter()
    for q in range(1, 21):
        for _ in range(37):
            sample(q, rng, stats)
    assert stats["nontrivial"] and stats["full"]
    print("Chord tree reduction and return words", stats)


if __name__ == "__main__":
    main()
