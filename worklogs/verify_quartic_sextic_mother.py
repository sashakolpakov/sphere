"""Check the three-sheet transfer against the original two-generator word matrices."""

from itertools import permutations
from random import Random

from verify_ribbon_obstruction_for_one_short_return import (
    compose,
    inverse,
    native_betti,
    orbits,
)


def conjugate(by, p):
    return compose(inverse(by), compose(p, by))


def path_or_circle(n, circle=False):
    a = tuple(i ^ 1 for i in range(n))
    b = list(range(n))
    for i in range(1, n - 1, 2):
        b[i], b[i + 1] = i + 1, i
    if circle:
        b[0], b[-1] = n - 1, 0
    return a, tuple(b)


def port_isomorphism(p, q, target_p, target_q, start):
    labels = {0: start}
    queue = [0]
    for i in queue:
        for row, target in ((p, target_p), (q, target_q)):
            j = row[i]
            if j not in labels:
                labels[j] = target[labels[i]]
                queue.append(j)
            assert labels[j] == target[labels[i]]
    assert len(labels) == len(set(labels.values())) == len(p)
    return labels


def transfer(a, w):
    n = len(a)
    d = conjugate(w, a)
    aa = (*a, *range(2 * n, 3 * n), *range(n, 2 * n))
    dd = (*range(n, 2 * n), *range(n), *(2 * n + d[i] for i in range(n)))
    s = compose(aa, dd)
    e = conjugate(s, dd)
    ww = [*w, *range(n, 3 * n)]
    ports = orbits(range(n, 3 * n), aa, e)
    for port in ports:
        path_a, path_w = path_or_circle(len(port))
        labels = port_isomorphism(path_a, conjugate(path_w, path_a), aa, e, port[0])
        for i, target in labels.items():
            ww[target] = labels[path_w[i]]
    tt = compose(ww, inverse(s))
    assert conjugate(tt, aa) == dd
    assert compose(tt, compose(aa, compose(inverse(tt), compose(aa, tt)))) == tuple(ww)
    assert len(orbits(range(3 * n), aa, tt)) == 1
    return aa, tt


def origami_betti(a, w):
    """Compute mod-two Betti from tracks of the three distinct peripheral words."""
    n = len(a)
    permutations_by_letter = {1: a, 2: w, -1: inverse(a), -2: inverse(w)}
    pivots = {}
    for letters in ((1,), (2,), (1, 2, -1, -2)):
        unused = set(range(n))
        while unused:
            start = min(unused)
            i = start
            chain = 0
            while True:
                unused.remove(i)
                for letter in letters:
                    j = permutations_by_letter[letter][i]
                    edge = i if letter > 0 else j
                    chain ^= 1 << ((abs(letter) - 1) * n + edge)
                    i = j
                if i == start:
                    break
            while chain and chain.bit_length() in pivots:
                chain ^= pivots[chain.bit_length()]
            if chain:
                pivots[chain.bit_length()] = chain
    return n + 1 - len(pivots)


def check_circles(length):
    for factor in (2, 3):
        n = 2 * length * factor
        a, b = path_or_circle(n, circle=True)
        e = conjugate(b, a) if factor == 2 else conjugate(compose(a, b), b)
        ports = orbits(range(n), a, e)
        assert len(ports) == factor
        for port in ports:
            assert len(port) == 2 * length
            i = port[0]
            signed_steps = 0
            for _ in range(length):
                # Read the defining expression for ae in the original chart.
                letters = (1, 0, 1, 0) if factor == 2 else (1, 0, 1, 0, 1, 0)
                for which in letters:
                    j = (a, b)[which][i]
                    signed_steps += 1 if j == (i + 1) % n else -1
                    i = j
            assert i == port[0] and abs(signed_steps) == n


def layered_pair(rows, layers):
    n = len(rows[0])
    depth = len(layers)
    p = tuple(rows[r][i] * depth + j for i in range(n) for j, r in enumerate(layers))
    q = tuple(i * depth + (j + 1) % depth for i in range(n) for j in range(depth))
    return p, q


def main():
    checked = 0
    for n in range(1, 5):
        for a in permutations(range(n)):
            for w in permutations(range(n)):
                if len(orbits(range(n), a, w)) == 1:
                    assert native_betti(*transfer(a, w)) == origami_betti(a, w)
                    checked += 1
    rng = Random(32644)
    layers_checked = 0
    for n in (6, 12, 18):
        for _ in range(12):
            rows = []
            for length in (3, 2, 2):
                shuffle = rng.sample(range(n), n)
                row = [None] * n
                for start in range(0, n, length):
                    cycle = shuffle[start : start + length]
                    for i, j in zip(cycle, cycle[1:] + cycle[:1]):
                        row[i] = j
                rows.append(row)
            if len(orbits(range(n), *rows)) == 1:
                old = origami_betti(*layered_pair(rows, (0, 1, 2)))
                p, q = layered_pair(rows, (0, 1, 2, 2))
                assert origami_betti(q, p) == native_betti(*transfer(q, p)) == old
                layers_checked += 1
    for length in range(1, 65):
        check_circles(length)
    print(f"{checked} transitive inputs; {layers_checked} layered transfers; 128 dilution charts")


if __name__ == "__main__":
    main()
