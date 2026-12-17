"""Count exterior block cycles and read the signed words on their true sites."""

from collections import Counter
from itertools import permutations


def exterior_words(order, gaps=()):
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

    t = [sigma[theta[sigma[i]]] for i in range(size)]
    inserts = {gap: size + j for j, gap in enumerate(gaps)}
    sites = [j for i in range(size) for j in ((i, inserts[i]) if i in inserts else (i,))]
    for i in range(size, len(sites)):
        theta.append(i)
        sigma.append(i)
    blocks = [block for i in sites
              for block in (('A', theta[i]), ('Q', i), ('R', sigma[i]))]
    successor = dict(zip(blocks, blocks[1:] + blocks[:1]))
    role = {'A': 'Q', 'Q': 'R', 'R': 'A'}
    exterior = {site: successor[role[site[0]], site[1]] for site in blocks}
    unseen = set(sites)
    words = []
    even_gaps = []
    while unseen:
        start = pos = min(unseen)
        word = []
        steps = 0
        while pos in unseen:
            steps += 1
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
            if steps % 2 == 0:
                even_gaps.append(t[start])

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
    return words, even_gaps


def residual_cycles(order):
    words, gaps = exterior_words(order)
    assert len(gaps) % 2 == 0 and len(set(gaps)) == len(gaps)
    if gaps:
        repaired, remaining = exterior_words(order, gaps)
        assert repaired == words and not remaining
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
