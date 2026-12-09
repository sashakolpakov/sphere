"""Check the two-page reduction on all planar anchors up to simultaneous renaming."""

import argparse
from collections import Counter
from functools import cache
from itertools import permutations, product
from math import comb, factorial

from verify_planar_anchor_schreier_lifts import connected_planar, relative, sphere


def cycles(row):
    remaining = set(range(len(row)))
    result = []
    for point in range(len(row)):
        if point not in remaining:
            continue
        cycle = []
        while point in remaining:
            remaining.remove(point)
            cycle.append(point)
            point = row[point]
        result.append(cycle)
    return result


def inverse(row):
    result = [0] * len(row)
    for point, image in enumerate(row):
        result[image] = point
    return result


def cycle_labels(row):
    labels = [None] * len(row)
    for cycle in cycles(row):
        for point in cycle:
            labels[point] = cycle[0]
    return labels


def port_rotation(q):
    return [3 * j + (i + 1) % 3 for j in range(q) for i in range(3)]


def joint_order(black, white):
    """Merge two black contour cycles through a common face until one remains."""
    contour = list(black)
    while len(cycles(contour)) > 1:
        component = cycle_labels(contour)
        faces = cycles(relative(white, contour))
        left, right = next((face[0], x) for face in faces for x in face
                           if component[x] != component[face[0]])
        contour[left], contour[right] = contour[right], contour[left]
    return contour


def noncrossing_triples(rotation, contour):
    """Read oriented triples and test interleaving pairs of chords on the circle."""
    order, = cycles(contour)
    rank = {x: i for i, x in enumerate(order)}
    chords = []
    for triple in cycles(rotation):
        a, b, c = (rank[x] for x in triple)
        if (b - a) % len(order) >= (c - a) % len(order):
            return False
        for u, v in ((a, b), (a, c), (b, c)):
            chords.append(tuple(sorted((u, v))))
    return not any(a < c < b < d or c < a < d < b
                   for a, b in chords for c, d in chords)


def doubled_cycle(transport, contour):
    """Alternate copies B,W; the second return on B is the given contour."""
    m = len(transport)
    return [m + y for y in transport] + [contour[b] for b in inverse(transport)]


def expanded_anchor(rows):
    q = len(rows[0])
    m = 3 * q
    s = [3 * rows[i][j] + i for j in range(q) for i in range(3)]
    black = port_rotation(q)
    s_inverse = inverse(s)
    white = [s_inverse[black[s[b]]] for b in range(m)]
    assert len(cycles(relative(white, black))) == q + 2
    contour = joint_order(black, white)
    assert noncrossing_triples(black, contour)
    assert noncrossing_triples(white, contour)
    first = contour + list(range(m, 2 * m))
    second = list(range(m)) + [m + x for x in black]
    third = doubled_cycle(s, contour)
    expanded = [first, second, third]
    assert connected_planar(expanded)
    check_incidence_tree(black, contour)
    return expanded, contour


def check_incidence_tree(black, contour):
    # Leaf elimination forces x_b = x_(P^-1 b) for every black port.
    backward = inverse(black)
    complement = [contour[b] for b in backward]
    p_labels, f_labels = cycle_labels(backward), cycle_labels(complement)
    live = set(range(len(black)))
    while live:
        p_degree = Counter(p_labels[b] for b in live)
        f_degree = Counter(f_labels[b] for b in live)
        leaves = {b for b in live if p_degree[p_labels[b]] == 1 or f_degree[f_labels[b]] == 1}
        assert leaves
        live -= leaves


def cyclic_word(word):
    return min(tuple(word[i:] + word[:i]) for i in range(len(word)))


def freely_trivial(word):
    reduced = []
    for x in word:
        if reduced and x == -reduced[-1]:
            reduced.pop()
        else:
            reduced.append(x)
    return not reduced


