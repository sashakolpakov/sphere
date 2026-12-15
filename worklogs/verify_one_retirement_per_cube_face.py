"""Round-trip the binary register construction and the alternating square archive."""

from itertools import permutations, product
from math import factorial
from random import Random


def reporters(d):
    even = sum(1 << i for i in range(0, d, 2))
    odd = (1 << d) - 1 - even
    return {
        x for x in range(1 << d)
        if (x & even).bit_count() % 2 == (x & odd).bit_count() % 2 == 0
    }


def weld(d, prescriptions):
    sites = range(1 << d)
    rows = {
        x: [(label, label) for label in range(d)]
        for x in sites if x % 2 == 0
    }
    archive = {x: {} for x in sites}
    rank_history = []

    def retire(x, y, axis, pair):
        for owner, label in zip((x, y), pair, strict=True):
            assert label not in archive[owner].values()
            archive[owner][axis] = label

    for j in range(1, d):
        old, new = 1 << (j - 1), 1 << j
        daughters = {}
        for x in sites:
            if x & (old | new):
                continue
            face = (x, x | old, x | new, x | old | new)
            r, = set(face) & prescriptions.keys()
            row = rows[r & ~old]
            rank, = [
                i for i, pair in enumerate(row)
                if pair[bool(r & old)] == prescriptions[r][j - 1]
            ]
            rank_history.append(rank)
            a, b = rows[x].copy(), rows[x | new].copy()
            retire(x, x | old, j - 1, a.pop(rank))
            retire(x | new, x | new | old, j - 1, b.pop(rank))
            for side in (0, 1):
                daughters[x | side * old] = [
                    (left[side], right[side])
                    for left, right in zip(a, b, strict=True)
                ]
        rows = daughters
    for x, (last,) in rows.items():
        retire(x, x | (1 << (d - 1)), d - 1, last)
    assert all(sorted(row.values()) == list(range(d)) for row in archive.values())
    assert all(tuple(archive[r].values()) == tuple(p) for r, p in prescriptions.items())
    return tuple(rank_history)


def check_cycles(d, rng):
    target = {}
    squares = set()
    for r in reporters(d):
        even = list(range(0, d, 2))
        odd = list(range(1, d, 2))
        rng.shuffle(even)
        rng.shuffle(odd)
        order = [i for pair in zip(even, odd, strict=True) for i in pair]
        turns = {tuple(sorted(pair)) for pair in zip(order, order[1:] + order[:1])}
        assert len(turns) == d
        target[r] = turns
        for i, j in turns:
            squares.add((r & ~(1 << i | 1 << j), i, j))
    recovered = {r: set() for r in target}
    for x, i, j in squares:
        r, = {x, x ^ (1 << i), x ^ (1 << j), x ^ (1 << i) ^ (1 << j)} & target.keys()
        recovered[r].add((i, j))
    assert target == recovered


def main():
    rng = Random(271828)
    for d in (2, 3):
        r = sorted(reporters(d))
        all_histories = {
            weld(d, dict(zip(r, choices, strict=True)))
            for choices in product(permutations(range(d)), repeat=len(r))
        }
        assert len(all_histories) == factorial(d) ** len(r)
        print(f"d={d}: exhausted {len(all_histories)} histories")
    for d in range(4, 11):
        r = reporters(d)
        for _ in range(25):
            weld(d, {x: rng.sample(range(d), d) for x in sorted(r)})
            if d % 2 == 0:
                check_cycles(d, rng)
        print(f"d={d}: 25 full round trips with {len(r)} independent permutations")


if __name__ == "__main__":
    main()
