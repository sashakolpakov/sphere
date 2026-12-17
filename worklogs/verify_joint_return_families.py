"""Verify two interleaved return permutations and their simultaneous free-group repair."""
from itertools import product

from verify_full_wreath_native_doubling import compose, cycles, inverse, triangulation
from verify_reversing_cycle_registrations import group_from_words, signed_words


def plane_chart(pairs):
    size = 6 * pairs
    rotation = tuple(3 * (i // 3) + (i + 1) % 3 for i in range(size))
    first, second = list(range(size)), list(range(size))
    for i in range(pairs):
        left = 6 * i
        right = left + 3
        for edges in (first, second):
            edges[left], edges[right] = right, left
        if i + 1 < pairs:
            following = left + 6
            first[left + 2], first[following + 1] = following + 1, left + 2
    return rotation, tuple(first), tuple(second)


def verify(phases, check_native):
    rotation, first, second = plane_chart(len(phases))
    size = len(rotation)
    pair, signs = [-1] * size, [0] * size
    for i, phase in enumerate(phases):
        for slot in range(3):
            left = 6 * i + slot
            right = 6 * i + 3 + (phase - slot) % 3
            pair[left], pair[right] = right, left
            signs[left], signs[right] = i + 1, -(i + 1)
    pair = tuple(pair)
    corner = compose(inverse(rotation), pair)
    k = tuple(size + i for i in range(size)) + rotation
    e = first + tuple(size + i for i in second)
    r = pair + tuple(size + i for i in corner)
    assert compose(r, compose(k, r)) == inverse(k)
    assert sum(len(list(cycles(p))) for p in (k, e, compose(inverse(k), e))) == 2 * size + 2
    rows_first = signed_words(first, pair, signs)
    rows_second = signed_words(second, corner, signs)
    assert signed_words(e, r, signs + signs) == rows_first + rows_second
    for rows, phase in ((rows_first, 0), (rows_second, 1)):
        group = group_from_words(len(phases), rows)
        assert group.countRelations() == 0
        assert group.countGenerators() == sum(v != phase for v in phases)
    both = group_from_words(len(phases), rows_first + rows_second)
    assert both.countRelations() == 0
    assert both.countGenerators() == phases.count(2)
    if check_native:
        table = tuple(range(2 * size)), k, e, r
        assert triangulation(table).isSphere() == (2 not in phases)


def main():
    count = native = passes = 0
    for j in range(1, 7):
        for phases in product(range(3), repeat=j):
            check_native = j <= 3
            verify(phases, check_native)
            count += 1
            native += check_native
            passes += 2 not in phases
    print(f"Verified {count} presentations, {passes} trivial, and {native} native decisions.")


if __name__ == "__main__":
    main()
