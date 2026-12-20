"""Solve for all compatible copy assignments on a path from one Euler circuit."""

from itertools import product
from random import Random

from verify_cross_cycle_label_exchanges import reduced_group, s3_homs
from verify_modular_edge_phases import rank
from verify_residue_complements import cycles, inv, mul
from verify_reversing_the_poles import back
from verify_three_active_roles import ids


def toggle(s, sites):
    q = list(s)
    for i in sites:
        q[2 * i], q[2 * i + 1] = q[2 * i + 1], q[2 * i]
    return tuple(q)


def solutions(s, pairs, deleted, order):
    """Return a base solution and disjoint optional flips, or None."""
    m = len(s) // 2
    tour = s
    change = [0] * m
    for i in order:
        if ids(tour)[2 * i] != ids(tour)[2 * i + 1]:
            tour = toggle(tour, [i])
            change[i] = 1
    if len(cycles(tour)) != 1:
        return None
    edges = [[] for _ in range(m + 1)]

    def join(i, j, parity):
        edges[i].append((j, parity))
        edges[j].append((i, parity))

    seen = set()
    first = {}
    for pos, x in enumerate(cycles(tour)[0]):
        i = x // 2
        if i not in seen:
            first[i] = pos
            seen.add(i)
            continue
        seen.remove(i)
        for j in seen:
            if first[j] > first[i]:
                join(i, j, 1)
    for i, j in pairs:
        if (i, j) == deleted:
            join(m, i, change[i])
            join(m, j, change[j])
        else:
            join(i, j, change[i] ^ change[j])
    bit = {}
    flips = []
    for root in range(m, -1, -1):
        if root in bit:
            continue
        bit[root] = 0
        queue = [root]
        for i in queue:
            for j, r in edges[i]:
                if j not in bit:
                    bit[j] = bit[i] ^ r
                    queue.append(j)
                elif bit[j] != bit[i] ^ r:
                    return None
        if root != m:
            flips.append(queue)
    return toggle(tour, [i for i in range(m) if bit[i]]), flips


def expand(base, options):
    for mask in product([0, 1], repeat=len(options)):
        yield toggle(
            base,
            [
                i
                for flag, items in zip(mask, options, strict=True)
                if flag
                for i in items
            ],
        )


def trial(m, pairs, deleted, rng):
    labels = set(range(m))
    singles = sorted(labels - {j for pair in pairs for j in pair})
    choices = [[j] for j in singles] + [list(pair) for pair in pairs if pair != deleted]
    u = tuple(i ^ 1 for i in range(2 * m))
    v = (0,) + tuple(((i - 1) ^ 1) + 1 for i in range(1, 2 * m - 1)) + (2 * m - 1,)
    rows = [(2 * i, 2 * i + 1) for i in singles]
    for i, j in pairs:
        rows.append((2 * i, 2 * j))
        if (i, j) != deleted:
            rows.append((2 * i + 1, 2 * j + 1))
    rng.shuffle(rows)
    a, b = deleted
    ends = [2 * a + 1, 2 * b + 1]
    rng.shuffle(ends)
    si = [ends[0]]
    direct = []
    words = []
    lookup = {pair: i + 1 for i, pair in enumerate(pairs)}
    for k, (x, y) in enumerate(rows):
        if rng.randrange(2):
            x, y = y, x
        si.extend([x, y])
        i, j = x // 2, y // 2
        pair = min(i, j), max(i, j)
        w = tuple(range(pair[0] + 1, pair[1] + 1))
        direct.append((-(k + 1),) + (w if i < j else back(w)))
        words.append(() if i == j else (lookup[pair] * (1 if i < j else -1),))
    si.append(ends[1])
    s = inv(tuple(si))
    small = [(-lookup[i, j],) + sum(words[i:j], ()) for i, j in pairs]
    assert m - 1 - rank(direct) == len(pairs) - rank(small)
    if m <= 8:
        assert s3_homs(*reduced_group(m - 1, direct)) == s3_homs(
            *reduced_group(len(pairs), small)
        )
    order = rng.sample(range(m), m)
    ans = solutions(s, pairs, deleted, order)
    actual = set(expand(*ans)) if ans else set()
    valid = set()
    for f in expand(s, choices):
        assert mul(inv(f), v, f) == mul(inv(s), v, s)
        if (
            len(set(ids(u, f))) == 1
            and len(cycles(f)) + len(cycles(mul(u, f))) == m + 2
        ):
            valid.add(f)
    assert valid == actual
    return len(actual)


def main():
    rng = Random(981352)
    counts = set()
    for m, pairs in [
        (5, [(0, 3), (1, 2)]),
        (7, [(1, 6), (2, 3), (4, 5)]),
        (10, [(0, 3), (1, 2), (5, 8), (6, 7)]),
    ]:
        for _ in range(200):
            counts.add(trial(m, pairs, pairs[1], rng))
    assert 0 in counts and max(counts) > 1
    print(
        "Verified interlacement against copy choices and both interval presentations."
    )


if __name__ == "__main__":
    main()
