"""Test the unordered residue decoder and the four-pass crossing calculation."""

from itertools import permutations, product
from random import Random


def residue(linking):
    return 1 if linking % 2 else linking % 4


def binary_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            pivot = row.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = row
                break
            row ^= pivots[pivot]
    return len(pivots)


def decode(matrix, has_tail):
    size = len(matrix)
    neighbours = [{j for j in range(size) if matrix[i][j] == 1}
                  for i in range(size)]
    separator, = [i for i in range(size) if not neighbours[i]]
    anchors = [j for j in range(size) if j != separator and matrix[separator][j] == 0]
    later = [j for j in range(size) if matrix[separator][j] == 2]
    classes = {a: neighbours[a] | {a} for a in anchors}
    representative = {a: next(i for i in later if i in members)
                      for a, members in classes.items()}
    labels = {a: 1 + sum(matrix[b][representative[a]] == 2 for b in anchors if b != a)
              for a in anchors}
    assert set(labels.values()) == set(range(1, len(anchors) + 1))
    types = {i: labels[a] for a in anchors for i in classes[a] if i != a}
    assert set(types) == set(later)

    def before(i, j):
        if types[i] == types[j]:
            return False
        return (types[i] < types[j]) == (matrix[i][j] == 2)

    # Delete minimal occurrences. Their types agree even if several are available.
    pending = set(later)
    sequence = []
    while pending:
        ready = [i for i in pending if not any(before(j, i) for j in pending)]
        assert ready and len({types[i] for i in ready}) == 1
        i = ready[0]
        sequence.append(types[i])
        pending.remove(i)
    if has_tail:
        assert sequence[-len(anchors):] == list(range(1, len(anchors) + 1))
        del sequence[-len(anchors):]
    return tuple(sequence)


def check(word, alphabet, has_tail, rng):
    letters = list(range(1, alphabet + 1))
    sequence = letters + [0] + list(word) + (letters if has_tail else [])
    size = len(sequence)
    # The chronological input travels to decreasing type packets.
    # Random tie order and pure crossings may change the signed link numbers.
    shuffled = list(range(size))
    rng.shuffle(shuffled)
    arrival_order = sorted(shuffled, key=lambda i: -sequence[i])
    rank = {i: j for j, i in enumerate(arrival_order)}
    rng.shuffle(shuffled)
    matrix = [[0] * size for _ in range(size)]
    for i in range(size):
        for j in range(i + 1, size):
            crossing_sum = int(rank[i] > rank[j]) + 2 * rng.randint(-20, 20)
            lk = 2 * crossing_sum + int(sequence[i] == sequence[j])
            colour = residue(lk)
            expected = 1 if sequence[i] == sequence[j] else 2 * (sequence[i] < sequence[j])
            assert colour == expected
            u, v = shuffled[i], shuffled[j]
            matrix[u][v] = matrix[v][u] = colour
    assert decode(matrix, has_tail) == tuple(word)
    if alphabet >= 2:
        for label in letters:
            members = [i for i in range(size) if sequence[i] == label]
            others = [i for i in range(size) if sequence[i] != label]
            rows = [sum(1 << k for k, j in enumerate(others)
                        if matrix[shuffled[i]][shuffled[j]] == 2) for i in members]
            runs = sum(i == 0 or sequence[i - 1] != label for i in members)
            assert binary_rank(rows) == runs
    if not has_tail:
        cores = {label: [shuffled[i] for i, symbol in enumerate(sequence) if symbol == label]
                 for label in letters}
        for i in letters:
            for j in letters[i:]:
                rows = [sum(1 << k for k, v in enumerate(cores[j]) if matrix[u][v] == 2)
                        for u in cores[i]]
                assert binary_rank(rows) == 1 + (word.index(i) < word.index(j))


def check_braid(word, alphabet, rng, positive):
    header = list(range(1, alphabet + 1))
    sequence = header + [0] + list(word) + header
    size = len(sequence)
    target = list(range(size))
    if not positive:
        rng.shuffle(target)
    target.sort(key=lambda i: -sequence[i])
    sites = list(range(size))
    braid = []

    def swap(i, sign):
        braid.append((i, sign))
        sites[i], sites[i + 1] = sites[i + 1], sites[i]

    if not positive:
        for _ in range(3 * size):
            swap(rng.randrange(size - 1), rng.choice((-1, 1)))
    for i, component in enumerate(target):
        j = sites.index(component)
        while j > i:
            swap(j - 1, 1)
            j -= 1

    twist = []
    start = 0
    while start < size:
        end = start + 1
        while end < size and sequence[target[start]] == sequence[target[end]]:
            end += 1
        twist.extend([(j, 1) for j in range(start, end - 1)] * (end - start))
        start = end

    sites = list(range(size))
    crossings = [[0] * size for _ in range(size)]
    for i, sign in braid + twist + braid[::-1] + braid + braid[::-1]:
        a, b = sites[i:i + 2]
        crossings[a][b] += sign
        crossings[b][a] += sign
        sites[i], sites[i + 1] = b, a
    assert sites == list(range(size))
    for i in range(size):
        for j in range(i + 1, size):
            assert crossings[i][j] % 2 == 0
            lk = crossings[i][j] // 2
            expected = 1 if sequence[i] == sequence[j] else 2 * (sequence[i] < sequence[j])
            assert residue(lk) == expected
            if positive:
                assert lk == expected


def main():
    rng = Random(417)
    count = 0
    for alphabet in range(1, 5):
        for length in range(6):
            for word in product(range(1, alphabet + 1), repeat=length):
                check(word, alphabet, True, rng)
                count += 1
    for alphabet in range(1, 8):
        for perm in permutations(range(1, alphabet + 1)):
            check(perm, alphabet, False, rng)
            count += 1
    braid_count = 0
    for alphabet in range(2, 7):
        for _ in range(20):
            word = [rng.randint(1, alphabet) for _ in range(10)]
            for positive in (False, True):
                check_braid(word, alphabet, rng, positive)
                braid_count += 1
    print(f"Verified decoding of {count} relabelled word and permutation matrices, "
          "and the cross ranks for every instance with at least two letters.")
    print(f"Verified the closed four-pass crossing sums on {braid_count} braid diagrams.")
    print("Verified the genus-two pairing ranks for every permutation through size seven.")


if __name__ == "__main__":
    main()
