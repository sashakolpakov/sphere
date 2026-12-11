"""Construct and decode the ordinary permutation and price its height-band paths."""

from itertools import combinations, product
from random import Random


def layout(counts):
    depth = len(counts)
    ranks = []
    nodes = []

    def build(start, level):
        if level == 0:
            ranks.append((start, 0, 0))
            return
        build(start + (1 << (level - 1)), level - 1)
        build(start, level - 1)
        nodes.append((start, level))
        ranks.extend((start, level, i) for i in range(counts[level - 1]))

    build(0, depth)
    return ranks, nodes


def encode(ranks, choices):
    def position(event):
        start, level, i = event
        return (choices[start, level][i] if level else start), level

    return sorted(range(len(ranks)), key=lambda r: position(ranks[r]))


def decode(p, ranks, nodes):
    choices = {v: [] for v in nodes}
    for r in p:
        start, level, i = ranks[r]
        if level == 0:
            site = start
        else:
            assert start <= site < start + (1 << level)
            assert i == len(choices[start, level])
            choices[start, level].append(site)
    return {v: tuple(values) for v, values in choices.items()}


def check(counts, choices, bands):
    ranks, nodes = layout(counts)
    p = encode(ranks, choices)
    assert decode(p, ranks, nodes) == choices
    sites = []
    paths = [[] for _ in range(1 + max(bands))]
    for i, r in enumerate(p):
        start, level, _ = ranks[r]
        site = sites[-1] if level else start
        sites.append(site)
        paths[bands[level]].append(i)
    weight = bound = 0
    for t, r in enumerate(p):
        start, level, _ = ranks[r]
        ideal = {i for i in range(t) if p[i] < r}
        expected, intruders = set(), 0
        if level:
            for i, s in enumerate(p[:t]):
                a = ranks[s][1]
                if start <= sites[i] < start + (1 << level):
                    if a <= level:
                        expected.add(i)
                    elif bands[a] == bands[level]:
                        intruders += 1
            bound += 4 * (1 + bands[level] + intruders)
        else:
            bound += 2
        assert ideal == expected
        for query in (ideal, ideal | {t}):
            for path in paths:
                in_set = False
                for i in path:
                    new = i in query
                    weight += new != in_set
                    in_set = new
    assert weight <= bound
    return tuple(p)


if __name__ == "__main__":
    distinct = set()
    counts = [1, 2]
    _, nodes = layout(counts)
    for sets in product(
        *(combinations(range(s, s + (1 << j)), counts[j - 1]) for s, j in nodes)
    ):
        choices = dict(zip(nodes, sets, strict=True))
        distinct.add(check(counts, choices, [0, 1, 1]))
        check(counts, choices, [0, 1, 2])
    assert len(distinct) == 24
    rng = Random(317)
    for depth in range(1, 7):
        for _ in range(12):
            counts = [rng.randrange(min(5, 1 << j) + 1) for j in range(1, depth + 1)]
            _, nodes = layout(counts)
            choices = {
                v: tuple(
                    sorted(
                        rng.sample(range(v[0], v[0] + (1 << v[1])), counts[v[1] - 1])
                    )
                )
                for v in nodes
            }
            bands = [0, 1]
            for _ in range(1, depth):
                bands.append(bands[-1] + rng.randrange(2))
            check(counts, choices, bands)
    print(
        "24 exhaustive schedules and 72 further schedules checked against their permutation ideals"
    )
