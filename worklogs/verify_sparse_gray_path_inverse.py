"""Replay the Gray-path inverse on relabelled simple residual graphs."""

from collections import defaultdict
from itertools import pairwise, product
from random import Random

from verify_one_retirement_per_cube_face import reporters
from verify_sparse_cube_disk_collapses import disk, edge, excess_reporters, square_edges


def replay(d, probability, rng):
    count = 1 << d
    reporter_sites = reporters(d)
    source = {}
    owners = {}
    users = defaultdict(set)
    for r in sorted(reporter_sites):
        if rng.random() >= probability:
            continue
        evens = [0, *rng.sample(range(2, d, 2), d // 2 - 1)]
        odds = rng.sample(range(1, d, 2), d // 2)
        order = [i for pair in zip(evens, odds, strict=True) for i in pair]
        source[r] = order
        for square in disk(r, order):
            owners[square] = r
            for e in square_edges(square):
                users[e].add(square)

    deleted = excess_reporters(d, owners)
    deleted |= {r for r, order in source.items() if len(users[edge(r ^ 1, order[1])]) > 1}
    squares = {s for s, r in owners.items() if r not in deleted}
    data = {e for s in squares for e in square_edges(s)}
    advice = {}
    for r, order in source.items():
        if r not in deleted:
            advice[r] = order[1]
            data.remove(edge(r ^ 1, order[1]))
            for i in order[1:]:
                data.remove(edge(r, i))

    # Forget every numerical address. The Gray and data copies have separate roles.
    names = rng.sample(range(count), count)
    path = [names[j ^ (j >> 1)] for j in range(count)]
    gray = defaultdict(list)
    for a, b in pairwise(path):
        gray[a].append(b)
        gray[b].append(a)
    hidden_data = {(names[x], names[x ^ (1 << i)]) for x, i in data}
    previous, current = None, path[0]
    addresses = {}
    for j in range(count):
        addresses[current] = j ^ (j >> 1)
        exits = [v for v in gray[current] if v != previous]
        if exits:
            (successor,) = exits
            previous, current = current, successor
    rays = defaultdict(set)

    def restore_edge(a, b):
        if a in reporter_sites or b in reporter_sites:
            return
        diff = a ^ b
        assert diff.bit_count() == 1
        i = diff.bit_length() - 1
        rays[a].add(i)
        rays[b].add(i)

    for a, b in hidden_data:
        restore_edge(addresses[a], addresses[b])
    for r, j in advice.items():
        restore_edge(r ^ 1, r ^ 1 ^ (1 << j))
    even_mask = sum(1 << i for i in range(0, d, 2))
    recovered = set()
    bits = 0
    for z, directions in rays.items():
        if (z & even_mask).bit_count() % 2 == 0 or (z & ~even_mask).bit_count() % 2 == 0:
            continue
        for i, j in product(sorted(k for k in directions if k % 2 == 0),
                            sorted(k for k in directions if k % 2)):
            square = z & ~(1 << i | 1 << j), min(i, j), max(i, j)
            bits += 1
            if square in squares:  # The single advice bit for this candidate.
                recovered.add(square)
    assert recovered == squares
    gray_steps = {frozenset(pair) for pair in pairwise(path)}
    copies = sum(frozenset(pair) in gray_steps for pair in hidden_data)
    return len(squares), bits, copies


def main():
    rng = Random(261215)
    for d in (4, 6, 8, 10, 12):
        totals = [0, 0, 0]
        for probability in (1 / d, 0.3, 0.5):
            for _ in range(3):
                for j, value in enumerate(replay(d, probability, rng)):
                    totals[j] += value
        assert totals[0] > 0 and totals[1] >= totals[0] and totals[2] > 0
        print(f"d={d}: {totals[0]} squares, {totals[1]} candidate bits, "
              f"{totals[2]} retained parallel Gray/data copies")


if __name__ == "__main__":
    main()
