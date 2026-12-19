"""Check the nonuniform switch with two layers and six original matchings.

Run python3 -B worklogs/verify_six_matchings_in_three_pairs.py.
"""

from collections import Counter
from itertools import combinations, product
from random import Random

from verify_five_directed_returns import parts
from verify_five_prescribed_digons import edges, identify
from verify_nine_k33_returns import cyclic_word
from verify_paired_cube_returns import auxiliary, components, inv, packets
from verify_two_block_five_returns import nullity, relations

PAIRS = ((0, 4), (1, 5), (2, 3))
TRIPLES = list(product(*PAIRS))
MISSING = {(0, 1), (3, 5), (0, 3)}
HEXAGON = [(2, 3), (2, 6), (4, 6), (4, 5), (5, 7), (3, 7), (6, 7)]
TABLE = dict(zip(HEXAGON, zip((0, 0, 1, 1, 2, 2, 0), (5, 3, 3, 4, 4, 5, 3))))
NAMES = [edges[i] for i in identify()]


def rank(rows):
    pivots = {}
    for v in rows:
        while v:
            key = v.bit_length()
            if key not in pivots:
                pivots[key] = v
                break
            v ^= pivots[key]
    return len(pivots)


def edge(r, c, i):
    n = len(r[0])
    j = r[c][i]
    return (1 + n * c + min(i, j)) * (1 if i < j else -1)


def original(r, u):
    n = len(r[0])
    cycles = {}
    omitted = set()
    for a, b in combinations(range(6), 2):
        if (a, b) in PAIRS:
            continue
        for sites in parts(r[a], r[b]):
            i = sites[0]
            w = []
            for c in (a, b) * (len(sites) // 2):
                w.append(edge(r, c, i))
                i = r[c][i]
            assert i == sites[0]
            key = cyclic_word(w)
            cycles[key] = ({a, b}, set(sites))
            if (a, b) in MISSING and u in sites:
                omitted.add(key)
    assert len(omitted) == 3
    vectors = []
    for w in cycles:
        v = 0
        for x in w:
            v ^= 1 << abs(x)
        vectors.append(v)
    dependencies = []
    plane = True
    for triple in TRIPLES:
        for sites in parts(*(r[c] for c in triple)):
            dep = 0
            total = 0
            for i, (colours, row) in enumerate(cycles.values()):
                if colours.issubset(triple) and row.intersection(sites):
                    assert row.issubset(sites)
                    dep |= 1 << i
                    total ^= vectors[i]
            assert total == 0 and dep.bit_count() <= len(sites) // 2 + 2
            plane &= dep.bit_count() == len(sites) // 2 + 2
            dependencies.append(dep)
    assert rank(dependencies) == len(dependencies) - 1
    full_rank = rank(vectors) == 2 * n + 1
    assert not full_rank or plane
    if plane:
        assert rank([v for w, v in zip(cycles, vectors) if w not in omitted]) == rank(
            vectors
        )
    return set(cycles) - omitted, full_rank, plane


def switch(r, u):
    n = len(r[0])
    sigma = []
    labels = {}
    for layer in range(2):
        for i in range(n):
            for j, name in enumerate(NAMES):
                slot = len(sigma)
                if name not in TABLE:
                    sigma.append(((1 - layer) * n + i) * 12 + j)
                    labels[slot] = 0
                else:
                    c = TABLE[name][layer]
                    if name in {(2, 6), (6, 7)} and i in {u, r[c][u]}:
                        sigma.append(slot)
                    else:
                        sigma.append((layer * n + r[c][i]) * 12 + j)
                        labels[slot] = edge(r, c, i)
    sigma = tuple(sigma)
    assert sigma == inv(sigma)
    # Recover each original matching from one full column.
    for c in range(6):
        layer = c // 3
        j = next(
            k
            for k, name in enumerate(NAMES)
            if name in TABLE
            and name not in {(2, 6), (6, 7)}
            and TABLE[name][layer] == c
        )
        assert (
            tuple(sigma[12 * (layer * n + i) + j] // 12 - layer * n for i in range(n))
            == r[c]
        )
    return sigma, labels


def check(r, u, stats):
    n = len(r[0])
    if len(parts(*r)) != 1:
        return
    expected, full, plane = original(r, u)
    sigma, label = switch(r, u)
    fixed = set(range(len(sigma))) - label.keys()
    assert len(fixed) == 8
    e, f = packets(2 * n)
    links = []
    actual = set()
    for rot in (e, f):
        paths, polys = auxiliary(rot, sigma, label)
        links.extend((a, b) for a, b, _ in paths)
        actual.update(cyclic_word(w) for w in polys if cyclic_word(w))
    assert components(fixed, links)[0] == 1
    assert actual == expected
    stats["word and endpoint comparisons"] += 1
    stats["plane"] += plane
    stats["full rank"] += full
    if n <= 6 or stats["full doubled computations"] < 12:
        m = len(sigma)
        moves = (
            e + tuple(i + m for i in inv(e)),
            f + tuple(i + m for i in inv(f)),
            tuple(i + m for i in sigma) + sigma,
        )
        assert len(parts(*moves)) == 1
        raw = relations(moves, [(1,), (2,), (1, 2), (3,), (1, 3), (2, 3)])
        assert (nullity(moves, raw) == 0) == full
        stats["full doubled computations"] += 1


def matching(p):
    return tuple(len(p) + i for i in p) + inv(p)


def main():
    stats = Counter()
    rng = Random(1222)
    for h in (1, 2, 3, 4, 6, 8):
        order = list(range(h))
        same = matching(order)
        shift = matching(order[1:] + order[:1])
        for u in (0, 2 * h - 1):
            check([same, shift, same, shift, same, shift], u, stats)
        for _ in range(12):
            check(
                [matching(rng.sample(order, h)) for _ in range(6)],
                rng.randrange(2 * h),
                stats,
            )
    assert (
        stats["full rank"] > 0
        and stats["plane"] < stats["word and endpoint comparisons"]
    )
    print(dict(stats))


if __name__ == "__main__":
    main()
