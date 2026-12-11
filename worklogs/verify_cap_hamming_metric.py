"""Check the upper-set product metric and forest construction in capped merges."""
from itertools import combinations, pairwise, permutations, product


def inclusive(values):
    return [frozenset(j for j in range(i, len(values)) if values[i] <= values[j])
            for i in range(len(values))]


def distance(a, b):
    return len(a ^ b)


def mst(nodes, weight):
    nodes = list(nodes)
    if len(nodes) < 2:
        return 0
    best = {v: weight(nodes[0], v) for v in nodes[1:]}
    total = 0
    while best:
        v = min(best, key=best.get)
        total += best.pop(v)
        for w in best:
            best[w] = min(best[w], weight(v, w))
    return total


def packet_lists(n, q):
    for cuts in combinations(range(1, n), q - 1):
        bounds = [0, *cuts, n]
        yield [list(range(a, b)) for a, b in pairwise(bounds)]


def check(low, high, lp, rp):
    q = len(lp)
    tags = []
    values = []
    for j, (ls, rs) in enumerate(zip(lp, rp)):
        for t in ls:
            tags.append(('L', t))
            values.append(low[t])
        tags.append(('C', j))
        values.append(len(low) + j)
        for t in rs:
            tags.append(('R', t))
            values.append(len(low) + q + high[t])

    up = {x: frozenset(tags[k] for k in u) for x, u in zip(tags, inclusive(values))}
    outside = ('*', 0)
    up[outside] = frozenset()
    local = {
        ('L', i): frozenset(('L', t) for t in u) for i, u in enumerate(inclusive(low))
    }
    heights = {}
    for i in range(q):
        c = ('C', i)
        suffix = frozenset([('C', j) for j in range(i, q)]
                           + [('R', t) for packet in rp[i:] for t in packet])
        assert up[c] == suffix
        for t in lp[i]:
            x = ('L', t)
            assert up[x] == local[x] | suffix
            heights[x] = len(suffix)
            for s in range(len(high)):
                r = ('R', s)
                assert distance(up[x], up[r]) == len(local[x]) + distance(suffix, up[r])
    for i, u in enumerate(inclusive(high)):
        assert up['R', i] == frozenset(('R', t) for t in u)
    for x, y in combinations(local, 2):
        assert distance(up[x], up[y]) == (
            distance(local[x], local[y]) + abs(heights[x] - heights[y])
        )

    high_caps = [x for x in up if x[0] != 'L']
    weight = lambda a, b: distance(up[a], up[b])
    cap_backbone = mst(high_caps, weight)
    high_cost = mst([outside, *(x for x in up if x[0] == 'R')], weight)
    assert cap_backbone <= high_cost + q + len(high)

    def contracted(a, b):
        if outside in (a, b):
            return len(local[b if a == outside else a])
        return weight(a, b)

    low_cost = mst([outside, *local], contracted)
    exact = mst(up, weight)
    assert exact <= cap_backbone + low_cost

    def no_bypass(a, b):
        if (a in local and b[0] in ('R', '*')) or (b in local and a[0] in ('R', '*')):
            return len(up) ** 3
        return weight(a, b)

    assert mst(up, no_bypass) == exact


if __name__ == '__main__':
    cases = 0
    for n, m in product(range(1, 4), repeat=2):
        for low, high in product(permutations(range(n)), permutations(range(m))):
            for q in range(1, min(n, m) + 1):
                for lp, rp in product(packet_lists(n, q), packet_lists(m, q)):
                    check(low, high, lp, rp)
                    cases += 1
    print(f'{cases} capped merges checked on all vectors and three minimum-tree prices')
