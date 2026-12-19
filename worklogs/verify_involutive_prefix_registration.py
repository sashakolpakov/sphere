"""Check the two cyclic rebases and the normalized solution using permutation words."""

from itertools import permutations, product as tuples
from random import Random

from verify_positive_tree_branch_extension import cycles, inverse, product, word_rows


def rebase(y, q, d):
    p = product(y, d)
    pq = product(p, q)
    m = product(d, product(q, y))
    n = len(y)
    x = [(i + 1,) for i in range(n)]
    native = [x[i] + (-y[i] - 1, -d[y[i]] - 1) for i in range(n)]
    second = [(-i - 1, -d[i] - 1, d[q[i]] + 1) for i in range(n)]
    assert word_rows(m, native) == word_rows(pq, second)
    potentials = [(-p[i] - 1, i + 1) for i in range(n)]

    def inv(word):
        return tuple(-i for i in reversed(word))

    b = [potentials[d[i]] for i in range(n)]
    edge = [(p[i] + 1,) + inv(b[i]) for i in range(n)]
    turn = [inv(edge[i]) + edge[p[i]] for i in range(n)]
    gauged = [inv(potentials[i]) + inv(b[i]) + b[q[i]] for i in range(n)]
    assert not word_rows(inverse(p), potentials)
    assert not word_rows(p, turn)
    assert word_rows(pq, gauged) == word_rows(product(q, p), turn)


def assignments(y, q, d, choices):
    p = product(y, d)
    qinv = inverse(q)
    assert len(cycles(p)) + len(cycles(product(inverse(p), qinv))) == len(p) + len(cycles(q))
    n = len(p)
    m = product(d, product(q, y))
    id3 = (0, 1, 2)
    rows = cycles(inverse(p))
    second = cycles(m)

    def solves(letters, rels):
        for row in rels:
            v = id3
            for i in row:
                v = product(v, letters[i])
            if v != id3:
                return False
        return True

    for x in choices:
        k = [x[i] for i in inverse(y)]
        normalized = all(k[i] == product(k[p[i]], k[y[i]]) for i in range(n))
        u = [product(x[i], inverse(product(x[d[y[i]]], x[y[i]]))) for i in range(n)]
        assert normalized == (solves(x, rows) and solves(u, second))


if __name__ == "__main__":
    rng = Random(430179)
    for n in range(1, 20):
        for _ in range(29):
            y, q, order = (tuple(rng.sample(range(n), n)) for _ in range(3))
            d = list(range(n))
            for i, j in zip(order[::2], order[1::2]):
                if rng.randrange(2):
                    d[i], d[j] = j, i
            rebase(y, q, d)
    s3 = tuple(permutations(range(3)))
    for y in s3:
        for d in s3:
            if inverse(d) != d:
                continue
            p = product(y, d)
            for q in s3:
                if len(cycles(p)) + len(cycles(product(p, q))) == 3 + len(cycles(q)):
                    assignments(y, q, d, tuples(s3, repeat=3))
    print("Checked both ordered rebases and the exact individual S3 assignments on three sites.")
