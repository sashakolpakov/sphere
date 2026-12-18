"""Check physical dart pairs and intrinsic boundary orders for freely shortened hexagons."""

from collections import Counter
from random import Random

from verify_quartic_hexagon_registration import classes, trials
from verify_quartic_stopping_pairs import build, connect, permutation
from verify_two_rail_involution_path import after, cycles, inverse


def reduce_ring(word):
    word = list(word)
    while len(word) >= 2:
        j = next((i for i, x in enumerate(word) if x == word[(i + 1) % len(word)]), None)
        if j is None:
            break
        word = (word[j:] + word[:j])[2:]
    return word


def mode(labels, arc):
    indices = arc[1:-1]
    if not indices:
        return 'direct'
    if all(labels[i] == labels[j] for i, j in zip(indices[::2], indices[1::2])):
        return 'pairs'
    if len(indices) == 4:
        a, b, c, d = (labels[i] for i in indices)
        if a == d and b == c and a != b:
            return 'nested'
    return None


def cases(labels):
    found = []
    for u in range(6):
        for steps in (1, 3, 5):
            v = (u + steps) % 6
            if labels[u] == labels[v]:
                continue
            arcs = [tuple((u + i) % 6 for i in range(steps + 1)),
                    tuple((v + i) % 6 for i in range(7 - steps))]
            kinds = [mode(labels, arc) for arc in arcs]
            if all(kinds):
                found.append(tuple(zip(arcs, kinds)))
    return found


def partitions(prefix=(0,)):
    if len(prefix) == 6:
        yield prefix
    else:
        for j in range(max(prefix) + 2):
            yield from partitions(prefix + (j,))


def check_matching(pairs, positions):
    for i, (a, b) in enumerate(pairs):
        c, x = positions[a]
        d, y = positions[b]
        assert c == d
        x, y = sorted((x, y))
        for k, l in pairs[:i]:
            if positions[k][0] == c:
                assert (x < positions[k][1] < y) == (x < positions[l][1] < y)


def check(chart, rng):
    a, b, c = chart
    comp = [classes((a, e)) for e in (b, c)]
    for e, groups in zip((b, c), comp):
        if len(cycles(a)) + len(cycles(e)) + len(cycles(after(inverse(a), e))) != len(a) + 2 * len(set(groups)):
            return Counter()
    shared = tuple(x if c[i] == x else i for i, x in enumerate(b))
    names = classes((a, shared))
    positions = {d: (j, k) for j, orbit in enumerate(cycles(after(inverse(a), shared))) for k, d in enumerate(orbit)}
    seen = set()
    masks = [[[], []], [[], []]]
    count = Counter()
    for start in range(len(a)):
        if shared[start] != start or start in seen:
            continue
        dart = start
        darts = []
        for row in (b, c) * 3:
            darts.append(dart)
            seen.add(dart)
            dart = row[dart]
        assert dart == start
        labels = tuple(names[i] for i in darts)
        options = cases(labels)
        if not options:
            continue
        for arc, kind in rng.choice(options):
            side = arc[0] % 2
            row = (b, c)[side]
            sites = [darts[j] for j in arc]
            if kind == 'nested':
                masks[0][1 - side].append((sites[2], sites[3]))
                masks[1][side].append((sites[1], sites[4]))
                assert row[sites[0]] == sites[1] and row[sites[4]] == sites[5]
            else:
                for i in range(1, len(sites) - 1, 2):
                    masks[0][side].append((sites[i], sites[i + 1]))
                assert all(row[i] == j for i, j in zip(sites[::2], sites[1::2]))
            count[kind] += 1
    for layer in masks:
        for pairs in layer:
            check_matching(pairs, positions)
    return count


if __name__ == '__main__':
    patterns = list(partitions())
    for pattern in patterns:
        assert bool(cases(pattern)) == (len(reduce_ring(pattern)) == 2)
    rng = Random(12345)
    count = Counter()
    seed, tile = build(False), build(True)
    prefix, port = seed, (25, 26)
    for m in range(8):
        count.update(check(prefix, rng))
        prefix, port = connect(prefix, port, tile)
    for k in range(2, 11):
        for chart in trials(k, rng):
            count.update(check(chart, rng))
    nested_a = permutation(16, [(0, 11, 12, 13), (1, 4, 7, 10), (2, 9, 8, 3), (5, 6, 14, 15)])
    nested_b = tuple(i ^ 1 for i in range(16))
    nested_c = permutation(16, [(j + i, j + (i + 1) % 6) for j in (0, 6) for i in (1, 3, 5)] + [(12, 13), (14, 15)])
    count.update(check((nested_a, nested_b, nested_c), rng))
    assert count['nested'] > 0
    print(f'Checked all {len(patterns)} equality patterns and {sum(count.values())} physical routes, including {count["nested"]} nested ones.')
