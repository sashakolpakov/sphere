"""An independently counted family with linearly many empty increasing pairs.

This audits the combinatorial construction and a supplied routing policy.
It is not a sphere-counting or asymptotic traffic certificate.
"""
from collections import defaultdict
from math import log
from random import Random


def packets(word, count, rng, blocked_before=frozenset(), blocked_after=frozenset()):
    mandatory = {i for i in range(1, len(word)) if word[i-1] > word[i]}
    blocked = {i for i in range(1, len(word))
               if word[i] in blocked_before or word[i-1] in blocked_after}
    assert not mandatory & blocked
    extra = count - 1 - len(mandatory)
    available = [i for i in range(1, len(word)) if i not in mandatory | blocked]
    assert 0 <= extra <= len(available)
    cuts = sorted(mandatory | set(rng.sample(available, extra)))
    ends = [0, *cuts, len(word)]
    return [word[a:b] for a, b in zip(ends, ends[1:])]


def generate(height, seed=1729, bounded=False):
    assert height >= 1
    base = (20 if bounded else 2)*height
    rng = Random(seed)

    def build(level):
        if level == 0:
            return list(range(base)), [0]*base, set(), set()
        left, left_levels, lb, la = build(level-1)
        right, right_levels, rb, ra = build(level-1)
        size, count = len(left), 2**level
        left_packets = packets(left, count, rng, lb, la)
        right_packets = packets(right, count, rng, rb, ra)
        shift = size+count
        before = lb | {x+shift for x in rb}
        after = la | {x+shift for x in ra}
        out = []
        for i, (a, b) in enumerate(zip(left_packets, right_packets)):
            out.extend(a)
            out.append(size+i)
            out.extend(x+shift for x in b)
            if bounded:
                assert a[-1] not in after and b[0]+shift not in before
                after.add(a[-1])
                before.add(b[0]+shift)
                before.add(size+i)
                after.add(size+i)
        return out, left_levels + [level]*count + right_levels, before, after

    word, levels, _, _ = build(height)
    assert len(word) == 2**height*(base+height)
    assert sorted(word) == list(range(len(word)))
    return word, levels


def decode(word, height, base=None):
    """Recover both child words and every extra cut from the ranked output."""
    if base is None:
        base = 2*height
    if height == 0:
        assert word == list(range(base))
        return ()
    size = 2**(height-1)*(base+height-1)
    count = 2**height
    assert len(word) == 2*size+count
    left, right, left_cuts, right_cuts = [], [], [], []
    p = 0
    for i in range(count):
        start = p
        while p < len(word) and word[p] < size:
            p += 1
        assert p > start and word[p] == size+i
        a = word[start:p]
        assert a == sorted(a)
        left.extend(a)
        p += 1
        start = p
        while p < len(word) and word[p] >= size+count:
            p += 1
        assert p > start
        b = [x-size-count for x in word[start:p]]
        assert b == sorted(b)
        right.extend(b)
        if i+1 < count:
            left_cuts.append(len(left))
            right_cuts.append(len(right))
    assert p == len(word)
    return (decode(left, height-1, base), decode(right, height-1, base),
            tuple(left_cuts), tuple(right_cuts))


def increasing_degrees(word):
    incoming, outgoing = [0]*len(word), [0]*len(word)
    for j, value in enumerate(word):
        record = -1
        for older in reversed(word[:j]):
            if record < older < value:
                record = older
                incoming[value] += 1
                outgoing[older] += 1
    return incoming, outgoing


def increasing_pairs(word):
    return sum(increasing_degrees(word)[0])


def audit(height, seed=1729, routing=False, bounded=False):
    base = (20 if bounded else 2)*height
    word, levels = generate(height, seed, bounded)
    code = decode(word, height, base)
    assert code
    expected = 2**height*(base+3*height-2)+1
    incoming, outgoing = increasing_degrees(word)
    assert sum(incoming) == expected
    if bounded:
        assert max(incoming) <= 2 and max(outgoing) <= 2
    assert 1+sum(a>b for a,b in zip(word, word[1:])) == 2**height
    result = dict(height=height, queries=len(word), bounded_incidence=bounded,
                  increasing_pairs=expected,
                  increasing_runs=2**height,
                  maximum_incoming=max(incoming), maximum_outgoing=max(outgoing),
                  log_count_lower_bound=height*2**height*log(base-3*height-1)
                  if bounded else height*2**height*log(base-1))
    if routing:
        from forward_tree_model import Model
        from visible_predecessor_routing import groups
        model, history = Model(len(word)), []
        totals = defaultdict(lambda: dict(queries=0, traffic=0, chords=0,
                                         log_rows=0.0, maximum=0))
        for query in word:
            path = model.path(query)
            selected = {i for blocker, i in groups(history, query)}
            depths = [j for j, node in enumerate(path)
                      if node.token[0] == 'owner-' and node.token[1] in selected
                      and 0 < j < len(path)-1]
            assert len(depths) == len(selected)
            cost, chords = model.write(query, depths=depths, far_only=True)
            entry = totals[levels[query]]
            entry['queries'] += 1
            entry['traffic'] += cost
            entry['chords'] += chords
            entry['log_rows'] += log(1+cost)
            entry['maximum'] = max(entry['maximum'], cost)
            history.append(query)
        result['routing_by_birth_level'] = dict(sorted(totals.items()))
    return result


if __name__ == '__main__':
    import argparse
    import json
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--height', type=int, default=4)
    p.add_argument('--seed', type=int, default=1729)
    p.add_argument('--routing', action='store_true')
    p.add_argument('--bounded', action='store_true')
    args = p.parse_args()
    print(json.dumps(audit(args.height, args.seed, args.routing, args.bounded), indent=2))
