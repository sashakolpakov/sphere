"""Check interval powers, including coincident gaps and a nonlinear quotient."""

from itertools import chain, permutations, product
from random import Random

from verify_two_block_free_identity import inverse
from verify_two_block_orders import cycles, reduce, successor


def join(*words):
    return reduce(chain.from_iterable(words))


def determinant(rows):
    # Fraction-free elimination over the integers, up to an overall sign.
    previous = 1
    for j in range(len(rows) - 1):
        r = next(i for i in range(j, len(rows)) if rows[i][j])
        rows[r], rows[j] = rows[j], rows[r]
        pivot = rows[j][j]
        for i in range(j + 1, len(rows)):
            for h in range(j + 1, len(rows)):
                t = pivot * rows[i][h] - rows[i][j] * rows[j][h]
                assert t % previous == 0
                rows[i][h] = t // previous
        previous = pivot
    return abs(rows[-1][-1])


def full(pairs):
    t = successor(list(range(1, 2 * len(pairs) + 1)))
    beta = {a: b for i, j in pairs for a, b in [(i, j), (j, i)]}
    return len(list(cycles({i: t[j] for i, j in beta.items()}))) == 1


def check(pairs, signs, change):
    q = len(pairs)
    n = 2 * q + 6
    m = 2 * n
    a = range(1, n + 1)
    b = range(n + 1, m + 1)
    u = successor(list(range(m + 1)))
    s = list(a)[-6:]
    lam = {0: 0}
    for i, j in pairs:
        lam.update(successor([i, j, i + n, j + n]))
    for i in s:
        lam[i], lam[i + n] = i + n, i
    p = {i: u[j] for i, j in lam.items()}
    assert len(list(cycles(p))) == 1
    pi = []
    i = p[0]
    while i:
        pi.append(i)
        i = p[i]
    assert len(pi) == m

    # A simultaneous change of basis on B, or a gradient basis on all k.
    k = {i: [i] for i in range(1, m + 1)}
    if change == 1:
        for i in range(n + 2, n + 2 * q + 1):
            k[i] = [1 - i, i]
    if change == 2:
        for i in range(2, m + 1):
            k[i] = [-i, i - 1]
        k[1] = [-1]
    total = sum(map(len, k.values()))
    ka = join(*(k[i] for i in a))
    kb = join(*(k[i] for i in b))
    k[0] = inverse(join(ka, kb))
    x = {0: []}
    for i in range(m + 1):
        x[u[i]] = join(x[i], k[i])
    assert not x[0]
    y = {0: inverse(ka)}
    for i in a:
        for h in (i, i + n):
            y[h] = k[h] if i in s else join(k[lam[h]], k[h])

    # First evaluate the sequential powers independently on a list of factors.
    factors = [(i, k[n + i]) for i in range(1, 2 * q + 1)]
    powers = {}
    for (i, j), sign in zip(pairs, signs, strict=True):
        starts = {h: t for t, (h, _) in enumerate(factors) if h > 0}
        l, r = starts[i], starts[j]
        word = join(*(f for _, f in factors[l : r + 1]))
        powers[i] = word if sign == 1 else inverse(word)
        factors.insert(r + 1, (-j, inverse(powers[i])))
        factors.insert(l, (-i, powers[i]))
    assert join(*(f for _, f in factors)) == join(
        *(k[n + i] for i in range(1, 2 * q + 1))
    )

    # Now do the gap accounting directly, including simultaneous end/start.
    w = {i: [] for i in u}
    for i, j in pairs:
        w[i] = join(w[i], powers[i])
        w[u[j]] = join(inverse(powers[i]), w[u[j]])
    v = inverse(join(k[n + s[1]], k[n + s[2]]))
    w[s[1]], w[s[3]] = v, inverse(v)
    assert not join(*(w[i] for i in pi))
    rows = {u[h]: join(inverse(y[h]), w[u[h]], y[lam[u[h]]]) for h in u}
    lhs = join(*(rows[i] for i in pi))
    rhs = join(*(join(x[i], rows[i], inverse(x[i])) for i in range(1, m + 1)))
    assert lhs == rhs == inverse(rows[0])
    z = inverse(join(*(k[i] for i in range(1, m + 1)), lhs))
    assert z == join(rows[0], k[0])
    d = len(z) + total + sum(len(rows[i]) for i in pi)
    assert d <= 10 * total + 2 * sum(map(len, powers.values()))
    assert (8 * m + 2 + d) % 2 == 0
    assert (
        determinant([[rows[i].count(j) - rows[i].count(-j) for j in pi] for i in pi])
        == 2
    )

    # Explicit nonzero C2 assignment in the original coordinates.
    if change:
        return
    step = {i: (j + 1, 0) for i, j in pairs}
    step.update({j: (i + 1, 1) for i, j in pairs})
    z = {1: 0}
    i = 1
    while i in step:
        h, bit = step[i]
        assert h not in z
        z[h] = z[i] ^ bit
        i = h
    assert i == 2 * q + 1 and not z[i]
    values = {}
    for i in a:
        if i in s:
            values[i] = int(i != s[2])
            values[i + n] = int(i != s[1])
        else:
            values[i] = values[i + n] = z[i] ^ z[i + 1]

    def read(word):
        return sum(values[abs(t)] for t in word) % 2

    assert read(y[0]) == read(v) == 1
    assert not any(map(read, powers.values()))
    assert not any(map(read, rows.values()))


def main():
    rng = Random(73451)
    for q in (2, 4, 6, 8):
        for trial in range(6):
            while True:
                slots = rng.sample(range(1, 2 * q + 1), 2 * q)
                pairs = [
                    tuple(sorted(t)) for t in zip(slots[::2], slots[1::2], strict=True)
                ]
                if full(pairs):
                    break
            check(pairs, rng.choices((-1, 1), k=q), trial % 3)
    for pairs in permutations([(1, 3), (2, 4)]):
        for signs in product((-1, 1), repeat=2):
            check(pairs, signs, 0)
    print("Interval insertions, both products, basis changes and C2 checks passed.")


if __name__ == "__main__":
    main()
