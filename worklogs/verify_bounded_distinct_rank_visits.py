"""Encode and decode the distinct-rank word family from past projected histories."""
from collections import Counter
from itertools import groupby, product
from random import Random

from verify_returning_visit_entropy import path


def distinct(items, cap):
    return tuple(dict.fromkeys(items))[:cap]


def initialize(size, word, cap):
    data = {}
    qualifies = True
    switches = 0
    for v in {node for key in range(size) for node in path(size, key)}:
        lo, hi = v
        mid = (lo + hi) // 2
        seq = [key for key in word if lo <= key < hi]
        if not seq:
            continue
        runs = [(right, list(segment)) for right, segment in
                groupby(seq, key=lambda key: key >= mid)]
        switches += len(runs) - 1
        data[v] = (runs[0][0], len(seq), len(runs[0][1]), len(runs[-1][1]))
        for right, run in runs[1:-1]:
            extreme = (min if right else max)(run)
            qualifies &= extreme in distinct(run, cap) and extreme in distinct(reversed(run), cap)
    return data, qualifies, switches


def candidates(node, direction, cap, history, data):
    lo, hi = node
    old_cache = None
    while hi-lo > 1:
        v = (lo, hi)
        mid = (lo + hi) // 2
        seq = history[v]
        right = seq[-1] >= mid
        run = []
        for key in reversed(seq):
            if (key >= mid) != right:
                break
            run.append(key)
        cache = distinct(reversed(seq), cap)
        if cache != old_cache:
            yield 'cache', cache
            mature_seen = False
        old_cache = cache
        _, total, first_len, last_len = data[v]
        if right == (direction < 0):
            eligible = False
            if len(seq) <= first_len:
                eligible = len(seq) == first_len and len(seq) < total
            elif len(seq) <= total - last_len:
                if len(set(run)) < cap:
                    eligible = True
                else:
                    extreme = min if right else max
                    facing = extreme(distinct(reversed(run), cap))
                    if not mature_seen and facing == extreme(cache):
                        eligible = mature_seen = True
            if eligible:
                yield 'diverge', ((lo, mid) if right else (mid, hi))
        lo, hi = (mid, hi) if right else (lo, mid)


def process(size, n, data, cap, *, word=None, code=None):
    history = {v: [] for v in data}
    encoding = word is not None
    if encoding:
        code = []
    stream = iter(code)
    result = []
    indices = []
    for i in range(n):
        target = word[i] if encoding else None
        lo, hi = 0, size
        while hi-lo > 1:
            v = lo, hi
            mid = (lo + hi) // 2
            seq = history[v]
            if not seq:
                lo, hi = (mid, hi) if data[v][0] else (lo, mid)
                continue
            if encoding:
                d = int(target > seq[-1]) - int(target < seq[-1])
                code.append(d)
            else:
                d = next(stream)
            if d == 0:
                lo = seq[-1]
                break
            events = list(candidates(v, d, cap, history, data))
            if encoding:
                for j, (kind, value) in enumerate(events):
                    if ((kind == 'cache' and target in value) or
                            (kind == 'diverge' and value[0] <= target < value[1])):
                        break
                else:
                    raise AssertionError((word, i, v, d, events))
                code.append(j)
            else:
                j = next(stream)
            indices.append(j+1)
            kind, value = events[j]
            if kind == 'cache':
                if encoding:
                    code.append(value.index(target))
                    lo = target
                else:
                    lo = value[next(stream)]
                break
            lo, hi = value
        result.append(lo)
        for v in path(size, lo):
            history[v].append(lo)
    if encoding:
        assert tuple(result) == tuple(word)
        return code, indices
    assert list(stream) == []
    return tuple(result)


def check(size, word, cap):
    data, qualifies, switches = initialize(size, word, cap)
    if not qualifies:
        return False
    code, indices = process(size, len(word), data, cap, word=word)
    assert process(size, len(word), data, cap, code=code) == tuple(word)
    assert len(indices) <= len(word) + switches
    assert sum(indices) <= 3*(len(word) + switches + cap*(switches + size))
    return True


if __name__ == '__main__':
    counts = Counter()
    for g, n in ((3,6), (4,6), (5,5)):
        for w in product(range(g), repeat=n):
            for b in range(1,4):
                counts[b] += check(g,w,b)
    rng = Random(301)
    for g in (8,13,17):
        for _ in range(30):
            w = [rng.randrange(g) for _ in range(5*g)]
            for b in (2,4,g):
                counts[b] += check(g,w,b)
    print('Exact distinct-rank round trips by rank bound', dict(counts))
