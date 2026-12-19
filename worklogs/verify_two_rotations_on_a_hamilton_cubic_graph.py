"""Compare signed edge words in the six-slot action and the two rotation systems."""

from collections import Counter
from random import Random


def connect(mapping, a, b):
    assert a != b and a not in mapping and b not in mapping
    mapping[a], mapping[b] = b, a


def cyclic_word(word):
    inverse = [-v for v in reversed(word)]
    return min(tuple(w[j:] + w[:j]) for w in (word, inverse) for j in range(len(w)))


def return_words(turn, across, letter):
    unseen = set(across)
    words = Counter()
    while unseen:
        origin = current = min(unseen)
        word = []
        while True:
            other = across[current]
            unseen.remove(current)
            unseen.remove(other)
            word.append(letter[current[:2]])
            current = turn[other]
            if current == origin:
                break
        words[cyclic_word(word)] += 1
    return words


def turns_at_vertex(turn, v, order, width):
    for a, b in zip(order, order[1:] + order[:1]):
        for j in range(width):
            connect(turn, (v, a, width + j), (v, b, width - 1 - j))


def face_words(edges, letter, side, width):
    turn, across = {}, {}
    for v, bit in enumerate(side):
        order = (0, 1, 2) if width == 3 or not bit else (0, 2, 1)
        turns_at_vertex(turn, v, order, width)
    for first, second in edges:
        if width == 1:
            parameter = 1
        elif first[1] == 2:
            parameter = 5
        else:
            i, j = first[0], second[0]
            twisted = side[i] ^ side[j]
            parameter = ((0, 3), (4, 1))[i % 2][twisted]
        for slot in range(2 * width):
            connect(
                across,
                (*first, slot),
                (*second, (parameter - slot) % (2 * width)),
            )
    return return_words(turn, across, letter)


def check(mate, side):
    n = len(mate)
    assert n % 4 == 0
    edges = [((i, 1), ((i + 1) % n, 0)) for i in range(n)]
    for i, j in enumerate(mate):
        assert mate[j] == i and j != i and (i - j) % 2 == 0
        assert side[j] == side[i]
        if i < j:
            edges.append(((i, 2), (j, 2)))
    letter = {}
    for name, (a, b) in enumerate(edges, 1):
        letter[a], letter[b] = name, -name
    native = face_words(edges, letter, side, 3)
    majority = face_words(edges, letter, side, 1)
    minority = face_words(edges, letter, [u ^ (i % 2) for i, u in enumerate(side)], 1)
    assert native == majority + majority + minority


def examples():
    rng = Random(731)
    checked = 0
    for n in (4, 8, 12, 24, 48, 100):
        for _ in range(12):
            mate, side = [None] * n, [None] * n
            for parity in (0, 1):
                bank = list(range(parity, n, 2))
                rng.shuffle(bank)
                for i, j in zip(bank[::2], bank[1::2]):
                    mate[i], mate[j] = j, i
                    side[i] = side[j] = rng.randrange(2)
            check(mate, side)
            checked += 1
    return checked


def count_faces(rotation, mate):
    unseen = set(mate)
    count = 0
    while unseen:
        count += 1
        dart = next(iter(unseen))
        while dart in unseen:
            unseen.remove(dart)
            dart = rotation[mate[dart]]
    return count


def check_star_change():
    rng = Random(97)
    checked = 0
    for q in (2, 4, 8, 12):
        n = 2 * q
        # Old darts are even so their new neighbour can be inserted at an odd dart.
        darts = list(range(0, 2 * n, 2))
        old_rotation = dict(zip(darts, darts[1:] + darts[:1]))
        for _ in range(160):
            shuffled = rng.sample(darts, n)
            mate = {}
            for a, b in zip(shuffled[::2], shuffled[1::2]):
                connect(mate, a, b)
            if count_faces(old_rotation, mate) != 1:
                continue
            root = darts[0]
            current = root
            marked = []
            unused = set(darts)
            while True:
                next_dart = old_rotation[mate[current]]
                if current in unused:
                    unused.difference_update((current, mate[current]))
                    # Mark the gap immediately before the next departing dart.
                    marked.append(next_dart)
                current = next_dart
                if current == root:
                    break
            assert len(marked) == q and root not in marked
            root_ends = [2 * n + j for j in range(q)]
            new_ends = [i + 1 for i in marked]
            for a, b in zip(root_ends, reversed(new_ends)):
                connect(mate, a, b)
            order = list(root_ends)
            marked_set = set(marked)
            for i in darts:
                if i in marked_set:
                    order.append(i + 1)
                order.append(i)
            rotation = dict(zip(order, order[1:] + order[:1]))
            assert count_faces(rotation, mate) == q + 1
            new_order = [d for d in order if d not in old_rotation]
            new_rotation = dict(zip(new_order, new_order[1:] + new_order[:1]))
            new_mate = {d: mate[d] for d in new_order}
            assert count_faces(new_rotation, new_mate) == 1
            checked += 1
    assert checked > 0
    return checked


if __name__ == "__main__":
    print(f"Verified both signed cyclic word systems on {examples()} inputs.")
    print(f"Verified the single-face basis change on {check_star_change()} inputs.")
