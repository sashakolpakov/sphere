"""Check whole-bank characters and the positive noncrossing cyclic sector."""

from itertools import permutations, product
from random import Random

from verify_retained_shuffle_bank_repair import relative
from verify_wheel_registration_counts import compose, cycles, inverse, rank


def verify(k, sigma, x, y, z):
    clock = tuple((i + 1) % k for i in range(k))
    base = [list(range(3*k)) for _ in range(3)]
    for i in range(k):
        for row, a, b in ((base[1], i, k+i), (base[2], k+i, 2*k+i)):
            row[a], row[b] = b, a
        if i:
            e = 2*k + clock[i]
            base[0][i], base[0][e] = e, i
    moving = tuple(sigma[bank] * k + j for bank, row in enumerate((x, y, z)) for j in row)
    u, v, w = [compose(row, moving) for row in base]
    rows = cycles(u) + cycles(v) + cycles(w)
    homology = 3*k - rank(sum(1 << i for i in block) for block in rows)
    if sigma in ((1, 0, 2), (0, 2, 1), (2, 1, 0)):
        offsets = (-1, 0, 1) if sigma == (2, 1, 0) else (0, 0, 0)
        weights = [j-i+offsets[bank] for bank, row in enumerate((x, y, z)) for i, j in enumerate(row)]
        assert all(sum(weights[i] for i in word) % k == 0 for word in rows)
        return 0
    assert sigma == (1, 2, 0)
    if y == x and z == inverse(x):
        b = compose(inverse(clock), x)
        if len(cycles(x)) + len(cycles(b)) == k + 1:
            assert homology == 0
            identity = tuple(range(3*k))
            assert relative((identity, v, w))[1] == 0
            return 1
    return 0


def main():
    rng = Random(1984)
    count = positive = 0
    for k in range(2, 8):
        rows = list(permutations(range(k)))
        triples = product(rows, repeat=3) if k <= 3 else (
            tuple(rng.choice(rows) for _ in range(3)) for _ in range(140))
        for x, y, z in triples:
            for role in ((1, 0, 2), (0, 2, 1), (2, 1, 0), (1, 2, 0)):
                positive += verify(k, role, x, y, z)
                count += 1
        for _ in range(15):
            x = rng.choice(rows)
            positive += verify(k, (1, 2, 0), x, x, inverse(x))
            count += 1
    print(f'Verified {count} whole-bank charts, including {positive} Catalan certificates.')


if __name__ == '__main__':
    main()
