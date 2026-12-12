"""Replay the stabilizations and count the one-component bindings."""

from itertools import permutations, product
from math import factorial
from random import Random


def multiply(a, b):
    return tuple(a[b[i]] for i in range(len(b)))


def inverse(a):
    inv = [0] * len(a)
    for i, value in enumerate(a):
        inv[value] = i
    return tuple(inv)


def transposition(n, i, j):
    a = list(range(n))
    a[i], a[j] = a[j], a[i]
    return tuple(a)


def cross(entries, i, sign=1):
    g, h = entries[i:i + 2]
    if sign > 0:
        entries[i:i + 2] = multiply(multiply(g, h), inverse(g)), g
    else:
        entries[i:i + 2] = h, multiply(multiply(inverse(h), g), h)


def component_count(perm):
    remaining = set(range(len(perm)))
    count = 0
    while remaining:
        count += 1
        i = next(iter(remaining))
        while i in remaining:
            remaining.remove(i)
            i = perm[i]
    return count


def setup(k):
    x = tuple((i + 1) % k for i in range(k)) + (k,)
    return x, transposition(k + 1, k, 0)


def add_by_stabilization(entries, strands, new_entry, old_motion):
    new = len(entries)
    entries.append(new_entry)
    check = entries.copy()
    for i, sign in old_motion:
        cross(check, i, sign)
    assert check[-2] == check[-1] == new_entry
    cross(check, new - 1)
    for i, sign in reversed(old_motion):
        cross(check, i, -sign)
    assert check == entries
    strands.append(new)
    for i, _ in old_motion + [(new - 1, 1)] + list(reversed(old_motion)):
        strands[i], strands[i + 1] = strands[i + 1], strands[i]
    assert strands[0] == 0 and component_count(strands) == 2


def braid_check(k, phases, primed):
    x, y = setup(k)
    entries = [x, y, y]
    check = entries.copy()
    cross(check, 1)
    assert check == entries
    strands = [0, 2, 1]
    if primed:
        for a in range(1, k):
            n = len(entries)
            bring_x = [(i, 1) for i in range(n - 3)]
            twist = [(n - 3, 1), (n - 2, 1)] * 3
            unbring_x = [(i, -s) for i, s in reversed(bring_x)]
            y_a = transposition(k + 1, k, a)
            add_by_stabilization(entries, strands, y_a, bring_x + twist + unbring_x)
            add_by_stabilization(entries, strands, y_a, [])
    for a in phases:
        new = len(entries)
        y_a = transposition(k + 1, k, a)
        if primed:
            previous = max(i for i, old in enumerate(entries) if old == y_a)
            conjugator = list(range(previous, new - 1))
        else:
            conjugator = [0, 1] * (3 * a) + list(range(2, new - 1))
        add_by_stabilization(entries, strands, y_a, [(i, 1) for i in conjugator])
    boundary = x
    for old in entries[1:]:
        boundary = multiply(boundary, old)
    expected = x
    for a in phases:
        expected = multiply(expected, transposition(k + 1, k, a))
    assert boundary == expected


def recall(k, phases, keep_dividers):
    tags = (0, 0) + tuple(phases)
    # Give the bands arbitrary names. Only their two cyclic rim readings remain.
    names = list(range(len(tags)))
    Random(31).shuffle(names)
    sectors = [[names[i] for i, tag in enumerate(tags) if tag == a]
               for a in range(k)]
    source = names[2:]
    if keep_dividers:
        rank = {band: a for a, sector in enumerate(sectors) for band in sector}
    else:
        clock = sum(sectors, [])
        start = clock.index(names[1])
        ordered = (clock[start+1:] + clock[:start])
        rank = {band: a for a, band in enumerate(ordered) if band != names[0]}
    return tuple(rank[x] for x in source)


