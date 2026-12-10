"""Check the periodic reduced router used for the actual offset braid.

Run: python3 -B worklogs/verify_radial_offset_routes.py

Standard library only. Checks integer lifts, exact crossing multiplicities,
offset priorities, repeated-target order and occupied-class rotations.
Mesh and isotopy claims are in
radial-braid-mesh-for-the-actual-offset-lift.md.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from itertools import pairwise, product
from random import Random


def block_intervals(h, q):
    ends = list(range(0, h, q))
    if len(ends) > 1 and h - ends[-1] < q:
        ends.pop()
    ends.append(h)
    blocks = list(pairwise(ends))
    assert all(q <= b - a < 2 * q for a, b in blocks)
    return blocks


def stable_target_sort(row, target, crossing):
    """MSB prefix partitions, recording each literal crossed source pair."""
    wanted = sorted(row, key=lambda x: (target(x), x))
    rank = {x: i for i, x in enumerate(wanted)}

    def recurse(values, low, high):
        if len(values) < 2:
            return values
        mid = (low + high) // 2
        lower = [x for x in values if rank[x] < mid]
        upper = [x for x in values if rank[x] >= mid]
        seen_upper = []
        for x in values:
            if rank[x] >= mid:
                seen_upper.append(x)
            else:
                for z in seen_upper:
                    assert z < x and target(z) > target(x)
                    crossing(z, x)
        return recurse(lower, low, mid) + recurse(upper, mid, high)

    result = recurse(list(row), 0, len(row))
    assert result == wanted
    return result


def check_class_windings(offsets):
    """Check both the packet permutation and every strand's integer lift."""
    h = len(offsets)
    for cut in {0, h // 2}:
        rotated = offsets[cut:] + offsets[:cut]
        classes = {}
        for v, offset in enumerate(rotated):
            classes.setdefault(offset, []).append(v)
        for offset, sources in classes.items():
            n = len(sources)
            wrapped = sum(v + offset >= h for v in sources)
            destinations = sorted(sources, key=lambda v: (v + offset) % h)
            target_rank = {v: i for i, v in enumerate(destinations)}
            for i, v in enumerate(sources):
                rank, winding = (i + wrapped) % n, (i + wrapped) // n
                assert target_rank[v] == rank
                assert winding == int(v + offset >= h)
                assert (v + offset) % h + winding * h == v + offset


def check(offsets, q):
    h = len(offsets)
    assert 2 <= q <= h and all(0 <= s < q for s in offsets)
    blocks = block_intervals(h, q)

    def target(x):
        return x + offsets[x % h]

    def normalize(x, y):
        assert x < y < x + h
        return x % h, y - x

    observed = Counter()

    def crossing(x, y):
        assert target(x) > target(y)
        assert offsets[x % h] - offsets[y % h] > y - x > 0
        observed[normalize(x, y)] += 1

    outgoing = []
    stayers = []
    for a, b in blocks:
        stay = [x for x in range(a, b) if target(x) < b]
        out = [x for x in range(a, b) if target(x) >= b]
        for x in out:
            for y in stay:
                if x < y:
                    crossing(x, y)
        outgoing.append(out)
        stayers.append(stay)

    active_total = 0
    for i, (a, b) in enumerate(blocks):
        previous = outgoing[i - 1]
        if i == 0:
            previous = [x - h for x in previous]
        row = previous + stayers[i]
        assert row == sorted(row)
        assert all(a <= target(x) < b for x in row)
        assert len(row) < 3 * q
        result = stable_target_sort(row, target, crossing)
        for x, y in pairwise(result):
            if target(x) == target(y):
                assert x < y and offsets[x % h] > offsets[y % h]

        # Sparse extraction retains this same source order on active strands.
        active = [x for x in row if offsets[x % h]]
        active_total += len(active)
        active_crossings = []
        stable_target_sort(
            active,
            target,
            lambda x, y, records=active_crossings: records.append((x, y)),
        )
        assert all(offsets[x % h] > offsets[y % h] for x, y in active_crossings)

    expected = Counter(
        normalize(x, y)
        for x in range(h)
        for y in range(x + 1, x + h)
        if target(x) > target(y)
    )
    assert observed == expected
    assert all(multiplicity == 1 for multiplicity in observed.values())
    assert active_total == sum(s > 0 for s in offsets)
    check_class_windings(offsets)
    return (
        any(target(x) >= h for x in range(h)),
        len({target(x) % h for x in range(h)}) < h,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-h", type=int, default=6)
    parser.add_argument("--samples", type=int, default=20)
    args = parser.parse_args()
    counts = Counter()

    def record(offsets, q):
        wrapped, repeated = check(offsets, q)
        counts["cases"] += 1
        counts["wrapped_cases"] += wrapped
        counts["repeated_target_cases"] += repeated

    for h in range(2, args.max_h + 1):
        for q in range(2, h + 1):
            for offsets in product(range(q), repeat=h):
                record(offsets, q)

    rng = Random(314159)
    for h in (7, 8, 15, 16, 31, 32, 63, 64, 127):
        for q in sorted({2, h, max(2, h // 3)}):
            for _ in range(args.samples):
                record(tuple(rng.randrange(q) for _ in range(h)), q)
    print(json.dumps({"status": "PASS", **counts}, sort_keys=True))


if __name__ == "__main__":
    main()
