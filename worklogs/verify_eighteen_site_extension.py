"""Test the 18-site extension at arbitrary pairs of the three-phase action."""

from random import Random

from verify_one_tetrahedron_full_generator import insert
from verify_three_phase_full_contour import inverse, product


def trial(m, how_many, rng):
    n = 9 * m
    a = {}
    triples = list(range(1, n, 3))
    rng.shuffle(triples)
    for i in range(0, len(triples), 3):
        x, y, z = triples[i : i + 3]
        a[x], a[y], a[z] = y, z, x
    mates = rng.sample(range(2, n, 3), n // 3)
    if how_many == n // 3:
        j = mates.index(n - 1)
        mates[0], mates[j] = n - 1, mates[0]
    for i, y in enumerate(mates):
        x = 3 * i
        a[x] = y
        a[y] = x
    old = a.copy()
    t = {i: (i + 1) % n for i in range(n)}
    marks = rng.sample(range(0, n, 3), how_many)
    for x in marks:
        insert(a, t, x)
        insert(a, t, old[x])
    size = len(a)
    order = [0]
    while t[order[-1]] != 0:
        order.append(t[order[-1]])
    assert len(order) == size == 9 * (m + 2 * how_many)
    start = rng.randrange(size)
    order = order[start:] + order[:start]
    names = {v: i for i, v in enumerate(order)}
    A = tuple(names[a[v]] for v in order)
    T = tuple((i + 1) % size for i in range(size))
    D = product(A, A)
    tips = {i for i in range(size) if D[i] != i and D[T[i]] != T[i]}
    assert len(tips) == how_many
    remaining = set(range(size))
    found = set()

    for p in tips:
        X = [(p + j - 12) % size for j in range(13)]
        Y = [(A[p] + j - 6) % size for j in range(7)]
        assert len(set(X + Y) & remaining) == 20
        for x, y, z in ((X[3], X[6], Y[3]), (X[9], X[12], Y[6])):
            assert (A[x], A[y], A[z]) == (y, z, x)
        pairs = [
            (X[0], Y[0]),
            (X[1], X[5]),
            (X[2], Y[1]),
            (X[4], Y[2]),
            (X[7], X[11]),
            (X[8], Y[4]),
            (X[10], Y[5]),
        ]
        for x, y in pairs:
            assert A[x] == y and A[y] == x
        remaining.difference_update(X[1:] + Y[1:])
        found.add(order[X[0]])
    assert found == set(marks)
    sequence = [order[i] for i in sorted(remaining)]
    assert len(sequence) == n
    for u, v in zip(sequence, sequence[1:] + sequence[:1]):
        assert (u + 1) % n == v
        assert order[A[names[u]]] == old[u]
    if how_many == 1:
        (p,) = tips
        E = product(inverse(T), D, T)
        comm = product(inverse(D), inverse(E), D, E)
        z = T[p]
        assert {i for i, x in enumerate(comm) if x != i} == {z, D[z], (z - 3) % size}
        assert X[3] % 3 == X[6] % 3 and A[X[3]] % 3 != A[X[6]] % 3


if __name__ == "__main__":
    rng = Random(3018)
    for m in (1, 2, 3, 7, 12, 19, 40):
        for j in (1, 2, 3 * m):
            trial(m, j, rng)
    print("Both substitutions, the support test and the intrinsic inverse passed.")
