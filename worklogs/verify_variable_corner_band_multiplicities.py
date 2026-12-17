"""Read variable-width signed corner rows on a native table and its original ribbon."""
from collections import Counter
from random import Random

from verify_prism_registrations_from_trivalent_maps import signature
from verify_reversing_cycle_registrations import (
    assemble, compose, cycles, inverse, make_base, prism, signed_words,
)


def check(k, widths, rng):
    a, b = make_base(prism(k))
    sites = list(cycles(a))
    shuffle = list(range(k))
    rng.shuffle(shuffle)
    p, letters, _ = assemble(a, [(sites[i], sites[k+shuffle[i]], rng.randrange(3))
                                 for i in range(k)])
    q = compose(inverse(a), p)
    face = compose(b, a)
    lanes = [[] for _ in a]
    size = len(a)
    for i, j in enumerate(q):
        if i < j:
            count = rng.choice(widths)
            for x in (i, j):
                lanes[x] = list(range(size, size+count))
                size += count
    rotation, comparison, reversal = ([-1]*size for _ in range(3))
    inherited = [0]*size
    for i in range(len(a)):
        path = [i, *lanes[i], a[i]]
        for x, y in zip(path, path[1:]):
            rotation[x] = y
            inherited[x] = letters[i]
        comparison[i], reversal[i] = b[i], p[i]
        for x, y in zip(lanes[i], reversed(lanes[q[i]])):
            reversal[x] = y
    # A partial disk matching can leave ends as native reflection stubs.
    for disk in cycles(face):
        open_slots = [v for i in disk for v in lanes[i]]
        for v in open_slots:
            comparison[v] = v
        while len(open_slots) >= 2:
            pos = rng.randrange(len(open_slots)-1)
            x, y = open_slots[pos:pos+2]
            del open_slots[pos:pos+2]
            if rng.randrange(4):
                comparison[x], comparison[y] = y, x
    assert compose(reversal, compose(rotation, reversal)) == inverse(rotation)
    assert sum(len(list(cycles(row))) for row in (
        rotation, comparison, compose(inverse(rotation), comparison))) == size+2
    expected = Counter(signature(w) for w in signed_words(b, p, letters))
    new_sites = set(range(len(a), size))
    while new_sites:
        first = next(iter(new_sites))
        walk = []
        x = first
        while x in new_sites:
            new_sites.remove(x)
            walk.append(inherited[x])
            x = comparison[reversal[x]]
        assert x == first
        expected[signature(walk)] += 1
    actual = Counter(signature(w) for w in signed_words(comparison, reversal, inherited))
    assert actual == expected


if __name__ == '__main__':
    random = Random(30693)
    for n in range(3, 10):
        for available in ((0, 1, 2, 3), (0, 0, 0, 5), (2,), (1, 7)):
            for _ in range(4):
                check(n, available, random)
    print('Checked 112 variable-width registrations including seven-lane bands.')
