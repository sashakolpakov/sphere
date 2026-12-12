"""Check matched macro edges, singleton fine cables and decoding after row omission."""

from collections import Counter, defaultdict
from random import Random

from verify_whole_register_owner_shear import decode


def check(height, width, rng):
    rows = width // 4
    groups = []
    for chart in range(1 << height):
        slope = chart.bit_count() % 2
        group = {}
        for i in range(width):
            indices = [(r + slope * i) % width for r in range(width)]
            group[i, ()] = [((chart, 0, j), (chart, 1, j)) for j in indices]
        groups.append(group)
    observed, decisions = set(), {}
    for t in range(height):
        new_groups = []
        for parent, (left, right) in enumerate(zip(groups[::2], groups[1::2])):
            next_group = {}
            used = defaultdict(lambda: (set(), set()))
            for (i, word), lhs in left.items():
                rhs = right[i, word]
                if t:
                    good = [r for r in range(width) if None not in (*lhs[r], *rhs[r])]
                    if i < rows:
                        evens, odds = used[word]
                        good = [r for r in good if r not in evens and (r + i) % width not in odds]
                        assert len(good) >= width - 4 * t - 2 * i
                        r = rng.choice(good)
                        evens.add(r)
                        odds.add((r + i) % width)
                        decisions[t, parent, i, word] = r
                        for donor in (lhs, rhs):
                            observed.add(tuple(sorted(donor[r])))
                    else:
                        r = good[0]
                    lhs[r] = rhs[r] = (None, None)
                for bank in (0, 1):
                    next_group[i, (*word, bank)] = [(a[bank], b[bank]) for a, b in zip(lhs, rhs)]
            new_groups.append(next_group)
        groups = new_groups

    assert decode(observed, height, width) == decisions
    macro = defaultdict(list)
    occupied = set()
    load = Counter()
    odd_bins = width // height
    for a, b in observed:
        even, odd = (b, a) if a[0].bit_count() % 2 else (a, b)
        e = (even[:2], odd[:2])
        macro[e].append((even[2], odd[2]))
        odd_bin = odd[2] * odd_bins // width
        slot = (e, even[2], odd_bin)
        assert slot not in occupied
        occupied.add(slot)
        load[odd[:2], odd_bin] += 1
    assert len(macro) == (1 << height) * (height - 1)
    for edges in macro.values():
        even, odd = zip(*edges)
        assert rows == len(edges) == len(set(even)) == len(set(odd))
    assert max(load.values()) <= (height - 1) * ((width + odd_bins - 1) // odd_bins)


if __name__ == "__main__":
    rng = Random(403)
    for height, width in ((2, 37), (3, 49), (4, 64)):
        for _ in range(4):
            check(height, width, rng)
    print("Verified exact restricted observations and fine cable loads on 12 histories.")
