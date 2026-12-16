"""Compute one key's exact augmented charges using only a guarded spatial path."""

from bisect import bisect_right
from itertools import groupby, product
from random import Random

from verify_uncut_register_record_cost import record_cost, run_step


def reduce_repeats(seq):
    return tuple(key for key, _ in groupby(seq))


def levels(height, key):
    if height < 0 or not 0 <= key < 2**height:
        raise ValueError("invalid height or key")
    lo, hi = 0, 2**height
    path, bands = [], [(key, key+1)]
    while hi - lo > 1:
        mid = (lo+hi)//2
        path.append((lo, mid, hi))
        if key < mid:
            bands.append((mid, hi))
            hi = mid
        else:
            bands.append((lo, mid))
            lo = mid
    bands.sort()
    result = []
    for depth, (lo, mid, hi) in enumerate(path):
        guards = height - depth
        starts = []
        for a, b in bands:
            if lo <= a < hi:
                if b-a <= 2*guards+1:
                    starts.extend(range(a, b))
                else:
                    starts.extend(range(a, a+guards+1))
                    starts.extend(range(b-guards, b))
        result.append((tuple(starts), starts.index(mid), starts.index(key)))
    return result


def at_key(word, step, split, target):
    switches = sum(y == target and (x < split) != (y < split) for x, y in zip(word, word[1:]))
    records = 0
    for i, mark in enumerate(step.indicators):
        if mark is not None:
            hit = word[i+1] if mark.direction == 'prefix' else word[i]
            records += (hit == target)
    return switches, records


def local_charge(word, height, key, audit=False):
    layout = levels(height, key)
    if not layout:
        return 0, 0
    first = layout[0][0]
    seq = reduce_repeats(bisect_right(first, k)-1 for k in word)
    if audit:
        actual = tuple(word)
    switches = records = 0
    for d, (starts, split, target) in enumerate(layout):
        step = run_step(seq, split)
        side = int(target >= split)
        s, r = at_key(seq, step, split, target)
        switches += s
        records += r
        if audit:
            original = run_step(actual, starts[split])
            assert (s, r) == at_key(actual, original, starts[split], key)
            actual = original.children[side]
        if d+1 < len(layout):
            dest = layout[d+1][0]
            project = {i: bisect_right(dest, x)-1 for i, x in enumerate(starts)}
            seq = reduce_repeats(project[x] for x in step.children[side])
            if audit:
                assert seq == reduce_repeats(bisect_right(dest, x)-1 for x in actual)
    return switches, records


def balanced(lo, hi):
    if hi-lo == 1:
        return lo
    mid = (lo+hi)//2
    return balanced(lo, mid), balanced(mid, hi)


def check():
    # A width-two fine bookend can have width one after unguarded compression.
    w = (8, 4, 0, 6, 8)
    colour = lambda k: sum(k >= left for left in (2, 6, 8))
    fine = run_step(w, 8).children[0]
    coarse = run_step(tuple(map(colour, w)), 3).children[0]
    assert reduce_repeats(map(colour, fine)) != reduce_repeats(coarse)
    rng = Random(2943)
    checked = 0
    for h in range(1, 8):
        g = 2**h
        tree = balanced(0, g)
        words = list(product(range(g), repeat=4)) if h <= 3 else []
        for _ in range(20):
            words.append(tuple(rng.randrange(g) for _ in range(4*g)))
        for word in words:
            local = [local_charge(word, h, k, audit=True) for k in set(word)]
            expected = record_cost(word, tree)
            assert sum(s for s, _ in local) == expected.switches
            assert sum(r for _, r in local) == expected.records
            checked += 1
    h = 20
    for _ in range(10):
        c = rng.randrange(2**h)
        word = tuple(c if i % 5 == 0 else rng.randrange(2**h) for i in range(256))
        local_charge(word, h, c, audit=True)
        assert len(levels(h, c)[0][0]) <= (2*h+1)*(h+1)
    print(f"Compared all charged keys on {checked} words, plus traced paths at height 20.")


if __name__ == '__main__':
    check()
