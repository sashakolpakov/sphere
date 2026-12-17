"""Check the centrality certificate and the odd homology splitting."""
from collections import Counter
from math import gcd, prod

from verify_growing_common_power_roots import compose, cycles, inverse
from verify_plane_edge_pairing_commutator_transfer import (
    edge_group, edge_pairings, half_group, small_plane_maps, sphere,
)


def quartet_rows(a, c, h):
    labels = [0] * len(a)
    name = 0
    for i in range(len(a)):
        if labels[i]:
            continue
        name += 1
        labels[i] = labels[c[i]] = name
        labels[h[i]] = labels[c[h[i]]] = -name
    ai = inverse(a)
    k = compose(h, compose(a, compose(h, ai)))
    seen = set()
    for orbit in cycles(k):
        if orbit[0] not in seen:
            seen.update(h[i] for i in orbit)
            yield tuple(x for i in orbit for x in (-labels[i], labels[ai[i]]))


def binary_rank(rows):
    pivots = {}
    for v in rows:
        while v:
            p = v.bit_length()
            if p not in pivots:
                pivots[p] = v
                break
            v ^= pivots[p]
    return len(pivots)


def binary_test(words, n):
    rows = []
    augmented = []
    for word in words:
        v = 0
        for x in word:
            v ^= 1 << (abs(x) - 1)
        rhs = (sum(1 if x > 0 else -1 for x in word) // 2) % 2
        rows.append(v)
        augmented.append(v | rhs << n)
    return binary_rank(rows) == n - 1 and binary_rank(augmented) == n


def power_blocks(word):
    reduced = []
    for x in word:
        if reduced and reduced[-1] == -x:
            reduced.pop()
        else:
            reduced.append(x)
    while len(reduced) > 1 and reduced[0] == -reduced[-1]:
        reduced = reduced[1:-1]
    blocks = []
    for x in reduced:
        name, step = abs(x), 1 if x > 0 else -1
        if blocks and blocks[-1][0] == name:
            blocks[-1] = (name, blocks[-1][1] + step)
        else:
            blocks.append((name, step))
    if len(blocks) > 1 and blocks[-1][0] == blocks[0][0]:
        name, exponent = blocks.pop()
        blocks[0] = (name, exponent + blocks[0][1])
    return blocks


def odd_central_certificate(words, n):
    neighbours = {i: set() for i in range(1, n + 1)}
    centralizes = {i: set() for i in neighbours}
    for word in words:
        blocks = power_blocks(word)
        if len(blocks) == 2:
            (i, a), (j, b) = blocks
            if a % 2 and b % 2:
                neighbours[i].add(j)
                neighbours[j].add(i)
        if len(blocks) == 4:
            (i, a), (j, b), (k, c), (l, d) = blocks
            if i == k and j == l and a == -c and b == -d:
                if a % 2 and abs(b) == 1:
                    centralizes[i].add(j)
                if b % 2 and abs(a) == 1:
                    centralizes[j].add(i)
    pending = set(neighbours)
    while pending:
        todo = [pending.pop()]
        for i in todo:
            new = pending & neighbours[i]
            todo.extend(new)
            pending.difference_update(new)
        if len(set(todo).union(*(centralizes[i] for i in todo))) == n:
            return True
    return False


def factors(ab):
    return [int(str(ab.invariantFactor(i))) for i in range(ab.countInvariantFactors())]


def check_pair(a, c, h, counts):
    n = len(a) // 4
    words = list(quartet_rows(a, c, h))
    binary = binary_test(words, n)
    small = half_group(a, c, h).abelianisation()
    full = edge_group(a, c, h).abelianisation()
    assert binary == (small.rank() == 0 and gcd(prod(factors(small)), 4) == 2)
    assert binary == (full.rank() == 0 and prod(factors(full)) % 2 == 1)
    assert small.isZn(2) == full.isTrivial()
    if binary:
        odd = [d // gcd(d, 2) for d in factors(small)]
        assert factors(full) == sorted(d for d in odd * 2 if d > 1)
    certified = binary and odd_central_certificate(words, n)
    x = compose(a, compose(h, compose(inverse(a), h)))
    actual = sphere((tuple(range(len(a))), a, compose(a, c), x))
    assert not certified or actual
    counts["pairings"] += 1
    counts["spheres"] += actual
    counts["certified"] += certified


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--edges", type=int, choices=(2, 4, 6), default=4)
    for darts, maps in small_plane_maps(parser.parse_args().edges):
        c = tuple(i ^ 1 for i in range(darts))
        pairings = tuple(edge_pairings(c))
        counts = Counter()
        for a in maps:
            for h in pairings:
                check_pair(a, c, h, counts)
        print(darts // 2, "map edges", dict(counts), flush=True)
