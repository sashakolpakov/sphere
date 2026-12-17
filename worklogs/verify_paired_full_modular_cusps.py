"""Enumerate rooted cubic one-cusp actions and test pairs against the native six returns."""
from collections import Counter
from functools import cache

from verify_full_wreath_native_doubling import compose, cycles, inverse
from verify_two_block_cubic_six_words import SIX, filled_group


def one_cusp_matchings(d):
    """Build a fixed-point-free s with all s(i+1) cycles of length three."""
    s = [-1] * d
    assigned = [False] * d

    def extend():
        if all(assigned):
            yield tuple(s)
            return
        i = assigned.index(False)
        next_i = (i + 1) % d
        candidates_j = [s[next_i]] if s[next_i] >= 0 else range(i + 1, d)
        for j in candidates_j:
            if j <= i or assigned[j]:
                continue
            next_j = (j + 1) % d
            candidates_k = [s[next_j]] if s[next_j] >= 0 else range(i + 1, d)
            for k in candidates_k:
                if k <= i or k == j or assigned[k]:
                    continue
                added = []
                for left, right in ((next_i, j), (next_j, k), ((k + 1) % d, i)):
                    if left == right or s[left] not in (-1, right) or s[right] not in (-1, left):
                        break
                    if s[left] < 0:
                        s[left], s[right] = right, left
                        added.extend((left, right))
                else:
                    assigned[i] = assigned[j] = assigned[k] = True
                    yield from extend()
                    assigned[i] = assigned[j] = assigned[k] = False
                for site in added:
                    s[site] = -1

    yield from extend()


def binary_rank(rows):
    pivots = {}
    for row in rows:
        while row and row.bit_length() in pivots:
            row ^= pivots[row.bit_length()]
        if row:
            pivots[row.bit_length()] = row
    return len(pivots)


def orbit_sums(perm, labels):
    for orbit in cycles(perm):
        row = 0
        for i in orbit:
            row ^= labels[i]
        yield row


@cache
def internal_rank(s, phase):
    d = len(s)
    h = tuple((i + 1) % d for i in range(d))
    x = tuple((phase - i) % d for i in range(d))
    labels = [0] * d
    for e, (i, j) in enumerate(cycles(s)):
        labels[i] = labels[j] = 1 << e
    triangles = list(orbit_sums(compose(s, h), [labels[i] for i in h]))
    first = compose(h, x)
    second = compose(x, compose(s, first))
    internal = orbit_sums(compose(s, second),
                          [labels[i] ^ labels[j] for i, j in zip(first, second)])
    return binary_rank([*triangles, *internal]) - binary_rank(triangles)


def ribbon_genus(b, a):
    remaining = set(range(len(b)))
    components = 0
    while remaining:
        components += 1
        stack = [next(iter(remaining))]
        while stack:
            i = stack.pop()
            if i in remaining:
                remaining.remove(i)
                stack.extend((b[i], a[i]))
    chi = sum(sum(1 for _ in cycles(p)) for p in (a, b, compose(b, a))) - len(a)
    return (2 * components - chi) // 2


def charts(s, other, phase):
    d = len(s)
    r = tuple((phase - 1 - i) % d for i in range(d))
    u = compose(r, compose(other, r))
    v = tuple((s[i] - 1) % d for i in range(d))
    w = tuple(u[(i - 1) % d] for i in range(d))
    return ribbon_genus(u, v), ribbon_genus(s, w)


def native_group(s, other, phase):
    d = len(s)
    p = tuple(d + i for i in range(d)) + tuple((i + 1) % d for i in range(d))
    x = (tuple((phase - i) % d for i in range(d))
         + tuple(d + (phase - 1 - i) % d for i in range(d)))
    y = compose(x, p)
    square = s + tuple(d + i for i in other)
    z = compose(inverse(p), square)
    # The native routine reads left-to-right; the anti-isomorphism inverts z, x and y.
    group = filled_group({'x': x, 'y': y, 'z': inverse(z)}, SIX)
    group.simplify()
    return group


def main():
    d, genus, phase = 18, 2, 0
    maps = list(one_cusp_matchings(d))
    left = [s for s in maps if internal_rank(s, phase) == genus]
    right = [s for s in maps if internal_rank(s, phase - 1) == genus]
    stats = Counter()
    example = (3, 5, 6, 0, 7, 1, 2, 4, 17, 12, 14, 15, 9, 16, 10, 11, 13, 8)
    for s in left:
        for other in right:
            if charts(s, other, phase) != (0, 0):
                continue
            stats['both charts planar'] += 1
            group = native_group(s, other, phase)
            if group.countGenerators() == 0:
                stats['trivial'] += 1
                stats['diagonal trivial'] += s == other
            elif group.countGenerators() == 1 and group.abelianisation().rank() == 0:
                stats['nontrivial finite cyclic'] += 1
                stats['diagonal nontrivial finite cyclic'] += s == other
    assert (len(maps), len(left), len(right), stats['trivial']) == (105, 20, 20, 39)
    assert native_group(example, example, phase).countGenerators() == 0
    print(f'{len(maps)} rooted maps, {len(left)} eligible left maps, {len(right)} eligible right maps.')
    for key, value in stats.items():
        print(f'{key}: {value}')


if __name__ == '__main__':
    main()
