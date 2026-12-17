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


def disk_words(sigma, phases):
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
            join(pairing, ('L', i, k), ('U', i, k))
            join(pairing, ('X', i, k), ('Y', target, (phases[i] - k) % 3))
        label['L', i], label['U', i] = degree + 1, -degree - 1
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
        if any(abs(letter) <= degree for letter in word):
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


def main():
    assert clock((1, 2, 0), (0, 1, 1))[0] == [
        [1, -4, 2, 3, -4], [1, 1, 2, -4, 3], [2], [3]]
    for degree in (3, 4, 5):
        inspected = 0
        for sigma in permutations(range(degree)):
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
