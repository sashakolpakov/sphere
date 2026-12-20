"""Two noncrossing systems of turns on a Hamilton cycle, without inactive sites."""

from random import Random

from verify_fixed_noncrossing_mother import (
    canonical,
    relations,
    step,
)
from verify_fixed_noncrossing_mother import cycles as count
from verify_shift_four_plane_pairs import pairing, signed


def stages(d, order, subset):
    active = []
    for i in order:
        active.extend([i, d[i]])
        active.sort()
        successor = dict(zip(active, active[1:] + active[:1]))
        pending = set(active)
        while pending:
            j = min(pending)
            row = []
            while j in pending:
                row.append(j)
                pending.remove(j)
                j = successor[d[j]]
            if subset(row):
                yield row


def native(d, upper, lower):
    n = len(d)
    c = signed(d)
    ring = list(stages(d, [i for i in range(n) if i < d[i]], lambda z: True))
    # At the full matching the cycles use D followed by numerical successor.
    register = []
    while sum(map(len, register)) < n:
        register.append(ring.pop())
    turns = {}
    match = {}
    rot = {}
    letter = {}
    inputs = {j: [[], [], []] for j in range(n)}
    outputs = {j: [[], [], []] for j in range(n)}
    expected = []
    for k, rows in enumerate((register, upper, lower)):
        for row in rows:
            expected.append([c[i] for i in row])
            slots = []
            for i in row:
                a = len(match)
                step(match, a, a + 1)
                inputs[i][k].append(a)
                outputs[d[i]][k].append(a + 1)
                letter[a] = c[i]
                letter[a + 1] = -c[i]
                slots.append(a)
            for j, l in zip(slots, slots[1:] + slots[:1]):
                step(turns, j + 1, l)
    for i in range(n):
        a = inputs[i]
        b = outputs[i]
        seq = a[0] + a[1][::-1] + b[1] + b[0] + b[2][::-1] + a[2]
        rot.update(zip(seq, seq[1:] + seq[:1]))
    assert all(match[rot[match[rot[j]]]] == j for j in match)
    assert (
        count(rot) + count(turns) + count({j: rot[turns[j]] for j in rot})
        == len(rot) + 2
    )
    assert sorted(map(canonical, relations(match, turns, letter))) == sorted(
        map(canonical, expected)
    )
    return expected


def main():
    rng = Random(949)
    for m in (1, 2, 3, 6, 9, 15):
        for _ in range(10):
            d = pairing(m, rng)
            order = [i for i, j in enumerate(d) if i < j]

            def side(d=d, order=order):
                rng.shuffle(order)
                return list(stages(d, order, lambda _: rng.randrange(2)))

            native(d, side(), side())
    print(
        "Verified the two turn systems, opposite rotations, registration and signed relators."
    )


if __name__ == "__main__":
    main()
