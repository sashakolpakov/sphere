"""Check the tournament bound with prescribed endpoint bits."""

from itertools import combinations, product
from math import comb
from random import Random


def catalan(m):
    return comb(2 * m, m) // (m + 1)


def pairings(v):
    if not v:
        yield ()
        return
    x, *rest = v
    for i, y in enumerate(rest):
        for pairs in pairings(rest[:i] + rest[i + 1 :]):
            yield ((x, y),) + pairs


def count(v, t):
    return sum(
        all(
            t[a, c] ^ t[a, d] ^ t[b, c] ^ t[b, d] == 0
            for (a, b), (c, d) in combinations(pairs, 2)
        )
        for pairs in pairings(v)
    )


def check(bits, v):
    m = len(v) // 2
    t = {}
    for (i, j), b in zip(combinations(v, 2), bits, strict=True):
        t[i, j], t[j, i] = b, 1 - b
    actual = count(v, t)
    x = v[0]
    sign = {i: int(i != x and t[i, x]) for i in v}
    a = {(i, j): b ^ sign[i] ^ sign[j] for (i, j), b in t.items()}
    assert actual == count(v, a)
    bound = 0
    for y in v[1:]:
        sides = [[j for j in v[1:] if j != y and a[y, j] == s] for s in (0, 1)]
        if not len(sides[0]) % 2:
            bound += count(sides[0], a) * count(sides[1], a)
    assert actual <= bound <= 2 ** (m - 1) * catalan(m)
    return actual


def main():
    rng = Random(123)
    for m in range(1, 6):
        v = list(range(2 * m))
        l = comb(2 * m, 2)
        assert check([1] * l, v) == catalan(m)
        if m <= 3:
            # Up to switching we can make the first vertex a source.
            for b in product((0, 1), repeat=l - 2 * m + 1):
                check([1] * (2 * m - 1) + list(b), v)
        else:
            for _ in range(24):
                check([rng.getrandbits(1) for _ in range(l)], v)
    print("Verified cut switching, recursive bounds and the transitive case.")


if __name__ == "__main__":
    main()
