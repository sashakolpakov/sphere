"""Check cap traffic and the final sphere price against the flat donor words."""

from collections import Counter, defaultdict
from itertools import count, groupby, pairwise
from random import Random

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply


def split(items, packet_count, rng):
    cuts = sorted(rng.sample(range(1, len(items)), packet_count - 1))
    return [items[a:b] for a, b in pairwise([0, *cuts, len(items)])]


def check(depth, seed):
    rng, names = Random(seed), count(1)
    frames, images, subtotals = {}, {}, {}
    actual_runs = 0

    def build(level):
        nonlocal actual_runs
        if not level:
            leaf = [next(names) for _ in range(rng.randint(2, 5))]
            for i, event in enumerate(leaf):
                images[event] = (-leaf[i - 1], event) if i else (event,)
                frames[event] = []
            return leaf, leaf

        left, left_ranks = build(level - 1)
        right, right_ranks = build(level - 1)
        q = rng.randint(1, min(8, len(left), len(right)))
        lp, rp = split(left, q, rng), split(right, q, rng)
        paint = {t: frames[t][-1] if frames[t] else 0 for t in right}
        actual_runs += sum(sum(1 for _ in groupby(paint[t] for t in r)) for r in rp)
        painted = [paint[t] for t in right if paint[t]]
        last = {c: i for i, c in enumerate(painted)}
        stack, seen = [], set()
        for i, c in enumerate(painted):
            while stack and last[stack[-1]] < i:
                stack.pop()
            if c not in seen:
                stack.append(c)
                seen.add(c)
            assert stack[-1] == c

        caps = [next(names) for _ in lp]
        order = []
        prior = ()
        for l, c, r in zip(lp, caps, rp, strict=True):
            subtotals[c] = evaluate(l, images)
            images[c] = multiply(inverse(subtotals[c]), inverse(prior), (c,))
            frames[c] = [c]
            for t in r:
                images[t] = multiply((-c,), images[t], (c,))
                frames[t].append(c)
            order.extend([*l, c, *r])
            prior = (c,)
        return order, [*left_ranks, *caps, *right_ranks]

    order, ranks = build(depth)
    rank = {x: i for i, x in enumerate(ranks)}
    outgoing = defaultdict(Counter)
    for path in frames.values():
        for e, f in pairwise(path):
            outgoing[e][f] += 1
    assert sum(map(len, outgoing.values())) <= actual_runs <= 3 * len(subtotals)
    new = {t: (t,) for t in order}
    misses = 0
    for e, row in outgoing.items():
        f = max(row, key=row.get)
        new[e] = (e, -f)
        misses += row.total() - row[f]
    frame_total = sum(len(evaluate(path, new)) for path in frames.values())
    assert frame_total == sum(bool(path) for path in frames.values()) + 2 * misses

    packet_total = sum(len(evaluate(v, new)) for v in subtotals.values())
    final = {t: evaluate(w, new) for t, w in images.items()}
    endpoints = 0
    for i, t in enumerate(order):
        strict = evaluate([x for x in order[:i] if rank[x] < rank[t]], final)
        inclusive = multiply(strict, final[t])
        endpoints += len(strict) + len(inclusive)
        if t in subtotals:
            assert inclusive == evaluate(frames[t], new)
    n = len(order)
    assert endpoints <= 4 * n + 4 * misses + packet_total
    native = 8 * (33 * n + 1 + 4 * sum(map(len, final.values())) + endpoints)
    assert native <= 424 * n + 160 * misses + 40 * packet_total + 8


if __name__ == "__main__":
    for depth in range(1, 6):
        for seed in range(30):
            check(depth, seed)
    print("150 nested packet hierarchies checked against their complete donor words")
