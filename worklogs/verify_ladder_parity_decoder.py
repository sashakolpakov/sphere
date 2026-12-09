"""Exhaustive ladder decoder and small binary-cut-rank checks.

Use datum BEFORE the i-th guard, as in the ladder theorem note. For every
permutation through size eight, randomly relabel the inversion graph and
decode from adjacency alone. For n<=3, compute every nontrivial unordered
cut's exact F_2 rank. No third-party packages or topology tests are used.
"""

from collections import Counter
from itertools import permutations
from math import factorial
from random import Random


def ladder_orders(q):
    """Orders on b_1,...,b_q,w_1,...,w_q, represented by integers."""
    black, white = list(range(q)), list(range(q, 2 * q))
    first, second = black[:2], white[:2]
    for j in range(q - 2):
        first.extend((white[j], black[j + 2]))
        second.extend((black[j], white[j + 2]))
    first.extend(white[-2:])
    second.extend(black[-2:])
    return first, second


def inversion_graph(first, second):
    size = len(first)
    assert sorted(first) == sorted(second) == list(range(size))
    position = [0] * size
    for i, vertex in enumerate(second):
        position[vertex] = i
    adjacency = [0] * size
    for i, u in enumerate(first):
        for v in first[i + 1 :]:
            if position[u] > position[v]:
                adjacency[u] |= 1 << v
                adjacency[v] |= 1 << u
    return adjacency


def guarded_graph(pi):
    """pi uses labels 1,...,n; the result has 3n+8 vertices."""
    n, q = len(pi), len(pi) + 4
    guard_first, guard_second = ladder_orders(q)
    first = []
    for i, guard in enumerate(guard_first):
        if i < n:
            first.append(2 * q + i)  # d_(i+1), BEFORE guard i+1
        first.append(guard)
    second = guard_second + [2 * q + i - 1 for i in pi]
    return inversion_graph(first, second)


def random_relabelling(adjacency, rng):
    """Do not give the decoder the randomly chosen vertex map."""
    names = list(range(len(adjacency)))
    rng.shuffle(names)
    result = [0] * len(adjacency)
    for old_u, neighbours in enumerate(adjacency):
        new_neighbours = 0
        while neighbours:
            bit = neighbours & -neighbours
            new_neighbours |= 1 << names[bit.bit_length() - 1]
            neighbours ^= bit
        result[names[old_u]] = new_neighbours
    return result


def decode(adjacency):
    """Recover pi without a supplied bank order or marked guard."""
    size = len(adjacency)
    assert (size - 8) % 3 == 0
    n = (size - 8) // 3
    q = n + 4
    guard_mask, data = 0, []
    for vertex, neighbours in enumerate(adjacency):
        degree = neighbours.bit_count()
        if degree <= n + 3:
            guard_mask |= 1 << vertex
        else:
            assert degree >= n + 9
            data.append(vertex)
    assert guard_mask.bit_count() == 2 * q and len(data) == n

    named_data = {}
    for vertex in data:
        guard_degree = (adjacency[vertex] & guard_mask).bit_count()
        name = 2 * q + 1 - guard_degree
        assert 1 <= name <= n and name not in named_data
        named_data[name] = vertex
    assert set(named_data) == set(range(1, n + 1))

    # With the first order recovered, each inversion decides the order
    # of its two endpoints in the second bank.
    second = [None] * n
    for i, vertex in named_data.items():
        preceding = 0
        for j, other in named_data.items():
            if j != i:
                adjacent = bool(adjacency[vertex] & (1 << other))
                preceding += (j < i) != adjacent
        assert second[preceding] is None
        second[preceding] = i
    assert all(i is not None for i in second)
    return tuple(second)


def binary_cut_rank(adjacency, left):
    """Exact Gaussian elimination on the crossing matrix."""
    right = ((1 << len(adjacency)) - 1) ^ left
    basis = {}
    while left:
        bit = left & -left
        row = adjacency[bit.bit_length() - 1] & right
        left ^= bit
        while row:
            pivot = row.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = row
                break
            row ^= basis[pivot]
    return len(basis)


def all_nontrivial_cut_ranks(adjacency):
    """Both sides have >=2 vertices; count once by putting 0 on left."""
    size = len(adjacency)
    histogram = Counter()
    for left in range(1, 1 << size, 2):
        if 2 <= left.bit_count() <= size - 2:
            rank = binary_cut_rank(adjacency, left)
            assert rank >= 2, (size, left, rank)
            histogram[rank] += 1
    assert sum(histogram.values()) == (1 << (size - 1)) - size - 1
    return histogram


def check_ladder_representation(q):
    first, second = ladder_orders(q)
    adjacency = inversion_graph(first, second)
    for i in range(q):
        expected = sum(1 << (q + j) for j in range(q) if abs(i - j) <= 1)
        assert adjacency[i] == expected
    assert sum(row.bit_count() for row in adjacency) == 2 * (3 * q - 2)


def main():
    rng = Random(20261209)
    total_permutations = total_cuts = 0
    for n in range(1, 9):
        check_ladder_representation(n + 4)
        checked, cut_ranks = 0, Counter()
        for pi in permutations(range(1, n + 1)):
            adjacency = random_relabelling(guarded_graph(pi), rng)
            assert decode(adjacency) == pi, (n, pi)
            checked += 1
            if n <= 3:
                cut_ranks.update(all_nontrivial_cut_ranks(adjacency))
        assert checked == factorial(n)
        total_permutations += checked
        total_cuts += sum(cut_ranks.values())
        report = f"n={n}: {checked} relabelled permutations decoded"
        if cut_ranks:
            counts = ", ".join(f"{rank}:{count}" for rank, count in sorted(cut_ranks.items()))
            report += f"; {sum(cut_ranks.values())} cuts; rank histogram {{{counts}}}"
        print(report, flush=True)
    assert total_permutations == 46233
    assert total_cuts == 410474
    print(
        f"PASS: {total_permutations} permutations, each randomly relabelled; "
        f"{total_cuts} nontrivial unordered cuts, all with F_2 rank >= 2."
    )


if __name__ == "__main__":
    main()
