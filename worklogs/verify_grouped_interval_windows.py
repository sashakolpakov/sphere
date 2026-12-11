"""Check representative-order paths on interval writes, including cyclic windows."""
from itertools import combinations, product
from random import Random

from verify_sparse_interval_writes import decode, encode, layout


def runs(path, members):
    count = 0
    was_in = False
    for event in path:
        is_in = event in members
        count += is_in and not was_in
        was_in = is_in
    return count


def check(counts, choices, reps):
    ranks, nodes = layout(counts)
    p = encode(ranks, choices)
    assert decode(p, ranks, nodes) == choices
    groups = {u: [] for u in nodes if choices[u]}
    bases = []
    position = {}
    for t, r in enumerate(p):
        start, height, k = ranks[r]
        node = start, height
        if height:
            groups[node].append(t)
            position[t] = choices[node][k]
        else:
            bases.append(t)
            position[t] = start
    keys = sorted(groups, key=lambda v: (reps[v], *v))
    markers = [t for v in keys for t in groups[v]]
    for t, r in enumerate(p):
        low, j, _ = ranks[r]
        strict = {i for i in range(t) if p[i] < r}
        if not j:
            assert not strict and t in bases
            continue
        i = position[t]
        high = low + (1 << j)
        upper = sum(v[1] > j and low <= reps[v] <= i for v in keys)
        lower = 0
        for v in keys:
            start, a = v
            if a < j and low <= start < high and start <= i < start + (1 << a):
                endpoints = [reps[v], choices[v][0], choices[v][-1]]
                lower += min(endpoints) <= i <= max(endpoints)
        for target in (strict, strict | {t}):
            assert runs(bases, target) == 1
            assert runs(markers, target) <= 2 + upper + lower


if __name__ == '__main__':
    cases = 0
    counts = [1, 2]
    _, nodes = layout(counts)
    for sets in product(*(combinations(range(s, s + (1 << j)), counts[j - 1])
                          for s, j in nodes)):
        choices = dict(zip(nodes, sets))
        for reps in product(*(range(s, s + (1 << j)) for s, j in nodes)):
            check(counts, choices, dict(zip(nodes, reps)))
            cases += 1
    rng = Random(9182)
    for d in range(1, 7):
        for _ in range(10):
            counts = [rng.randrange(min(5, 1 << j) + 1) for j in range(1, d + 1)]
            _, nodes = layout(counts)
            choices, reps = {}, {}
            for s, j in nodes:
                width = 1 << j
                pivot = rng.randrange(width)
                size = rng.randint(counts[j - 1], width)
                window = [s + (pivot + x) % width for x in range(size)]
                choices[s, j] = tuple(sorted(rng.sample(window, counts[j - 1])))
                reps[s, j] = s + pivot
            check(counts, choices, reps)
            cases += 1
    print(f'{cases} schedules and representative placements checked on both exact ideals')
