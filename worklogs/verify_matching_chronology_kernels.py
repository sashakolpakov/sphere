"""Recover the chronological inversion comparisons from the compiled green curves."""

from itertools import combinations, permutations, product

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_final_matching_words import matching_data
from verify_two_face_portal_word_certificates import (
    compile_certificate,
    partition_curves,
)


def comparison_mask(destinations, schedule):
    time = {u: t for t, u in enumerate(schedule)}
    return tuple(
        time[a] < time[b]
        for a, b in combinations(range(1, len(destinations) + 1), 2)
        if destinations[a - 1] > destinations[b - 1]
    )


def canonical_words(words, h, events):
    images = {j: (j,) for j in range(1, h + 1)}
    for u, _, _, v_prefix, y in events:
        prefix = evaluate(v_prefix, images)
        images[y] = multiply(inverse(prefix), (h + u,), prefix)
    return tuple(evaluate(words[b], images) for b in range(len(words)))


def coordinates(vectors):
    pivots = {}

    def reduce_vector(v):
        mask = 0
        while v and v.bit_length() in pivots:
            p, coordinates = pivots[v.bit_length()]
            mask ^= coordinates
            v ^= p
        return v, mask

    for i, vector in enumerate(vectors):
        remainder, mask = reduce_vector(vector)
        assert remainder, "the marked homology classes must form a basis"
        pivots[remainder.bit_length()] = (remainder, mask ^ (1 << i))

    def solve(vector):
        remainder, mask = reduce_vector(vector)
        assert not remainder
        return mask

    return solve


def from_green_curves(destinations, rows, chords):
    # All inputs here are geometric. The rose labels and the word basis are gone.
    r = len(destinations)
    h = 2 * r + 2
    circle = partition_curves(rows, chords)
    index = {name: i for i, name in enumerate(sorted(set(circle.values())))}
    assert len(index) == h + r
    band = {}
    for b, row in rows.items():
        v = 0
        for p in row:
            v ^= 1 << index[circle[p]]
        band[b] = v
    x = [0]
    for j in range(1, h + 1):
        natural_index = j + min(j - 1, r)
        x.append(x[-1] ^ band[2 * natural_index - 1])
    private = [band[4 * u - 1] for u in range(1, r + 1)]
    solve = coordinates([*x[1:], *private])
    masks = []
    for u, dest in enumerate(destinations, 1):
        natural_index = 2 * u - 1
        c = solve(x[u] ^ band[2 * natural_index] ^ x[r + dest])
        assert c % (1 << h) == 0
        masks.append(c >> h)
    result = []
    for a, b in combinations(range(r), 2):
        read_a = bool(masks[a] & (1 << b))
        read_b = bool(masks[b] & (1 << a))
        if destinations[a] > destinations[b]:
            assert read_a != read_b
            result.append(read_b)
        else:
            assert not read_a and not read_b
    return tuple(result)


def main():
    count = 0
    prunings = 0
    for r in (2, 3, 4):
        sites = tuple(range(1, r + 1))
        for dest in permutations(sites):
            seen = {}
            for schedule in permutations(sites):
                h, order, words, events = matching_data(dest, schedule)
                mask = comparison_mask(dest, schedule)
                canonical = canonical_words(words, h, events)
                assert seen.setdefault(mask, canonical) == canonical
                rows, chords, _, discarded = compile_certificate(order, words)
                assert from_green_curves(dest, rows, chords) == mask
                count += 1
                prunings += discarded > 0
            assert len(seen) == len(set(seen.values()))
    # Every independent bin assignment survives in one fixed two-block order.
    p, m = 4, 2
    dest = (*range(m + 1, m + p + 1), *range(1, m + 1))
    distinct = set()
    for assignment in product(range(m + 1), repeat=p):
        schedule = []
        for j in range(m + 1):
            schedule.extend(i for i, a in enumerate(assignment, 1) if a == j)
            if j < m:
                schedule.append(p + j + 1)
        _, order, words, _ = matching_data(dest, schedule)
        rows, chords, _, _ = compile_certificate(order, words)
        distinct.add(from_green_curves(dest, rows, chords))
    assert len(distinct) == (m + 1) ** p
    print(
        f"{count} matching histories read from green chords, including {prunings} "
        f"with pruning; {len(distinct)} clock assignments distinguished at one order"
    )


if __name__ == "__main__":
    main()
