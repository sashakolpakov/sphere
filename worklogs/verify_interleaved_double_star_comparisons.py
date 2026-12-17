"""Verify both rank tests and recovery for the sparse positive double star."""

from collections import Counter
from itertools import combinations, permutations, product
from random import Random


def cycles(p):
    seen = set()
    result = []
    for i in range(len(p)):
        if i in seen:
            continue
        word = []
        while i not in seen:
            seen.add(i)
            word.append(i)
            i = p[i]
        result.append(word)
    return result


def cycle_permutation(n, words):
    p = list(range(n))
    for word in words:
        for i, j in zip(word, word[1:] + word[:1]):
            p[i] = j
    return p


def inverse(p):
    result = [0] * len(p)
    for i, j in enumerate(p):
        result[j] = i
    return result


def binary_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            k = row.bit_length()
            if k not in pivots:
                pivots[k] = row
                break
            row ^= pivots[k]
    return len(pivots)


def make_chart(m, red_positions, rng):
    # Give the two bridge roles separate case-sensitive names.
    a_hub, b_hub = 2 * m, 2 * m + 1
    slots = [('X', a_hub, a_hub), ('Y', b_hub, b_hub)]
    red, blue = 0, m
    for i in range(2 * m):
        if i in red_positions:
            slots.extend([('x', a_hub, red), ('y', red, red)])
            red += 1
        else:
            slots.extend([('a', blue, blue), ('d', blue, b_hub)])
            blue += 1
    numerical = list(range(len(slots)))
    rng.shuffle(numerical)
    role, left = [None] * len(slots), [None] * len(slots)
    left_lists = [[] for _ in range(2 * m + 2)]
    right_lists = [[] for _ in left_lists]
    for slot, (kind, ltr, rtr) in zip(numerical, slots):
        role[slot], left[slot] = kind, ltr
        left_lists[ltr].append(slot)
        right_lists[rtr].append(slot)
    p_inv = inverse(cycle_permutation(len(slots), left_lists))
    delta = cycle_permutation(len(slots), [numerical])
    v = [p_inv[j] for j in delta]
    return numerical, role, left, left_lists, right_lists, v


def owner_decoder(v, t, role):
    """Use only the relabelled permutations and role marks."""
    t_inv = inverse(t)
    parts = {}
    where = {}
    red_mate = {}
    for word in cycles(v):
        if len(word) == 1:
            assert role[word[0]] == 'a'
            continue
        (x,) = (i for i in word if role[i] in ('x', 'X'))
        index = word.index(x)
        word = word[index:] + word[:index]
        assert role[word[1]] in ('y', 'Y')
        parts[x] = word
        where.update((i, x) for i in word)
        red_mate[x], red_mate[word[1]] = word[1], x

    blue_mate = {}
    for d, kind in enumerate(role):
        if kind == 'd':
            a = t_inv[red_mate[t[d]]]
            assert role[a] == 'a'
            blue_mate[d] = a
            where[a] = where[d]
    psi = {x: where[t[x]] for x in parts}
    preimages = {x: [t_inv[d] for d in word if role[d] in ('Y', 'd')] for x, word in parts.items()}

    # The image after |parts| iterations is precisely the periodic set.
    periodic = set(parts)
    for _ in parts:
        periodic = {psi[x] for x in periodic}
    start = min(periodic)
    orbit = [start]
    while psi[orbit[-1]] != start:
        orbit.append(psi[orbit[-1]])
    remaining = periodic - set(orbit)
    components = 1
    while remaining:
        x = min(remaining)
        while x in remaining:
            remaining.remove(x)
            x = psi[x]
        components += 1
    if components > 1:
        return components, []

    circles = set()
    for step in range(1, len(orbit) + 1):
        candidates = [orbit[(j * step) % len(orbit)] for j in range(len(orbit))]
        if len(set(candidates)) != len(orbit):
            continue
        for _ in parts:
            candidates = [y for x in candidates for y in preimages[x]]
        assert len(set(candidates)) == len(candidates) == len(parts)
        restored = []
        for x in candidates:
            word = parts[x]
            restored.extend(word[:2])
            for d in word[2:]:
                restored.extend([blue_mate[d], d])
        start = restored.index(role.index('X'))
        circles.add(tuple(restored[start:] + restored[:start]))
    return 1, circles


