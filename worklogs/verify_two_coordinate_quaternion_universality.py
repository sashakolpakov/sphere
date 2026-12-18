"""Test the two-coordinate specialization by identities in a free group."""

from collections import Counter
from itertools import combinations

from verify_balanced_quaternion_free_basis import PIVOTS, inverse, reconstruct, reduce_word


def rows_for_pair(rows, pair):
    names = {25+j: i+1 for i, j in enumerate(pair)}
    projected = [reduce_word((1 if x > 0 else -1)*names[abs(x)]
                             for x in word if abs(x) in names) for word in rows]
    faces = [reduce_word(projected[i]+projected[i+2]+projected[i+1]) for i in range(0, 24, 3)]
    return projected, faces


def cyclic_class(word):
    while len(word) > 1 and word[0] == -word[-1]:
        word = word[1:-1]
    return min((tuple(w[i:]+w[:i]) for w in (word, inverse(word)) for i in range(len(w))),
               default=())


def verify():
    rows = reconstruct()
    projected, faces = rows_for_pair(rows, (0, 15))
    a, b, c = [1], [2], [1, -2, -1]
    triples = [
        [a, [], inverse(a)], [[], [], []], [[], [], c], [[], [], []],
        [[], [], []], [b, c, []], [[], [], a], [a, [], []],
    ]
    assert projected == [word for triple in triples for word in triple]
    assert faces == [[], [], c, [], [], b+c, a, a]

    signatures = Counter()
    for pair in combinations(sorted(j for j, _ in PIVOTS), 2):
        projected, faces = rows_for_pair(rows, pair)
        signature = {cyclic_class(w) for w in projected+faces}
        signature.discard(())
        assert {cyclic_class(a), cyclic_class(b)} <= signature
        signatures[frozenset(signature-{cyclic_class(a), cyclic_class(b)})] += 1
    expected = [((), 15), ((1, 2), 51), ((-1, 2), 62), ((1, 2, -1, -2), 8)]
    assert signatures == Counter({frozenset([cyclic_class(list(w))]) if w else frozenset(): n
                                  for w, n in expected})
    print('All eight packets verified. Peripheral list multiplicities:', *(n for _, n in expected))


if __name__ == '__main__':
    verify()
