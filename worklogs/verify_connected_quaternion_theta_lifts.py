"""Certify the rank-two quotient in the two-sheet connected quaternion seed."""

from verify_balanced_quaternion_free_basis import (
    PIVOTS, inverse, reconstruct, reduce_word, substitute,
)


ACTIVE = {1, 4, 6, 9, 13, 16, 18, 21}
PIVOT = (
    (1, 18), (7, 20), (9, 4), (13, 6), (14, 23), (21, 8), (22, 25),
    (24, 9), (25, 26), (27, 11), (30, 12), (31, 29), (37, 15), (43, 16),
    (44, 33), (45, 17), (46, 34), (3, 1), (26, 10), (36, 14), (4, 19),
    (5, 5), (40, 22), (20, 27), (15, 7), (35, 28), (8, 3), (39, 21),
    (11, 24), (16, 13), (19, 31),
)


def cyclically_reduce(word):
    lo, hi = 0, len(word)
    while hi - lo > 1 and word[lo] == -word[hi - 1]:
        lo += 1
        hi -= 1
    return word[lo:hi]


def seed_returns():
    basis = sorted(j for j, _ in PIVOTS)
    basis_pos = {j: i for i, j in enumerate(basis)}

    def trace(start, word):
        site = start
        chronological = []
        for token in reversed(word):
            j = abs(token) - 25
            next_site = site ^ int(j in ACTIVE)
            source = site if token > 0 else next_site
            edge = 1 + 17 * source + basis_pos[j]
            if edge != 2:  # The first basis loop that swaps sheets, based at sheet 0.
                chronological.append(edge if token > 0 else -edge)
            site = next_site
        return site, chronological

    rows = reconstruct()
    lifted = []
    packet = []
    for h in range(8):
        u, v, w = rows[3 * h:3 * h + 3]
        for word in (u, v, w, reduce_word(u + w + v)):
            end, first = trace(0, word)
            end1, second = trace(1, word)
            assert end != end1
            loops = (first, second) if end == 0 else (first + second,)
            for loop in loops:
                # Reverse chronological order to keep the native left-action words.
                lifted.append(reduce_word(reversed(loop)))
                packet.append(h)
        assert len(lifted) == 6 * (h + 1)
    return lifted, packet


def verify():
    rows, packet = seed_returns()
    killed = set()
    free = set(range(1, 35)) - {2}
    for j, edge in PIVOT:
        assert j not in killed and edge in free
        # A relator about to be killed can be cyclically reduced without
        # altering its normal closure. Other based words retain their basings.
        word = cyclically_reduce(rows[j])
        assert sum(abs(t) == edge for t in word) == 1
        index = next(i for i, t in enumerate(word) if abs(t) == edge)
        replacement = inverse(word[:index]) + inverse(word[index + 1:])
        if word[index] < 0:
            replacement = inverse(replacement)
        rows = [substitute(w, edge, replacement) for w in rows]
        killed.add(j)
        free.remove(edge)
    assert free == {30, 32}
    assert all(rows[j] == [] for j in killed)
    kept = [j for j in range(48) if j not in killed]
    assert kept == [0, 2, 6, 10, 12, 17, 18, 23, 28, 29, 32, 33, 34, 38, 41, 42, 47]
    reduced = [cyclically_reduce(w) for w in rows]
    for j in kept:
        if j == 33:
            assert reduced[j] in ([-30, 32], [32, -30])
        elif j == 34:
            assert reduced[j] == [30]
        else:
            assert reduced[j] in ([-32], [32])
    assert [sum(packet[j] == h for j in kept) for h in range(8)] == [2, 2, 2, 2, 2, 3, 2, 2]
    assert packet[33] == packet[34] == 5


if __name__ == "__main__":
    verify()
    print("The 31 Tietze eliminations leave 15 A cycles, one B cycle, and one AB^-1 cycle.")
