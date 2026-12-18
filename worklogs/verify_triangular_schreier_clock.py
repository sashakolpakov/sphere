"""Check both native clock words in the independent y-edge basis."""

from collections import Counter
from itertools import permutations

from verify_modular_corner_returns import cycles
from verify_pairing_triples_in_the_modular_count import word_class
from verify_phase_port_cyclic_repair import cyclic_reduce


def returns(table, weights):
    return Counter(word_class(tuple(cyclic_reduce(
        x for i in cycle for x in weights[i]))) for cycle in cycles(table))


def check(b):
    n = len(b)
    a = [(i + 1) % n for i in range(n)]
    back = [0] * n
    for i, j in enumerate(b):
        back[j] = i
    y = [b[i - 1] for i in range(n)]
    conjugate = [b[y[back[i]]] for i in range(n)]
    last = [(j - 1) % n for j in conjugate]
    paths = [None] * n
    for i in range(n):
        paths[b[i]] = [-a[i] - 1, i + 1, a[y[i]] + 1]

    def trace(steps):
        ends, words = [], []
        for i in range(n):
            letters = []
            for step in steps:
                if step == 'b':
                    letters.append(a[i] + 1)
                    i = b[i]
                elif step == 'B':
                    i = back[i]
                    letters.append(-a[i] - 1)
                elif step == 'a':
                    i = a[i]
                else:
                    assert step == 'A'
                    i = (i - 1) % n
            ends.append(i)
            words.append(letters)
        return ends, words

    for sequence, expected in [('BAbb', conjugate), ('BAbbA', last)]:
        ends, weights = trace(sequence)
        assert ends == expected and weights == paths
    back_y, weights = trace('Ba')
    assert all(back_y[y[i]] == i for i in range(n))
    assert returns(back_y, weights) == returns(conjugate, paths)
    assert returns(conjugate, paths) == returns(y, [[i + 1] for i in range(n)])
    rows = [set(row) for row in list(cycles(conjugate)) + list(cycles(last))]
    assert len(rows) <= n + 1
    if len(rows) == n + 1:
        for _ in range(n):
            edge = next(iter(next(row for row in rows if len(row) == 1)))
            for row in rows:
                row.discard(edge)
        assert not any(rows)


if __name__ == '__main__':
    for n in range(1, 8):
        for tail in permutations(range(1, n)):
            order = (0,) + tail
            b = [0] * n
            for i, j in zip(order, order[1:] + (0,)):
                b[i] = j
            check(b)
    print('Verified both weighted returns and the tree reduction through degree seven.')
