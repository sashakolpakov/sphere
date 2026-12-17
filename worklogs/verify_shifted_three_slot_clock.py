"""Check the signed terminal transfer and the exact quotient's binary Betti number."""

from collections import Counter
from itertools import permutations, product


def cycles(action):
    visited = set()
    result = []
    for start in action:
        if start in visited:
            continue
        orbit = []
        site = start
        while site not in visited:
            visited.add(site)
            orbit.append(site)
            site = action[site]
        result.append(orbit)
    return result


def clock(sigma, phases):
    degree = len(sigma)
    lifted = {(i, k): (sigma[i], (phases[i] - k) % 3)
              for i in range(degree) for k in range(3)}
    first_return = {}
    for orbit in cycles(lifted):
        marked = [i for i, k in orbit if k == 2]
        first_return.update(zip(marked, marked[1:] + marked[:1]))
    shifted = {site: ((i - (k == 2)) % degree, k) for site, (i, k) in lifted.items()}
    words = []
    for orbit in cycles(shifted):
        word = []
        for i, k in orbit:
            word.append(i + 1)
            if lifted[i, k][1] == 0:
                word.append(-degree - 1)
        words.append(word)
    return words, first_return


def disk_words(sigma, phases, outer=None, outer_phases=None):
    degree = len(sigma)
    edge, pairing, label = {}, {}, {}

    def join(table, left, right):
        table[left] = right
        table[right] = left

    for i, target in enumerate(sigma):
        following = (i + 1) % degree
        for rail in ('L', 'U'):
            join(edge, (rail, i, 1), (rail, following, 2))
        join(edge, ('L', i, 0), ('X', i, 0))
        join(edge, ('Y', i, 0), ('U', i, 0))
        join(edge, ('X', i, 1), ('Y', i, 1))
        join(edge, ('X', i, 2), ('Y', following, 2))
        for k in range(3):
            shift = 0 if outer_phases is None else outer_phases[i]
            join(pairing, ('L', i, k),
                 ('U', i if outer is None else outer[i], (k + shift) % 3))
            join(pairing, ('X', i, k), ('Y', target, (phases[i] - k) % 3))
        outer_letter = degree + 1 if outer is None else degree + i + 1
        label['L', i] = outer_letter
        label['U', i if outer is None else outer[i]] = -outer_letter
        label['X', i], label['Y', target] = i + 1, -i - 1

    circuits = []
    seen = set()
    for start in pairing:
        if start in seen:
            continue
        word, site = [], start
        while site not in seen:
            seen.update((site, pairing[site]))
            word.append(label[site[:2]])
            site = edge[pairing[site]]
        assert site == start
        if outer is not None or any(abs(letter) <= degree for letter in word):
            circuits.append(word)
        else:
            assert sum(word) == 0
    return circuits


def unoriented_circuit(word):
    reverse = [-letter for letter in reversed(word)]
    return min(tuple(direction[i:] + direction[:i])
               for direction in (word, reverse) for i in range(len(word)))


def rank(rows):
    pivots = {}
    for row in rows:
        value = 0
        for letter in row:
            value ^= 1 << (abs(letter) - 1)
        while value and value.bit_length() in pivots:
            value ^= pivots[value.bit_length()]
        if value:
            pivots[value.bit_length()] = value
    return len(pivots)


def two_registrations(r):
    degree = len(r)
    sigma = [(j + 1) % degree for j in r]
    tau = [sigma[j] for j in r]
    inverse = {v: i for i, v in enumerate(tau)}
    conjugate = [inverse[(j + 1) % degree] for j in tau]
    kappa = {i: (j - 1) % degree for i, j in enumerate(conjugate)}
    expected = [[i + 1, r[i] + 1, -(degree + i + 1)] for i in range(degree)]
    expected.extend([i + 1 for i in orbit] for orbit in cycles(dict(enumerate(sigma))))
    for orbit in cycles(kappa):
        word = []
        for i in orbit:
            word.extend((degree + i + 1, -(degree + conjugate[i] + 1)))
        expected.append(word)
    weights = [v - i for i, v in enumerate(sigma)]
    weights += [2 + r[r[i]] - i for i in range(degree)]
    for word in expected:
        assert sum((1 if a > 0 else -1) * weights[abs(a) - 1] for a in word) % degree == 0
    literal = disk_words(sigma, [2] * degree, tau)
    assert Counter(map(unoriented_circuit, literal)) == Counter(
        map(unoriented_circuit, expected))


def test_characters():
    degree = 3
    offsets = [((-1, -1), (-2, -1), (1, 0)),
               ((3, -1), (0, -1), (3, 0)),
               ((-5, -1), (-4, -1), (-1, 0))]
    phase_rows = list(product(range(3), repeat=degree))
    arrangements = list(permutations(range(degree)))
    for si, sigma in enumerate(arrangements):
        for ti, tau in enumerate(arrangements):
            for p, q in product(range(3), repeat=2):
                words = disk_words(sigma, [q] * degree, tau, [p] * degree)
                scale = 2 if q == 0 else 1
                ca, cx = offsets[p][q]
                weights = [scale * (j - i) + cx for i, j in enumerate(sigma)]
                weights += [scale * (j - i) + ca for i, j in enumerate(tau)]
                for word in words:
                    assert sum((1 if a > 0 else -1) * weights[abs(a) - 1]
                               for a in word) % (scale * degree) == 0
            for k, q in enumerate(phase_rows):
                p = phase_rows[(k + si + 2 * ti) % len(phase_rows)]
                words = disk_words(sigma, q, tau, p)
                weights = [j - i + 1 + q[i] for i, j in enumerate(sigma)]
                weights += [j - i + 1 - p[i] for i, j in enumerate(tau)]
                for word in words:
                    assert sum((1 if a > 0 else -1) * weights[abs(a) - 1]
                               for a in word) % 3 == 0


def main():
    test_characters()
    assert clock((1, 2, 0), (0, 1, 1))[0] == [
        [1, -4, 2, 3, -4], [1, 1, 2, -4, 3], [2], [3]]
    for degree in (3, 4, 5):
        inspected = 0
        for sigma in permutations(range(degree)):
            two_registrations(sigma)
            sigma_cycles = cycles(dict(enumerate(sigma)))
            extra = [[i + 1 for i in orbit] for orbit in sigma_cycles] + [[degree + 1]]
            for phases in product(range(3), repeat=degree):
                words, pi = clock(sigma, phases)
                second = {j: pi[(j - 1) % degree] for j in range(degree)}
                predicted = degree + 1 - len(cycles(second)) - len(sigma_cycles)
                assert degree + 1 - rank(words + extra) == predicted
                if degree <= 4:
                    physical = disk_words(sigma, phases)
                    assert Counter(map(unoriented_circuit, physical)) == Counter(
                        map(unoriented_circuit, words))
                inspected += 1
        print(f'{degree} sites: {inspected} phase-labelled permutations')


if __name__ == '__main__':
    main()
