"""Verify the colour calibration, prime cycle, and four-edge seam decoder."""

from collections import Counter
from itertools import product
from math import isqrt

from verify_prime_block_symmetric_monodromy import (
    cycle_type,
    insert_melon,
    signs_of_two_colour_returns,
    simplex_chambers,
    two_colour_return,
)


def connected_sum(first, second):
    """Delete the last black of first and last white of second, and sew."""
    s, t = len(first[0]), len(second[0])
    result = []
    seam = []
    for old, patch in zip(first, second):
        row = old[:-1] + [old[-1] if w == t - 1 else s + w for w in patch]
        seam.append((s - 1 + patch.index(t - 1), old[-1]))
        result.append(row)
    return result, seam


def triples(rows):
    counts = [0] * 4
    for ends in zip(*rows):
        for white, multiplicity in Counter(ends).items():
            if multiplicity == 3:
                missing = next(i for i, w in enumerate(ends) if w != white)
                counts[missing] += 1
    return counts


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def colour_vector(rows):
    return [0] + signs_of_two_colour_returns(rows)[:3]


def normalized_old_component(rows, seam):
    """Cut the four named edges and close the component of their white ends."""
    back = [{w: b for b, w in enumerate(row)} for row in rows]
    black, white = set(), {w for _, w in seam}
    todo = [(False, w) for w in white]
    while todo:
        is_black, point = todo.pop()
        for colour in range(4):
            b, w = (point, rows[colour][point]) if is_black else (back[colour][point], point)
            if (b, w) == seam[colour]:
                continue
            target = white if is_black else black
            other = w if is_black else b
            if other not in target:
                target.add(other)
                todo.append((not is_black, other))
    order = sorted(black)
    numbers = {w: i for i, w in enumerate(sorted(white))}
    return [[numbers[row[b]] for b in order] + [numbers[seam[c][1]]] for c, row in enumerate(rows)]


def check(old):
    s = len(old[0])
    simplex = simplex_chambers()
    calibrator = simplex if (s + sum(colour_vector(old))) % 2 else connected_sum(simplex, simplex)[0]
    rows, seam = connected_sum(old, calibrator)
    original_seam = [pair for pair in seam]
    used_black = {b for b, _ in seam}
    used_white = {w for _, w in seam}
    sites = []
    for colour in (3, 3, 3, 1, 3):
        black = next(b for b in range(s - 1, len(rows[0])) if b not in used_black
                     and rows[colour][b] not in used_white
                     and len({row[b] for row in rows}) == 4)
        sites.append(black)
        used_black.add(black)
        used_white.add(rows[colour][black])

    reservoirs = {}
    for c, b in zip((0, 2), sites):
        fresh = len(rows[0])
        insert_melon(rows, 3, b)
        insert_melon(rows, c, fresh)
        reservoirs[c] = fresh
    fresh = len(rows[0])
    insert_melon(rows, 3, sites[2])
    base_profile = cycle_type(two_colour_return(rows, 0, 2))
    q = next(n for n in range(17, len(rows[0]) + 30)
             if is_prime(n) and all(length % n for length in base_profile))
    for _ in range(q - 1):
        insert_melon(rows, 0, fresh)
    reservoirs.update({1: sites[3], 3: sites[4]})
    current = len(rows[0])
    p = next(n for n in range(current + 40, 2 * (current + 40)) if is_prime(n))
    remaining = p - current
    counts = triples(rows)
    epsilon = colour_vector(rows)
    epsilon[0] ^= 1
    assert (remaining - sum(epsilon)) % 2 == 0
    for a in product(range(7), repeat=3):
        additions = [epsilon[i] + 2 * x for i, x in enumerate(a)]
        additions.append(remaining - sum(additions))
        target = [a + b for a, b in zip(counts, additions)]
        if len(set(target)) == 4:
            break
    else:
        raise AssertionError('No separating histogram')
    for c in range(4):
        assert additions[c] >= 0 and additions[c] % 2 == epsilon[c]
        for _ in range(additions[c]):
            insert_melon(rows, c, reservoirs[c])
    assert len(rows[0]) == p and triples(rows) == target
    assert signs_of_two_colour_returns(rows) == [1, 1, 1, 0, 0, 0]
    assert {a: n for a, n in cycle_type(two_colour_return(rows, 0, 2)).items() if a % q == 0} == {q: 1}
    assert all(rows[c][b] == w for c, (b, w) in enumerate(original_seam))
    assert normalized_old_component(rows, seam) == old
    return s, p, q


def main():
    tiny = [[0] for _ in range(4)]
    odd = simplex_chambers()
    for c in (0, 0, 0, 1, 1, 2, 3):
        insert_melon(odd, c, 0)
    inputs = [tiny, simplex_chambers(), odd, connected_sum(odd, odd)[0]]
    for old in inputs:
        s, p, q = check(old)
        print(f'{s} to {p} sites, one isolated {q}-cycle, all six signs and exact recovery verified')


if __name__ == '__main__':
    main()