def degree_four_return_matrix(windings, *, final_old_motion=(), braid_word=None):
    """Compute the filled-page H1 action as rows of images of basis loops."""
    n = 4
    x, y = setup(3)
    labels = [x, y, y] + [transposition(n, 3, a % 3) for a in windings]
    # Following words from left to right gives the right sheet action.
    endpoints = [inverse(p) for p in labels]
    retained = []
    omitted = {}
    for i, dest in enumerate(endpoints):
        remaining = set(range(n))
        while remaining:
            orbit = []
            s = min(remaining)
            while s in remaining:
                remaining.remove(s)
                orbit.append(s)
                s = dest[s]
            # Each lifted puncture disk kills the signed sum of this orbit.
            omitted[i, orbit[-1]] = orbit[:-1]
            retained.extend((i, s, dest[s]) for s in orbit[:-1])

    tree, chords = [], []
    components = list(range(n))
    for edge in retained:
        i, s, t = edge
        if components[s] == components[t]:
            chords.append(edge)
        else:
            tree.append(edge)
            first, second = components[s], components[t]
            components = [first if c == second else c for c in components]
    rank = len(chords)
    assert len(set(components)) == 1 and rank == 4

    paths = [[None] * n for _ in labels]
    for edge in retained:
        i, s, t = edge
        paths[i][s] = t, tuple(int(edge == chord) for chord in chords)
    for (i, s), others in omitted.items():
        weights = tuple(-sum(paths[i][v][1][h] for v in others) for h in range(rank))
        paths[i][s] = endpoints[i][s], weights

    def reverse(path_map):
        result = [None] * n
        for s, (t, weights) in enumerate(path_map):
            result[t] = s, tuple(-w for w in weights)
        return result

    def concatenate(*maps):
        result = []
        for s in range(n):
            t, cumulative = s, (0,) * rank
            for mapping in maps:
                t, weights = mapping[t]
                cumulative = tuple(a + b for a, b in zip(cumulative, weights))
            result.append((t, cumulative))
        return result

    word = [(1, 1)]
    for i, a in enumerate(windings):
        assert a >= 0
        motion = [0, 1] * (3 * a) + list(range(2, 2 + i))
        extra = final_old_motion if i == len(windings) - 1 else ()
        word.extend(extra)
        word.extend((p, 1) for p in motion)
        word.append((2 + i, 1))
        word.extend((p, -1) for p in reversed(motion))
        word.extend((p, -sign) for p, sign in reversed(extra))
    if braid_word is not None:
        word = braid_word
    for i, sign in word:
        left, right = paths[i:i + 2]
        if sign > 0:
            paths[i:i + 2] = concatenate(left, right, reverse(left)), left
        else:
            paths[i:i + 2] = right, concatenate(reverse(right), left, right)
    assert all(paths[i][s][0] == t for i, dest in enumerate(endpoints)
               for s, t in enumerate(dest))

    # In the image of a chord basis loop include the two tree paths.
    potentials = {0: (0,) * rank}
    for _ in range(n):
        for i, s, t in tree:
            weights = paths[i][s][1]
            if s in potentials and t not in potentials:
                potentials[t] = tuple(a + b for a, b in zip(potentials[s], weights))
            if t in potentials and s not in potentials:
                potentials[s] = tuple(a - b for a, b in zip(potentials[t], weights))
    return tuple(tuple(potentials[s][h] + paths[i][s][1][h] - potentials[t][h]
                       for h in range(rank)) for i, s, t in chords)


def degree_four_trace(windings, *, final_old_motion=()):
    matrix = degree_four_return_matrix(windings, final_old_motion=final_old_motion)
    return sum(row[i] for i, row in enumerate(matrix))


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks.")
    total = 0
    for k in range(1, 9):
        x, _ = setup(k)
        knots = 0
        for phases in permutations(range(k)):
            v = x
            for a in phases:
                v = multiply(v, transposition(k + 1, k, a))
            knots += component_count(v) == 1
            assert recall(k, phases, False) == phases
        expected = 2 * factorial(k) // (k + 1) if k % 2 else 0
        assert knots == expected
        total += factorial(k)
    trials = 0
    for k in (2, 3, 4):
        for phases in product(range(k), repeat=4):
            braid_check(k, phases, False)
            braid_check(k, phases, True)
            assert recall(k, phases, True) == phases
            trials += 1
    for m in range(8):
        assert degree_four_trace([0, 5, 1 + 3 * m]) == 64 * m * m - 96 * m - 71
    print("Eight genus-two knot monodromy traces agree with the quadratic.")
    print(f"{total} dipoles recovered; all one-knot counts through k=8 passed.")
    print(f"{trials} phase words replayed in both full Hurwitz constructions.")


if __name__ == "__main__":
    main()
