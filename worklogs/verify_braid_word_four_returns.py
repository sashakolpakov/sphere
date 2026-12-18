"""Read the braid word, the seam relations, and the two geodesic pages."""

from collections import Counter

from verify_modular_corner_returns import cycles
from verify_pairing_triples_in_the_modular_count import word_class
from verify_phase_port_cyclic_repair import cyclic_reduce, eliminate_short_rows


BRAID_RUNS = ((0, (3, 4), 1), (0, (2,), -1), (0, (0, 1), 1),
              (1, (0,), 1), (1, (1, 2, 3), -1), (1, (4,), 1))
TWO_RUNS = ((0, (0, 1), -1), (0, (2,), 1), (0, (3, 4), -1), (0, (), 1),
            (1, (4, 0), -1), (1, (1,), 1), (1, (2,), -1), (1, (3,), 1))


def build(sigma, two):
    n = len(sigma)
    assert sorted(sigma) == list(range(n)) and sigma[0 if two else -1] == n-1
    runs = TWO_RUNS if two else BRAID_RUNS
    address = {}
    xs, ys = [], []
    size = 0
    for shore, slots, direction in runs:
        indices = range(n) if direction == 1 else reversed(range(n))
        for index in indices:
            for slot in slots:
                address[shore, slot, index] = size
                size += 1
        xs.append(size)
        ys.append(size+1)
        size += 2
    pi, even, odd = (list(range(size)) for _ in range(3))

    def pair(perm, a, b):
        assert a != b and perm[a] == a and perm[b] == b
        perm[a], perm[b] = b, a

    for i, target in enumerate(sigma):
        for slot in range(5):
            pair(pi, address[0, slot, i], address[1, slot, target])
    for shore in range(2):
        for i in range(n):
            for slot in range(4):
                pair((even, odd)[slot % 2], address[shore, slot, i], address[shore, slot+1, i])
    for run in range(len(runs)):
        pair(pi, xs[run], ys[run-1])
    if two:
        pins = ((even, 0), (odd, 2), (odd, 3))
        joins = ((odd, 0, 1), (odd, 4, 7), (odd, 5, 6), (even, 6, 7))
        root_pairs = ((address[0, 4, 0], ys[2]), (address[1, 4, n-1], xs[3]))
    else:
        pins = ((odd, 0), (even, 2), (odd, 3))
        joins = ((odd, 1, 2), (even, 3, 4), (odd, 4, 5))
        root_pairs = ((address[0, 4, n-1], xs[0]), (address[1, 4, n-1], ys[5]))
    for page, run in pins:
        pair(page, xs[run], ys[run-1])
    for page, r, s in joins:
        pair(page, xs[r], ys[s-1])
        pair(page, ys[r-1], xs[s])
    for a, b in root_pairs:
        pair(even, a, b)
    return pi, even, odd, address, xs, ys


def word(letters):
    return word_class(tuple(cyclic_reduce(letters)))


def check(sigma, two=False):
    pi, even, odd, address, xs, ys = build(sigma, two)
    n, size = len(sigma), len(pi)
    root = 0 if two else n-1
    assert size == 10*n + (16 if two else 12)
    for page in (even, odd):
        assert len(cycles(page)) + len(cycles([(d+1) % size for d in page])) == size+1

    labels = [0] * size
    for i, target in enumerate(sigma):
        for slot in range(5):
            labels[address[0, slot, i]] = 0 if i == root else i+1
            labels[address[1, slot, target]] = -labels[address[0, slot, i]]
    if two:
        for r in range(4, 8):
            labels[xs[r]] = TWO_RUNS[r][2] * (n+1)
            labels[ys[r-1]] = -labels[xs[r]]
    short_rows = []
    for perm in (pi, [even[j] for j in pi], [odd[j] for j in pi]):
        for row in cycles(perm):
            assert len(row) <= 2 and not word(labels[d] for d in row)
            short_rows.append([d+1 for d in row])
    images, rest = eliminate_short_rows(size, short_rows)
    assert not rest and len(set(map(abs, images)) - {0}) == n-1+int(two)

    positive = [(j+1) % size for j in pi]
    actual = Counter(word(labels[d] for d in row) for row in cycles(positive))
    inverse = [0] * n
    for i, target in enumerate(sigma):
        inverse[target] = i
    b = [inverse[(target+1) % n] for target in sigma]
    back_b = [inverse[(target-1) % n] for target in sigma]
    expected = Counter()
    for program in (('BAbbA', 'Ba') if two else ('bAbaBa',)):
        ends, paths = [], []
        for start in range(n):
            i = start
            w = []
            for step in program:
                if step in 'bB':
                    j = (b if step == 'b' else back_b)[i]
                    if i != root:
                        w.append(i+1)
                    if two and step == 'b' and sigma[i] == n-1:
                        w.append(n+1)
                    if two and step == 'B' and sigma[i] == 0:
                        w.append(-n-1)
                    if j != root:
                        w.append(-j-1)
                    i = j
                else:
                    i = (i + (1 if step == 'a' else -1)) % n
            ends.append(i)
            paths.append(w)
        expected.update(word(letter for i in row for letter in paths[i]) for row in cycles(ends))
    expected[()] += 1 + int(two)  # the guard cycle and the empty run's singleton
    assert actual == expected


if __name__ == '__main__':
    for sample in ((0,), (1, 0, 2), (0, 2, 3, 1, 4), (3, 0, 4, 1, 2, 5)):
        check(sample)
        check((sample[-1],) + sample[:-1], two=True)
    print('Verified both clock programs, their short rows, page geodesics and weighted returns.')
