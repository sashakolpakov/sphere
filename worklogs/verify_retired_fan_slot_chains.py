"""Check the relative tower-slot retirement with arbitrary left and right rim changes."""

from collections import Counter
from itertools import combinations, product

from verify_distinct_pole_seam import ball


def outer(cells):
    counts = Counter(frozenset(face) for cell in cells for face in combinations(cell, 3))
    assert max(counts.values()) <= 2
    return {face for face, n in counts.items() if n == 1}


def relative_chains(changes):
    pole = [("pole", j) for j in range(len(changes) + 2)]
    left, right, slot = ("left", 0), ("right", 0), "reserved"
    before, after = [], [(pole[0], left, slot, right)]
    jumps = 0
    for j, (p, q) in enumerate(zip(pole, pole[1:])):
        before.extend(((p, q, left, slot), (p, q, slot, right)))
        after.append((p, q, left, right))
        if j == len(changes):
            break
        if changes[j] & 1:
            fresh = ("left", j + 1)
            before.append((q, slot, left, fresh))
            after.extend(((q, right, left, fresh), (slot, right, left, fresh)))
            left = fresh
            jumps += 1
        if changes[j] & 2:
            fresh = ("right", j + 1)
            before.append((q, slot, right, fresh))
            after.extend(((q, left, right, fresh), (slot, left, right, fresh)))
            right = fresh
            jumps += 1
    after.append((pole[-1], left, slot, right))
    assert outer(before) == outer(after)
    assert len(after) - len(before) == 2 + jumps - (len(pole) - 1)
    return before, after


if __name__ == '__main__':
    count = native = 0
    for h in range(1, 7):
        for changes in product(range(4), repeat=h - 1):
            before, after = relative_chains(changes)
            if h <= 3 or changes == tuple((j + h) % 4 for j in range(h - 1)):
                ball(before)
                ball(after)
                native += 1
            count += 1
    print(f'{count} matching-boundary chain pairs; {2*native} native three-ball checks')