def abelian_order(words, n):
    """The last integer row is redundant, with coefficient one in the dependence."""
    matrix = [[word.count(i) for i in range(1, n + 1)] for word in words[:-1]]
    assert len(matrix) == n
    previous = 1
    for k in range(n - 1):
        pivot = next(i for i in range(k, n) if matrix[i][k])
        matrix[k], matrix[pivot] = matrix[pivot], matrix[k]
        a = matrix[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                value = a * matrix[i][j] - matrix[i][k] * matrix[k][j]
                assert value % previous == 0
                matrix[i][j] = value // previous
        previous = a
    return abs(matrix[-1][-1])


def tietze_trivial(words, generators):
    """Eliminate only a letter occurring once in a row, preserving the group."""
    def reduce(word):
        reduced = []
        for x in word:
            if reduced and reduced[-1] == -x:
                reduced.pop()
            else:
                reduced.append(x)
        while len(reduced) > 1 and reduced[0] == -reduced[-1]:
            reduced = reduced[1:-1]
        return reduced

    def reverse(word):
        return [-x for x in reversed(word)]

    while generators:
        options = [(len(w), i, j) for i, w in enumerate(words) for j, x in enumerate(w)
                   if sum(y == x or y == -x for y in w) == 1]
        if not options:
            return False
        _, i, j = min(options)
        row = words.pop(i)
        x = row[j]
        inverse_x = row[j+1:] + row[:j]
        replace = {x: reverse(inverse_x), -x: inverse_x}
        words = [reduce([v for y in w for v in replace.get(y, [y])]) for w in words]
        generators -= 1
    return True


def verify(m, rng):
    n = 4 * m + 2
    a_hub, b_hub = 2 * m, 2 * m + 1
    stats = Counter()
    leaves = list(range(m))
    orders = list(permutations(leaves))
    for red_positions in combinations(range(2 * m), m):
        numerical, role, left, left_lists, right_lists, v = make_chart(m, red_positions, rng)
        assert len(cycles(v)) == 2 * m + 1
        for red_order, blue_order in product(orders, repeat=2):
            word = [a_hub, b_hub]
            for red, blue in zip(red_order, blue_order):
                word.extend([m + blue, red])
            sigma = cycle_permutation(2 * m + 2, [word])
            for phase, bits in product(range(m + 1), product((0, 1), repeat=m)):
                t = [0] * n
                for i, sources in enumerate(left_lists):
                    destinations = right_lists[sigma[i]]
                    offset = phase if i == a_hub else bits[i - m] if m <= i < 2 * m else 0
                    for j, source in enumerate(sources):
                        t[source] = destinations[(j + offset) % len(destinations)]
                orbit = {numerical[0]}
                stack = list(orbit)
                while stack:
                    i = stack.pop()
                    for j in (v[i], t[i]):
                        if j not in orbit:
                            orbit.add(j)
                            stack.append(j)
                assert len(orbit) == n
                rows = []
                returns = cycles(t) + cycles([v[j] for j in t])
                for cycle in returns:
                    row = 0
                    for j in cycle:
                        row ^= 1 << left[j]
                    rows.append(row)
                b = 2 * m + 2 - binary_rank(rows)
                twice_genus = 2 * m + 3 - len(rows)
                c, decoded = owner_decoder(v, t, role)
                assert 0 <= twice_genus <= b and twice_genus % 2 == 0 and c - 1 <= b
                if b == 0:
                    assert len(rows) == len(set(rows))
                    positive_words = [[left[j] + 1 for j in cycle] for cycle in returns]
                    stats['nontrivial abelianization'] += abelian_order(positive_words, b_hub + 1) > 1
                    stats['trivial by elimination'] += tietze_trivial(positive_words, b_hub + 1)
                if c == 1:
                    assert tuple(numerical) in decoded and len(decoded) <= m + 1
                stats['total'] += 1
                stats['connected owner'] += c == 1
                stats['zero binary Betti'] += b == 0
    return stats


if __name__ == '__main__':
    rng = Random(1547)
    for size in range(1, 4):
        print(f'{size} leaves per species: {dict(verify(size, rng))}')
