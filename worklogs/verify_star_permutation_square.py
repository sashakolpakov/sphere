"""Compare the squared-permutation chord test with literal return surgery."""

from collections import Counter
from itertools import permutations
from math import comb, factorial

from verify_paired_block_separator import cycle, cycles, inverse, split
from verify_star_sentinel_reciprocal_handles import add_pair


def site_chart(tau):
    size = len(tau)
    u, v = cycle(list(range(size))), list(range(size))
    packets = []
    for i, target in enumerate(tau):
        u, v, pair = add_pair(u, v, i, target)
        packets.append(pair)
    return u, v, packets


def face(u, v):
    return [v[i] for i in inverse(u)]


def cross(first, second):
    a, b = first
    c, d = second
    return a < c < b < d or c < a < d < b


def attempt(u, v, packets, predecessor, sites):
    for i in sites:
        a, b = packets[i][1], packets[predecessor[i]][0]
        for p, source, target in ((u, a, i), (v, b, i), (face(u, v), a, b)):
            if not any(source in row and target in row for row in cycles(p)):
                return False
        u, v = split(u, a, i), split(v, b, i)
    if len(sites) == len(packets):
        q = face(u, v)
        assert len(cycles(u)) + len(cycles(v)) + len(cycles(q)) - len(u) == 2
        connected = {0}
        queue = [0]
        while queue:
            i = queue.pop()
            for j in (u[i], v[i]):
                if j not in connected:
                    connected.add(j)
                    queue.append(j)
        assert len(connected) == len(u)
    return True


def root_count(square):
    multiplicities = Counter(map(len, cycles(square)))
    count = 1
    for length, number in multiplicities.items():
        ways = 0
        for pairs in range(number // 2 + 1):
            singles = number - 2 * pairs
            if length % 2 == 0 and singles:
                continue
            ways += factorial(number) * length**pairs // (
                factorial(singles) * 2**pairs * factorial(pairs)
            )
        count *= ways
    return count


def check(size):
    squares = Counter()
    passing_permutations = 0
    subsets = 0
    for tau in permutations(range(size)):
        squares[tuple(tau[i] for i in tau)] += 1
        u, v, packets = site_chart(tau)
        q = face(u, v)
        predecessor = inverse(tau)
        for h in range(size):
            outgoing, incoming = packets[h][0], packets[predecessor[h]][1]
            assert q[(h + 1) % size] == outgoing
            assert q[outgoing] == incoming and q[incoming] == h
        circle, = cycles(q)
        positions = {i: k for k, i in enumerate(circle)}
        chords = [sorted((positions[packets[i][1]], positions[(predecessor[i] + 1) % size]))
                  for i in range(size)]
        for mask in range(1 << size):
            sites = [i for i in range(size) if mask & (1 << i)]
            predicted = all(not cross(chords[i], chords[j]) for i in sites for j in sites if j < i)
            assert attempt(u, v, packets, predecessor, sites) == predicted
            assert attempt(u, v, packets, predecessor, sites[::-1]) == predicted
            subsets += 1

    # Count possible block pairings before imposing the square-root requirement.
    for p in permutations(range(size)):
        assert squares[p] == root_count(p)
        chords = [sorted((2 * i, 2 * p[i] + 1)) for i in range(size)]
        if all(not cross(chords[i], chords[j]) for i in range(size) for j in range(i)):
            passing_permutations += 1
    assert passing_permutations == comb(2 * size, size) // (size + 1)
    return subsets


if __name__ == "__main__":
    total = sum(check(size) for size in range(1, 7))
    print(f"PASS: {total:,} selected sets in both orders, square-root fibres, terminal links and Catalan counts")
