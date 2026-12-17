"""Count exterior block cycles and read the signed words on their true sites."""

from collections import Counter
from itertools import permutations


def residual_cycles(order):
    m = len(order)
    size = 4 * m + 1
    sigma = list(range(size))
    theta = list(range(size))
    private = set()
    signed_dart = {}
    for i, j in enumerate(order):
        a, b = 2 * i + 1, 2 * (m + j) + 1
        sigma[a], sigma[b] = b, a
        theta[a], theta[a + 1] = a + 1, a
        private.add(a)
        signed_dart[b] = i + 1
        signed_dart[a + 1] = -(i + 1)

    blocks = [block for i in range(size)
              for block in (('A', theta[i]), ('Q', i), ('R', sigma[i]))]
    successor = dict(zip(blocks, blocks[1:] + blocks[:1]))
    role = {'A': 'Q', 'Q': 'R', 'R': 'A'}
    exterior = {site: successor[role[site[0]], site[1]] for site in blocks}
    unseen = set(range(size))
    words = []
    while unseen:
        start = pos = min(unseen)
        word = []
        while pos in unseen:
            unseen.remove(pos)
            r = exterior['A', pos]
            q = exterior[r]
            end = exterior[q]
            assert (r[0], q[0], end[0]) == ('R', 'Q', 'A')
            if q[1] != r[1]:
                sign = signed_dart[pos]
                a = 2 * (abs(sign) - 1) + 1
                assert (r[1], q[1]) == ((a, a + 1) if sign > 0 else (a + 1, a))
                word.append(sign)
            else:
                assert pos not in signed_dart
            if pos in private:
                assert end[1] == pos
            pos = end[1]
        assert pos == start
        if start not in private:
            assert word
            words.append(word)

    # Each face word comes from the true exterior. Pair opposite occurrences
    # before taking its cyclic successor to recover the single vertex order.
    face = {dart: nxt for word in words
            for dart, nxt in zip(word, word[1:] + word[:1])}
    assert len(face) == 2 * m
    seen = set()
    dart = 1
    while dart not in seen:
        seen.add(dart)
        dart = face[-dart]
    assert len(seen) == 2 * m and dart == 1
    return len(words)


def stirling_row(n):
    row = [1]
    for i in range(n):
        row = [a + i * b for a, b in zip([0] + row, row + [0])]
    return row


if __name__ == '__main__':
    for m in range(1, 9):
        actual = Counter(residual_cycles(pi) for pi in permutations(range(m)))
        for j, coefficient in enumerate(stirling_row(m + 2)):
            parity = 1 + (-1) ** (m + 1 - j)
            assert actual[j] * (m + 1) * (m + 2) == parity * coefficient
        print(m, sorted(actual.items()))
