"""Compare the return words with the appended-column test for tied switches."""

from itertools import product
from random import Random

from verify_wheel_registration_counts import cycles, rank


def check(walks, pairs, parity):
    dimension = len(pairs) * 2
    vertex = sum(walks, [])
    charge = {u: 1 << i for i, pair in enumerate(pairs) for u in pair}
    positions = {u: [i for i, v in enumerate(vertex) if v == u] for u in range(dimension)}
    interlace = [0] * dimension
    for u, (i, j) in positions.items():
        for v in vertex[i + 1:j]:
            interlace[u] ^= 1 << v
    assert all(not col & (1 << i) for i, col in enumerate(interlace))
    assert all(bool(col & 1 << j) == bool(interlace[j] & 1 << i)
               for i, col in enumerate(interlace) for j in range(dimension))
    previous = [None] * len(vertex)
    start = 0
    for walk in walks:
        for j in range(len(walk)):
            previous[start + j] = start + (j - 1) % len(walk)
        start += len(walk)
    base = [previous.index(i) for i in range(len(vertex))]
    appended = [interlace[u] ^ interlace[v] ^ (1 << u) ^ (1 << v) for u, v in pairs]
    for offsets in product((0, 1), repeat=len(pairs)):
        switch = set()
        for (u, v), offset, twist in zip(pairs, offsets, parity):
            if offset:
                switch.add(u)
            if offset ^ twist:
                switch.add(v)
        successor = base.copy()
        for u in switch:
            i, j = positions[u]
            successor[previous[i]], successor[previous[j]] = j, i
        words = []
        for circuit in cycles(successor):
            vector = 0
            for i in circuit:
                vector ^= charge[vertex[i]]
            words.append(vector)
        matrix = [col if i in switch else 1 << i for i, col in enumerate(interlace)]
        r = rank(matrix)
        assert len(words) == len(walks) + dimension - r
        assert rank(words) == rank(matrix + appended) - r
    return 2 ** len(pairs)


def main():
    rng = Random(475388)
    total = 0
    for n in range(1, 9):
        vertices = list(range(2 * n))
        pairs = list(zip(vertices[::2], vertices[1::2]))
        for _ in range(8):
            rng.shuffle(vertices)
            split = rng.randrange(1, 2 * n + 1)
            walks = [vertices[:split] * 2]
            if split < 2 * n:
                walks.append(vertices[split:] * 2)
            for walk in walks:
                rng.shuffle(walk)
            total += check(walks, pairs, [rng.randrange(2) for _ in pairs])
    print(f'Cycle nullities and charged quotient ranks agree on {total} tied masks.')


if __name__ == '__main__':
    main()
