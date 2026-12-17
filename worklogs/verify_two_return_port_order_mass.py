"""Compare the named Euler count to pairs of unsigned noncrossing partitions."""

from collections import Counter
from itertools import combinations, permutations, product
from math import comb, factorial


def compose(a, b):
    return tuple(a[j] for j in b)


def inverse(a):
    out = [0] * len(a)
    for i, j in enumerate(a):
        out[j] = i
    return tuple(out)


def cycles(a):
    unseen = set(range(len(a)))
    pieces = []
    while unseen:
        p = min(unseen)
        block = []
        while p in unseen:
            block.append(p)
            unseen.remove(p)
            p = a[p]
        pieces.append(tuple(block))
    return pieces


def noncrossing(a):
    blocks = cycles(a)
    if any(tuple(sorted(block)) != block for block in blocks):
        return False
    colour = {i: j for j, block in enumerate(blocks) for i in block}
    return all(colour[i] != colour[k] or colour[j] != colour[l] or colour[i] == colour[j]
               for i, j, k, l in combinations(range(len(a)), 4))


def verify(q):
    group = list(permutations(range(q)))
    roots = [e for e in group if len(cycles(e)) == 1]
    pages = [a for a in group if noncrossing(a)]
    admissible = {a: {e for e in roots if len(cycles(a)) + len(cycles(compose(inverse(a), e))) == q + 1}
                  for a in group}
    page_count = Counter(len(cycles(a)) for a in pages)
    assert all(page_count[i] == comb(q, i) * comb(q, i - 1) // q for i in range(1, q + 1))
    types = {}
    sizes = []
    for a, b in product(group, repeat=2):
        if (a, b) in types:
            continue
        orbit = {(compose(compose(t, a), inverse(t)), compose(compose(t, b), inverse(t))) for t in group}
        for copy in orbit:
            types[copy] = len(sizes)
        sizes.append(len(orbit))
    mass = Counter(types[a, b] for a, b in product(pages, repeat=2))
    for (a, b), joint_type in types.items():
        centralizer = factorial(q) // sizes[joint_type]
        assert q * len(admissible[a] & admissible[b]) == centralizer * mass[joint_type]
    return len(types), len(sizes), sum(mass.values())


if __name__ == '__main__':
    for degree in range(1, 6):
        print(degree, *verify(degree))
