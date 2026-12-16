"""Decode projected visit directions after supplying boundary-run lengths."""

from itertools import groupby, permutations, product
from math import factorial


def path(size, leaf):
    nodes = []
    lo, hi = 0, size
    while hi - lo > 1:
        nodes.append((lo, hi))
        mid = (lo + hi) // 2
        if leaf < mid:
            hi = mid
        else:
            lo = mid
    return nodes


def records(size, word):
    nodes = {node for leaf in range(size) for node in path(size, leaf)}
    metadata = {}
    returning = extremal = True
    changes = 0
    for lo, hi in nodes:
        visits = [v for v in word if lo <= v < hi]
        mid = (lo + hi) // 2
        runs = [(side, list(run)) for side, run in
                groupby(visits, key=lambda v: v >= mid)]
        if not runs:
            continue
        changes += len(runs) - 1
        for right, run in runs[1:-1]:
            returning &= run[0] == run[-1]
            extremal &= run[0] == (min(run) if right else max(run))
        metadata[lo, hi] = len(visits), runs[0][0], len(runs[0][1]), len(runs[-1][1])
    return metadata, returning, extremal, changes


def encode(size, word):
    history = {}
    tokens = []
    for leaf in word:
        lo, hi = 0, size
        while hi - lo > 1 and (lo, hi) in history:
            old = history[lo, hi]
            direction = (leaf > old) - (leaf < old)
            tokens.append(direction)
            if not direction:
                break
            while True:
                mid = (lo + hi) // 2
                if (leaf < mid) != (old < mid):
                    lo, hi = (lo, mid) if leaf < mid else (mid, hi)
                    break
                lo, hi = (lo, mid) if leaf < mid else (mid, hi)
        for node in path(size, leaf):
            history[node] = leaf
    return tokens


def decode(size, length, metadata, tokens):
    tokens = iter(tokens)
    history = {}
    result = []
    for _ in range(length):
        lo, hi = 0, size
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if (lo, hi) not in history:
                right = metadata[lo, hi][1]
                lo, hi = (mid, hi) if right else (lo, mid)
                continue
            old = history[lo, hi][0]
            direction = next(tokens)
            if not direction:
                lo = old
                break
            while hi - lo > 1:
                mid = (lo + hi) // 2
                last, start, used = history[lo, hi]
                assert last == old
                total, _, first_len, last_len = metadata[lo, hi]
                if used <= first_len:
                    eligible = used == first_len and used < total
                elif used > total - last_len:
                    eligible = False
                else:
                    eligible = start == old
                if eligible and ((old < mid) == (direction > 0)):
                    lo, hi = (mid, hi) if direction > 0 else (lo, mid)
                    break
                lo, hi = (lo, mid) if old < mid else (mid, hi)
            else:
                raise AssertionError("no eligible divergence")
        result.append(lo)
        for node in path(size, lo):
            mid = sum(node) // 2
            last, start, used = history.get(node, (lo, lo, 0))
            if (lo < mid) != (last < mid):
                start = lo
            history[node] = lo, start, used + 1
    assert list(tokens) == []
    return tuple(result)


def check_comb_depths(word):
    keys = set(word)
    last = {x: i-len(word) for i, x in enumerate(word)}
    depths = 0
    for i, x in enumerate(word):
        active = keys
        while (root := max(active, key=last.get)) != x:
            depths += 1
            active = {v for v in active if (v < root) == (x < root)}
            active.discard(root)
        last[x] = i
    record_total = 0
    for j in keys:
        start = word.index(j)
        run = []
        for t in range(start+1, start+len(word)+1):
            x = word[t % len(word)]
            if x < j:
                run.append(x)
            elif x == j:
                for seq in (run, reversed(run)):
                    previous = -1
                    for y in seq:
                        if y > previous:
                            record_total += 1
                            previous = y
                run = []
    assert record_total == depths
    return depths


def check():
    checked = 0
    for size, length in ((2, 7), (3, 7), (4, 7), (5, 6), (8, 5)):
        for word in product(range(size), repeat=length):
            metadata, returning, extremal, changes = records(size, word)
            if returning and extremal:
                tokens = encode(size, word)
                assert sum(t != 0 for t in tokens) == changes
                assert len(tokens) <= length + changes
                assert decode(size, length, metadata, tokens) == word
                checked += 1
    for levels in range(2, 7):
        size = 2**levels
        leaves = tuple(2**i for i in range(levels))
        partitions = set()
        for order in permutations(leaves):
            word = [0]
            for leaf in leaves + order:
                word.extend((leaf, 0))
            _, returning, _, changes = records(size, word)
            assert returning and changes == 4 * levels
            first = {}
            partitions.add(tuple(first.setdefault(v, i) for i, v in enumerate(word)))
        assert len(partitions) == factorial(levels)
    for word in product(range(4), repeat=6):
        check_comb_depths(word)
    for levels in range(2, 12):
        assert check_comb_depths(tuple(range(levels))) == (levels+2)*(levels-1)//2
    print(f"Decoded {checked} extremal-return words and checked the star laps through 6 levels.")


if __name__ == "__main__":
    check()
