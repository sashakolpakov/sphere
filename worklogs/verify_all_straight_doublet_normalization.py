"""Check the cactus, links and incidence forest from all-straight face tables."""

import argparse
from collections import Counter
from itertools import combinations
from random import Random

from verify_mirror_station_permutation_criterion import (
    binary_rank,
    compose,
    cycles,
    random_noncrossing,
)


def centres(n, joins):
    parent = list(range(n))

    def root(i):
        while i != parent[i]:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i, j in joins:
        parent[root(i)] = root(j)
    return [root(i) for i in range(n)]


def matchings(sites):
    if not sites:
        yield []
        return
    i, *rest = sites
    for j in rest:
        for tail in matchings([k for k in rest if k != j]):
            yield [(i, j)] + tail


def noncrossing_orders(sites):
    if not sites:
        yield []
        return
    i, *rest = sites
    for k in range(len(rest)+1):
        for others in combinations(rest, k):
            block = (i,) + others
            gaps = [tuple(j for j in sites if a < j < b) for a, b in zip(block, block[1:] + (sites[-1]+1,))]
            options = [[]]
            for gap in gaps:
                options = [prev + item for item in noncrossing_orders(gap) for prev in options]
            for choice in options:
                yield [block] + choice


def cycle_permutation(n, words):
    p = list(range(n))
    for word in words:
        for i, j in zip(word, word[1:] + word[:1]):
            p[i] = j
    return p


def row_vector(word, coord):
    result = 0
    for i in word:
        result ^= 1 << coord[i]
    return result


def linked_circle_order(groups, numerical):
    """Contract B-stars after retaining the numerical edges, including the gaps."""
    local = {i: j for j, i in enumerate(numerical)}
    rotation = cycle_permutation(2*len(local), [
        [2*local[i] + endpoint for i in group for endpoint in (0, 1)] for group in groups
    ])
    reversal = cycle_permutation(2*len(local), [
        [2*j+1, 2*((j+1) % len(local))] for j in range(len(local))
    ])
    faces = len(cycles(compose(rotation, reversal)))
    return len(groups) - len(local) + faces == 2


def check_table(pairs, b, tally):
    h = len(pairs)
    n = 4*h
    a, u, e, track = [i ^ 1 for i in range(n)], [-1]*n, [-1]*n, [-1]*n
    for name, (i, j) in enumerate(pairs):
        for bit in (0, 1):
            x, y = 2*i+bit, 2*j+bit
            u[x], u[y] = y, x
            e[x] = e[y] = name
            track[x] = track[y] = 2*name + bit
    words = cycles(compose(b, u))
    full = binary_rank(row_vector(w, e) for w in words) == h
    tally['inputs'] += 1
    if not full:
        return

    tally['binary full'] += 1
    bv, dv, mv = (centres(n, enumerate(b)),
                  centres(n, list(enumerate(b))+list(enumerate(a))),
                  centres(n, list(enumerate(b))+list(enumerate(u))))
    qv = centres(n, list(enumerate(b))+list(enumerate(u))+list(enumerate(a)))
    m, p = len(set(mv)), len(set(dv))
    assert len(set(bv)) == h+m
    assert len(set(bv))-2*h+len(words) == 2*m
    assert len(set(qv)) == p

    # Deduplicate the two facial traversals when a whole component is one circuit.
    circuits = {}
    for w in cycles(compose(b, a)):
        edge_set = frozenset(i//2 for i in w)
        if len(edge_set) == len(w) == len({bv[i] for i in w}):
            circuits[edge_set] = w
    assert len(circuits) == 2*h-len(set(bv))+p
    assert sum(map(len, circuits)) == len(set().union(*circuits))
    circuit_rows = [row_vector(w, e) for w in circuits.values()]
    assert binary_rank(circuit_rows) == h-m+p

    # Literal turn occurrences, including loops of degree two in a local link.
    turns = []
    turn_degree = Counter()
    for w in circuits.values():
        for i in w:
            corner = a[i]
            next_dart = b[corner]
            assert bv[corner] == bv[next_dart]
            x, y = track[corner], track[next_dart]
            turns.append((x, y))
            turn_degree.update((x, y))
    assert max(turn_degree.values(), default=0) <= 2
    split = centres(2*h, turns)
    piece = centres(2*h, turns+[(2*j, 2*j+1) for j in range(h)])
    qpieces = len(set(piece))
    assert len(set(split)) == qpieces + m-p
    if len(set(split)) > m:
        tally['needs a split vertex'] += 1

    for c in set(piece):
        edges = {j for j in range(h) if piece[2*j] == c}
        polygons = [row for row in circuits.values() if piece[track[row[0]]] == c]
        vertices = {split[2*j+bit] for j in edges for bit in (0, 1)}
        assert len(vertices)-len(edges)+len(polygons) == 1  # disk or bare interval

    # Each connected D-component really admits the gap pairing used by the decoder.
    bcycles = cycles(b)
    for v in set(dv):
        slots = [i for i in range(n) if dv[i] == v]
        assert linked_circle_order([w for w in bcycles if dv[w[0]] == v], slots)


def planted_pairs(sites, rng):
    if not sites:
        return []
    j = rng.choice(range(1, len(sites), 2))
    return [(sites[0], sites[j])] + planted_pairs(sites[1:j], rng) + planted_pairs(sites[j+1:], rng)


def main(samples):
    for h in (1, 2):
        tally = Counter()
        pages = [cycle_permutation(4*h, w) for w in noncrossing_orders(tuple(range(4*h)))]
        for pairing in matchings(range(2*h)):
            for b in pages:
                check_table(pairing, b, tally)
        print(f'exhaustive h={h}: {dict(tally)}')
    tally = Counter()
    rng = Random(2904)
    for rep in range(samples):
        h = rng.randint(3, 12)
        if rep % 3:
            positions = rng.sample(range(2*h), 2*h)
            pairs = list(zip(positions[::2], positions[1::2]))
            b = random_noncrossing(4*h, rng)
        else:
            pairs = planted_pairs(list(range(2*h)), rng)
            cuts = []
            for i, j in pairs:
                bit = rng.randrange(2)
                cuts.append([2*i+bit, 2*j+bit])
            b = cycle_permutation(4*h, cuts)
        check_table(pairs, b, tally)
    print(f'larger tables: {dict(tally)}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--samples', type=int, default=12000)
    main(parser.parse_args().samples)