def check_state(rows, fourth, expanded, contour):
    q = len(fourth)
    m = 3 * q
    t = [3 * fourth[j] + i for j in range(q) for i in range(3)]
    moved = doubled_cycle(t, contour)
    assert len(cycles(moved)) == 1
    backward = inverse(port_rotation(q))
    first_return = relative(expanded[0], moved)
    second_return = relative(expanded[1], moved)
    for b in range(m):
        assert first_return[b] == m + t[b] and first_return[m + t[b]] == b
        partner = m + t[backward[b]]
        assert second_return[b] == partner and second_return[partner] == contour[backward[b]]
    signs = [1 + b // 3 for b in range(m)] + [-1 - b // 3 for b in inverse(t)]
    for page in expanded[:2]:
        returns = cycles(relative(page, moved))
        assert len(cycles(page)) + len(returns) == 2 * m + 1
        assert all(freely_trivial([signs[x] for x in cycle]) for cycle in returns)

    expected = Counter()
    for row in rows:
        for cycle in cycles(relative(row, fourth)):
            word = [1 + j for j in cycle]
            expected[cyclic_word(word)] += 1
            expected[cyclic_word([-x for x in reversed(word)])] += 1
    actual = Counter(cyclic_word([signs[x] for x in cycle])
                     for cycle in cycles(relative(expanded[2], moved)))
    assert actual == expected
    old_sphere = sphere([*rows, fourth])
    assert sphere([*expanded, moved]) == old_sphere, (rows, fourth)
    return old_sphere


def planar_anchors(perms):
    identity = perms[0]
    seen = set()
    for second, third in product(perms, repeat=2):
        rows = [identity, second, third]
        if (second, third) in seen or not connected_planar(rows):
            continue
        for names in perms:
            undone = inverse(names)
            seen.add(tuple(tuple(undone[row[b]] for b in names) for row in rows[1:]))
        yield rows


@cache
def triple_partitions(start, stop):
    """Partition a cyclic interval by splitting along the triple of its first slot."""
    if start == stop:
        return [()]
    partitions = []
    for b in range(start + 1, stop, 3):
        for c in range(b + 1, stop, 3):
            gaps = (triple_partitions(start + 1, b), triple_partitions(b + 1, c),
                    triple_partitions(c + 1, stop))
            partitions.extend(((start, b, c),) + left + middle + right
                              for left, middle, right in product(*gaps))
    return partitions


def triple_permutation(partition):
    row = [None] * (3 * len(partition))
    for a, b, c in partition:
        row[a], row[b], row[c] = b, c, a
    return row


def registrations(source, target):
    for ordered_target in permutations(target):
        for shifts in product(range(3), repeat=len(source)):
            sigma = [None] * (3 * len(source))
            for origin, dest, shift in zip(source, ordered_target, shifts):
                for j, slot in enumerate(origin):
                    sigma[slot] = dest[(j + shift) % 3]
            yield tuple(sigma)


def binary_rank(row_masks):
    pivots = {}
    for mask in row_masks:
        while mask:
            pivot = mask.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = mask
                break
            mask ^= pivots[pivot]
    return len(pivots)


def component_rank_test(q, words):
    """Return the in-scope prediction and number of components with an odd circuit."""
    neighbours = [[] for _ in range(q)]
    killed = {w[0] for w in words if len(w) == 1}
    for word in words:
        if len(word) == 2:
            a, b = word
            neighbours[a].append(b)
            neighbours[b].append(a)
    signs = {}
    columns = [0] * q
    survivors = 0
    in_scope = True
    for root in range(q):
        if root in signs:
            continue
        component = []
        todo = [root]
        signs[root] = 1
        odd = False
        while todo:
            a = todo.pop()
            component.append(a)
            for b in neighbours[a]:
                if b not in signs:
                    signs[b] = -signs[a]
                    todo.append(b)
                elif signs[b] == signs[a]:
                    odd = True
        if odd:
            assert killed.isdisjoint(component)
        if killed.isdisjoint(component):
            if not odd:
                in_scope = False
                continue
            for a in component:
                columns[a] = 1 << survivors
            survivors += 1
    if not in_scope:
        return None, survivors
    row_masks = []
    for word in words:
        if len(word) >= 3:
            mask = 0
            for a in word:
                mask ^= columns[a]
            row_masks.append(mask)
    rank = binary_rank(row_masks)
    assert rank == 0  # The surviving odd components give independent C2 factors.
    return rank == survivors, survivors


def check_refinements(target, outcomes, counts):
    for sigma, is_sphere in outcomes.items():
        if not is_sphere:
            continue
        old_cycles = cycles(sigma)
        for cycle in old_cycles:
            for i, a in enumerate(cycle):
                for b in cycle[:i]:
                    split = list(sigma)
                    split[a], split[b] = split[b], split[a]
                    split = tuple(split)
                    if split in outcomes:
                        assert outcomes[split], (target, sigma, split)
                        counts["transposition refinements"] += 1


def check_partition_ensemble(q, target_index):
    m = 3 * q
    contour = list(range(1, m)) + [0]
    partitions = triple_partitions(0, m)
    assert len(partitions) == comb(m, q) // (2 * q + 1)
    targets = partitions if target_index is None else [partitions[target_index]]
    counts = Counter()
    for target in targets:
        p = triple_permutation(target)
        labels = [None] * m
        for label, triple in enumerate(target):
            for slot in triple:
                labels[slot] = label
        first = contour + list(range(m, 2 * m))
        second = list(range(m)) + [m + x for x in p]
        third = doubled_cycle(list(range(m)), contour)
        anchor = [first, second, third]
        assert connected_planar(anchor) and noncrossing_triples(p, contour)
        outcomes = {}
        for source in partitions:
            source_rotation = triple_permutation(source)
            assert noncrossing_triples(source_rotation, contour)
            check_incidence_tree(source_rotation, contour)
            pinned = 0
            untwisted = 0
            for sigma in registrations(source, target):
                assert all(sigma[source_rotation[b]] == p[sigma[b]] for b in range(m))
                assert sigma not in outcomes
                moved = doubled_cycle(sigma, contour)
                signs = [1 + labels[b] for b in sigma] + [-1 - a for a in labels]
                for page in anchor[:2]:
                    returns = cycles(relative(page, moved))
                    assert len(returns) + len(cycles(page)) == 2 * m + 1
                    assert all(freely_trivial([signs[x] for x in c]) for c in returns)
                words = [[labels[b] for b in c] for c in cycles(sigma)]
                expected = Counter()
                for word in words:
                    signed = [a + 1 for a in word]
                    expected[cyclic_word(signed)] += 1
                    expected[cyclic_word([-x for x in reversed(signed)])] += 1
                actual = Counter(cyclic_word([signs[x] for x in c])
                                 for c in cycles(relative(third, moved)))
                assert actual == expected

                is_sphere = sphere([*anchor, moved])
                outcomes[sigma] = is_sphere
                counts["spheres" if is_sphere else "other"] += 1
                shifts = {(sigma[b] - b) % 3 for b in range(m)}
                if shifts == {0}:
                    untwisted += 1
                else:
                    assert not is_sphere
                if all(any(sigma[b] == b for b in triple) for triple in target):
                    assert is_sphere
                    pinned += 1
                if any(max(Counter(w).values()) == 3 for w in words):
                    assert not is_sphere  # This generator maps onto Z/3.
                    counts["mod-three exclusions"] += 1
                predicted, odd_components = component_rank_test(q, words)
                if odd_components:
                    assert not is_sphere
                    counts["odd-circuit exclusions"] += 1
                    full_matrix = []
                    for word in words:
                        mask = 0
                        for letter in word:
                            mask ^= 1 << letter
                        full_matrix.append(mask)
                    assert q - binary_rank(full_matrix) >= odd_components
                if predicted is not None:
                    assert predicted == is_sphere, (target, sigma, words, predicted)
                    counts["rank test"] += 1
                    if odd_components:
                        counts["positive-rank matrices passing" if predicted
                               else "matrices failing with surviving columns"] += 1
            assert untwisted == factorial(q)
            expected_pinned = sum(
                all(set(a).intersection(b) for a, b in zip(source, ordered))
                for ordered in permutations(target))
            assert pinned == expected_pinned and pinned >= 1
            counts["fixed-slot spheres"] += pinned
        assert len(outcomes) == len(partitions) * 3**q * factorial(q)
        check_refinements(target, outcomes, counts)
    print(f"general q={q} targets={len(targets)} " +
          ", ".join(f"{key}={value}" for key, value in sorted(counts.items())), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-size", type=int, default=4)
    parser.add_argument("--general-partition-size", type=int, metavar="Q",
                        help="also check all input/output triple partitions at Q (try 2 or 3)")
    parser.add_argument("--partition-target", type=int, metavar="INDEX",
                        help="restrict that check to one target; retain all its registrations")
    args = parser.parse_args()
    if args.max_size < 1:
        parser.error("--max-size must be positive")
    if args.general_partition_size is not None and args.general_partition_size < 1:
        parser.error("--general-partition-size must be positive")
    if args.partition_target is not None:
        q = args.general_partition_size
        if q is None or not 0 <= args.partition_target < comb(3 * q, q) // (2 * q + 1):
            parser.error("--partition-target must index a target at --general-partition-size")
    for q in range(1, args.max_size + 1):
        perms = list(permutations(range(q)))
        anchors = 0
        counts = Counter()
        for rows in planar_anchors(perms):
            anchors += 1
            expanded, contour = expanded_anchor(rows)
            for fourth in perms:
                counts[check_state(rows, fourth, expanded, contour)] += 1
        print(f"q={q} anchors={anchors} sphere={counts[True]} other={counts[False]}", flush=True)
    if args.general_partition_size is not None:
        check_partition_ensemble(args.general_partition_size, args.partition_target)


if __name__ == "__main__":
    main()
