#!/usr/bin/env python3
"""Verify the local group word and decode one-face matchings after sheet renaming."""

from math import factorial
from random import Random

from verify_paired_four_cycle_banks import compose, cycles, inverse, power


MARKER = ((0, 2), (1, 5), (3, 9), (4, 7), (6, 11), (8, 10))
GUARD = 96
PAYLOAD_START = 12 + GUARD


def matchings(sites):
    if not sites:
        yield ()
        return
    x, *rest = sites
    for i, y in enumerate(rest):
        for others in matchings(rest[:i] + rest[i + 1:]):
            yield ((x, y),) + others


def marked_pair(pairs):
    d = 12 + 2 * GUARD + 4 * len(pairs)
    gamma = tuple((i + 1) % d for i in range(d))
    pi = [None] * d
    chords = list(MARKER)
    for start in (12, d - GUARD):
        for i in range(start, start + GUARD, 4):
            chords.extend(((i, i + 2), (i + 1, i + 3)))
    for x, y in pairs:
        for phase in (0, 1):
            chords.append((PAYLOAD_START + 2*x + phase, PAYLOAD_START + 2*y + phase))
    for x, y in chords:
        pi[x], pi[y] = y, x
    return gamma, tuple(pi)


def marker_word(gamma, pi):
    t = inverse(gamma)
    w = compose(pi, compose(gamma, compose(pi, t)))
    v = compose(gamma, compose(w, t))
    return compose(w, compose(v, compose(inverse(w), inverse(v))))


def decode(gamma, pi):
    d = len(gamma)
    t = inverse(gamma)
    h = power(marker_word(gamma, pi), 35)
    support = {i for i in range(d) if h[i] != i}
    assert len(support) == 3
    head, = (i for i in support if t[i] not in support)
    origin = power(t, 6)[head]
    order = [origin]
    for _ in range(d - 1):
        order.append(gamma[order[-1]])
    assert gamma[order[-1]] == origin and len(set(order)) == d
    position = {x: i for i, x in enumerate(order)}
    pairs = []
    for j in range(PAYLOAD_START, d - GUARD, 2):
        mate = position[pi[order[j]]]
        assert position[pi[order[j + 1]]] == mate + 1
        if j < mate:
            pairs.append(((j - PAYLOAD_START) // 2, (mate - PAYLOAD_START) // 2))
    return tuple(pairs)


def verify():
    gamma, pi = marked_pair(())
    d = len(gamma)
    assert [c for c in cycles(marker_word(gamma, pi)) if len(c) > 1] == [
        [0, 3, 5, 10, 2, d-3, 15], [1, 14, 9, 4, 12], [6, 8, 7]]
    rng = Random(48015)
    for m in range(6):
        tested = 0
        for pairs in matchings(list(range(2*m))):
            gamma, pi = marked_pair(pairs)
            assert len(cycles(compose(gamma, pi))) == 1
            rename = list(range(len(gamma)))
            rng.shuffle(rename)
            restore = inverse(rename)
            def renamed(p):
                return compose(rename, compose(p, restore))
            assert decode(renamed(gamma), renamed(pi)) == pairs
            tested += 1
        assert tested == factorial(2*m) // (factorial(m) * 2**m)
        print(f"{m} chords: decoded all {tested} matchings after sheet renaming")


if __name__ == "__main__":
    verify()
