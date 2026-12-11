"""Recover the chronological inversion comparisons from the compiled green curves."""

from itertools import combinations, permutations, product

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_final_matching_words import matching_data
from verify_stable_portal_word_shuffles import make_words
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


def band_intersections(rows, chords, rank):
    # All inputs here are geometric. The rose labels and the word basis are gone.
    circle = partition_curves(rows, chords)
    index = {name: i for i, name in enumerate(sorted(set(circle.values())))}
    assert len(index) == rank
    band = {}
    for b, row in rows.items():
        v = 0
        for p in row:
            v ^= 1 << index[circle[p]]
        band[b] = v
    return band


def from_green_curves(destinations, rows, chords):
    r = len(destinations)
    h = 2 * r + 2
    band = band_intersections(rows, chords, h + r)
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


def check_direct_portal(destinations, schedule):
    r = len(schedule)
    active, suffix = [()] * r, [()] * r
    for t, u in enumerate(schedule):
        first = tuple(k for k in schedule[:t] if k < u)
        second = tuple(
            k for k in schedule[:t] if destinations[k - 1] < destinations[u - 1]
        )
        active[u - 1] = multiply(second, (-u,), inverse(second))
        suffix[u - 1] = multiply(second, inverse(first))
    order = tuple(sorted(schedule, key=lambda i: destinations[i - 1]))
    words = make_words(active, suffix)
    words[0] = multiply(schedule, inverse(suffix[0]))
    rows, chords, _, _ = compile_certificate(order, words)
    bands = band_intersections(rows, chords, r)
    solve = coordinates([bands[2 * i - 1] for i in range(1, r + 1)])
    q = 0
    masks = [0] * r
    for i in range(r, 0, -1):
        q ^= bands[2 * i]
        masks[i - 1] = solve(q)
    read = tuple(
        bool(masks[b] & (1 << a))
        for a, b in combinations(range(r), 2)
        if destinations[a] > destinations[b]
    )
    assert read == comparison_mask(destinations, schedule)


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
                check_direct_portal(dest, schedule)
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
    # Each bank independently chooses two sites for the first of two batches.
    # A single clock distinguishes the two batches even when their union is
    # the same matching as for a different pair of partitions.
    sites = {1, 2, 3, 4}
    records = set()
    for left, right in product(combinations(sorted(sites), 2), repeat=2):
        last_left = sorted(sites - set(left))
        last_right = sorted(sites - set(right))
        matching = dict(zip((*left, *last_left), (*right, *last_right)))
        dest = (*(matching[u] + 1 for u in sorted(sites)), 1)
        schedule = (*left, 5, *last_left)
        _, order, words, _ = matching_data(dest, schedule)
        rows, chords, _, _ = compile_certificate(order, words)
        orientation = from_green_curves(dest, rows, chords)
        inversions = [
            edge
            for edge in combinations(range(1, 6), 2)
            if dest[edge[0] - 1] > dest[edge[1] - 1]
        ]
        before_clock = {
            a for (a, b), before in zip(inversions, orientation) if b == 5 and before
        }
        assert before_clock == set(left)
        assert {dest[u - 1] - 1 for u in before_clock} == set(right)
        records.add((order, orientation))
    assert len(records) == 36
    print(
        f"{count} matching histories read from green chords, including {prunings} "
        f"with pruning; {len(distinct)} clock assignments at one order; "
        f"{len(records)} ordered partition pairs recovered on variable orders"
    )


if __name__ == "__main__":
    main()
