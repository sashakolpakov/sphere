"""Trace the modular contours before and after pairing the monogon sites."""
from collections import Counter, defaultdict
from itertools import product
from math import factorial
from random import Random

from verify_full_wreath_native_doubling import compose, cycles
from verify_paired_full_modular_cusps import internal_rank, native_group

# Rotations around two interior trivalent vertices and four looped leaves.
ROTATION = tuple(3 * (i // 3) + (i + 1) % 3 for i in range(18))
EDGE = (6, 9, 3, 2, 12, 15, 0, 8, 7, 1, 11, 10, 4, 14, 13, 5, 17, 16)
FACES = tuple(cycles(compose(EDGE, ROTATION)))
OUTER = next(c for c in FACES if len(c) == 14)
LEAVES = tuple(c[0] for c in FACES if len(c) == 1)


def chain_chart(tiles):
    copies = 2 * tiles + 1
    a = tuple(18 * i + j for i in range(copies) for j in ROTATION)
    b = tuple(18 * i + j for i in range(copies) for j in EDGE)
    leaves = tuple(18 * i + j for i in range(copies) for j in LEAVES)
    r = [None] * len(a)
    for i in range(copies):
        partner = 0 if i == 0 else i + (1 if i % 2 else -1)
        for k, dart in enumerate(OUTER):
            r[18 * i + dart] = 18 * partner + OUTER[(2 - k) % 14]
    for tile in range(tiles):
        u, v = leaves[3 + 8 * tile], leaves[4 + 8 * tile]
        r[u], r[v] = v, u
    return a, b, r, tuple(i for i in leaves if r[i] is None)


def neutral_contours(a, b, r, sites):
    q = [None if r[b[i]] is None else a[r[b[i]]] for i in range(len(a))]
    neighbours = defaultdict(list)

    def join(i, j):
        neighbours[i].append(j)
        neighbours[j].append(i)

    ends = []
    for perm in (q, r):
        for i, j in enumerate(perm):
            if j == i:
                ends.append(('end', len(ends)))
                join(i, ends[-1])
            elif j is not None and i < j:
                join(i, j)
    assert len(ends) == 2
    join(*ends)
    for i in sites:
        join(i, ('I', i))
        join(b[i], ('J', i))
        join(('I', i), ('J', i))
    assert all(len(kk) == 2 for kk in neighbours.values())
    seen = set()
    for start in range(len(a)):
        if start in seen:
            continue
        word = []
        last, curr = None, start
        while curr not in seen:
            seen.add(curr)
            if (isinstance(curr, tuple) and curr[0] in ('I', 'J')
                    and last == ('J' if curr[0] == 'I' else 'I', curr[1])):
                word.append(curr)
            first, second = neighbours[curr]
            last, curr = curr, second if first == last else first
        yield word


def all_pairings(sites):
    if not sites:
        yield ()
        return
    for j in range(1, len(sites)):
        for tail in all_pairings(sites[1:j] + sites[j+1:]):
            yield ((sites[0], sites[j]), *tail)


def completed_chart(a, b, r, pairs):
    r = list(r)
    for i, j in pairs:
        r[i], r[j] = j, i
    q = compose(a, compose(r, b))
    h = compose(r, q)
    orbit = next(cycles(h))
    if len(orbit) != len(a):
        return None
    coordinate = {dart: i for i, dart in enumerate(orbit)}
    s = tuple(coordinate[r[b[r[i]]]] for i in orbit)
    return s, (coordinate[r[orbit[0]]] + 1) % len(a)


def greedy_completion(chart, rng):
    a, b, initial, sockets = chart
    r = initial[:]
    visits, = neutral_contours(a, b, r, sockets)
    u, v = next((u, v) for u, v in zip(visits, visits[1:] + visits[:1]) if u[0] == v[0])
    spare = {u[1], v[1]}
    remaining = set(sockets)
    chosen = []
    while len(remaining) > 4:
        word, = neutral_contours(a, b, r, remaining)
        pools = [[i for side, i in word if side == tag and i not in spare] for tag in ('I', 'J')]
        pool = max(pools, key=len)
        i, j = pool[0], rng.choice(pool[1:])
        r[i], r[j] = j, i
        chosen.append((i, j))
        remaining -= {i, j}
    return next(tuple(chosen) + tail for tail in all_pairings(tuple(sorted(remaining)))
                if completed_chart(a, b, r, tail) is not None)


def main():
    rng = Random(5531)
    for tiles, trials in ((0, 2), (1, 20), (2, 10), (5, 5), (12, 2)):
        chart = chain_chart(tiles)
        a, b, r, sites = chart
        for _ in range(trials):
            pairs = greedy_completion(chart, rng)
            s, phase = completed_chart(a, b, r, pairs)
            assert internal_rank(s, phase - 1) == (len(a) + 6) // 12
        assert len(sites) == 6 * tiles + 4

    for signs in product((0, 1), repeat=4):
        if all(signs[i] != signs[i-1] for i in range(4)):
            continue
        assert any(((signs[0] == signs[j]) * (signs[k] == signs[l])) ^ (j == 2)
                   for j, k, l in ((1, 2, 3), (2, 1, 3), (3, 1, 2)))

    a, b, r, sites = chain_chart(1)
    ranks, homology = Counter(), Counter()
    for pairs in all_pairings(sites):
        result = completed_chart(a, b, r, pairs)
        if result is None:
            continue
        s, phase = result
        assert internal_rank(s, phase - 1) == 5
        rank = internal_rank(s, phase)
        ranks[rank] += 1
        if rank == 5:
            homology[str(native_group(s, s, phase).abelianisation())] += 1
    assert ranks == {2: 30, 3: 118, 4: 82, 5: 42}
    assert sum(ranks.values()) >= factorial(3)
    assert homology == {'Z + Z_4': 32, 'Z + Z_10': 8, 'Z_4 + Z_8': 2}
    print('One tile: 272 full contours, 42 with both ranks five, none with trivial abelianization.')
    print('Verified greedy contour completions through 12 tiles (genus 38).')


if __name__ == '__main__':
    main()
