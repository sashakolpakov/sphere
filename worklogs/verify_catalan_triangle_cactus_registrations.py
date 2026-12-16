"""Trace the mixed faces on fixed windmill donors for every branch permutation."""

from itertools import permutations
from math import comb

from verify_full_cycle_coset_matchings import binary_basis, noncrossing


def verify(permutation):
    m = len(permutation)
    rot = {v: [] for v in range(4 + 2 * m)}
    colours, owner = {}, {}

    def edge(v, w, blue):
        h = len(owner)
        owner[h], owner[h + 1] = v, w
        colours[h] = colours[h + 1] = blue
        return h, h + 1

    red = [edge(v, (v + 1) % 4, False) for v in range(4)]
    blue = [edge(v, (v + 1) % 4, True) for v in range(4)]
    for v in range(4):
        rot[v] = [red[v][0], red[v - 1][1], blue[v - 1][1], blue[v][0]]
    slots = [None] * (2 * m)
    for i, j in enumerate(permutation):
        p, q = 4 + 2 * i, 5 + 2 * i
        rp, rq, rs = edge(0, p, False), edge(0, q, False), edge(p, q, False)
        bp, bq, bs = edge(0, p, True), edge(0, q, True), edge(p, q, True)
        slots[2 * i], slots[2 * j + 1] = [rq[0], rp[0]], [bp[0], bq[0]]
        rot[p] = [rp[1], rs[0], bs[0], bp[1]]
        rot[q] = [rq[1], bq[1], bs[1], rs[1]]
    rot[0][1:1] = [h for pair in slots for h in pair]
    following = {}
    for row in rot.values():
        for h, j in zip(row, row[1:] + row[:1]):
            following[h ^ 1] = j
    words = []
    seen = set()
    square_digons, branch_digons = set(), set()
    for start in following:
        if start in seen:
            continue
        h = start
        face, word = [], []
        while h not in seen:
            seen.add(h)
            face.append(h)
            if colours[h]:
                word.extend([owner[h] + 1, -(owner[h ^ 1] + 1)])
            h = following[h]
        if len(face) == 2:
            ends = frozenset(owner[dart] for dart in face)
            if max(ends) < 4:
                square_digons.add(ends)
            elif min(ends) >= 4:
                branch_digons.add(ends)
        reduced = []
        for letter in word:
            if abs(letter) < 5:
                continue
            x = ((abs(letter) - 5) // 2 + 1) * (1 if letter > 0 else -1)
            if reduced and reduced[-1] == -x:
                reduced.pop()
            else:
                reduced.append(x)
        while len(reduced) >= 2 and reduced[0] == -reduced[-1]:
            reduced = reduced[1:-1]
        if reduced:
            words.append(reduced)
    assert len(square_digons) == 4
    assert branch_digons == {frozenset((4 + 2 * i, 5 + 2 * i)) for i in range(m)}
    linear = []
    for word in words:
        bits = 0
        for x in word:
            bits ^= 1 << (abs(x) - 1)
        linear.append(bits)
    success = noncrossing([tuple(sorted((2 * i, 2 * j + 1))) for i, j in enumerate(permutation)])
    assert (len(binary_basis(linear)) == m) == success
    if success:
        killed = set()
        while len(killed) < m:
            rows = [[abs(x) for x in word if abs(x) not in killed] for word in words]
            new = {row[0] for row in rows if len(row) == 1}
            assert new
            killed.update(new)
    return success


if __name__ == "__main__":
    for m in range(8):
        count = sum(verify(p) for p in permutations(range(m)))
        assert count == comb(2 * m, m) // (m + 1)
        print(m, count)
