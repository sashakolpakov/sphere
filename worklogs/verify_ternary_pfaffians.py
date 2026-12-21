"""Signed branch determinants against the actual return presentation."""

from itertools import combinations
from math import gcd, prod
from random import Random

from regina.engine import AbelianGroup, MatrixInt
from verify_ternary_orders import orders, tree
from verify_transport_folds import multiply, rows


def crossing(d, letters):
    r = len(d) // 2
    k = [[0] * r for _ in range(r)]
    current = [0] * r
    for i in rows(d)[0]:
        j = abs(letters[i]) - 1
        sign = 1 if letters[i] > 0 else -1
        for l, x in enumerate(current):
            if j != l:
                k[l][j] += sign * x
        current[j] += sign
    assert not any(current)
    assert all(k[i][j] == -k[j][i] for i in range(r) for j in range(r))
    return k


def signed(shape, bits, letters):
    r = len(letters) // 2
    leaves = iter(letters[1:])
    flags = iter(bits)
    answers = [[], []]

    def walk(t):
        if t is None:
            x = next(leaves)
            z = [0] * r
            z[abs(x) - 1] = 1 if x > 0 else -1
            return z
        bit = next(flags)
        a, b, c = (walk(child) for child in t)

        def plus(y, z):
            return [x + w for x, w in zip(y, z, strict=True)]

        answers[bit].append((plus(a, b), plus(b, c)))
        return plus(plus(a, b), c)

    assert walk(shape) == [-1] + [0] * (r - 1)
    return answers


def pfaffian(x, indices):
    if not indices:
        return 1
    i = indices[0]
    return sum(
        (-1) ** (j - 1)
        * x[i][indices[j]]
        * pfaffian(x, indices[1:j] + indices[j + 1 :])
        for j in range(1, len(indices))
    )


def check(shape, bits, pi):
    r = len(pi)
    _, _, _, a, b, h, letters, _ = orders(shape, bits, pi)
    k1, k2 = (crossing(x, letters) for x in (a, b))
    t = MatrixInt(k1).rank() + MatrixInt(k2).rank()
    systems = rows(multiply(a, h)) + rows(multiply(b, h))
    assert t == 2 * r + 2 - len(systems)
    rels = [
        [int(i + 1 in [abs(letters[j]) for j in row]) for row in systems]
        for i in range(r)
    ]
    actual = AbelianGroup(MatrixInt(rels).transpose())
    finite = not actual.rank()
    size = (
        prod(
            int(str(actual.invariantFactor(i)))
            for i in range(actual.countInvariantFactors())
        )
        if finite
        else 0
    )
    for s, branches in zip((1, -1), signed(shape, bits, letters), strict=True):
        k = [[k1[i][j] + s * k2[i][j] for j in range(r)] for i in range(r)]
        assert all(
            k[i][j] == sum(x[i] * y[j] - x[j] * y[i] for x, y in branches)
            for i in range(r)
            for j in range(r)
        )
        assert finite == (t == MatrixInt(k).rank())
        total = 0
        for idx in combinations(range(r), t):
            pf = pfaffian(k, idx)
            total = gcd(total, pf)
            value = 0
            for subset in combinations(branches, t // 2):
                m = [[v[i] for pair in subset for v in pair] for i in idx]
                value += int(str(MatrixInt(m).det())) if m else 1
            assert value == pf
            if t == r - 1:
                assert abs(pf) == size
        assert total == size
    return size


def main():
    rng = Random(1212)
    node = (None, None, None)
    shape = (
        None,
        (None, None, node),
        ((None, None, (None, None, (None, None, node))), None, None),
    )
    bits = (1, 0, 0, 1, 0, 0, 1, 1)
    pi = (2, 5, 7, 6, 0, 8, 3, 4, 1)
    assert check(shape, bits, pi) == 3
    seen = {3}
    for r in range(2, 10):
        for _ in range(45):
            shape = tree(r - 1, rng)
            bits = tuple(rng.randrange(2) for _ in range(r - 1))
            pi = tuple(rng.sample(range(r), r))
            z = check(shape, bits, pi)
            seen.add(z)
    print("Rank and signed Pfaffian checks passed", sorted(seen))


if __name__ == "__main__":
    main()
