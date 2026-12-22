"""Check both dual matrices and the full determinant polynomial."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_cross_cycle_label_exchanges import smith
from verify_diagonal_bridge_paths import det
from verify_pinned_origami import reduced
from verify_two_hub_rotations import c, inv, mul, o, orbs


def pencil(d, z):
    return [[a + z * b for a, b in zip(u, v)] for u, v in zip(d, zip(*d))]


def verify(s, r, stats):
    t = len(s)
    a = c(s)
    if a != c(r):
        return
    f = mul(s, r, inv(s), inv(r))
    if 2 * a + c(f) != t + 2:
        return
    if o(s, mul(r, s, inv(r))) != 1 or o(r, mul(s, r, inv(s))) != 1:
        return
    x = [[len(set(row) & set(col)) for col in orbs(s)] for row in orbs(r)]
    xdet = abs(det(x))
    dual = orbs(f)[1:]
    d = [
        [
            sum(((i in u) - (r[i] in u)) * ((i in v) - (s[i] in v)) for i in range(t))
            for v in dual
        ]
        for u in dual
    ]
    base = [[0] * (t - 1) for _ in range(t - 1)]
    for i in range(1, t):
        for sign, j in ((1, i), (-1, inv(s)[i]), (-1, r[i]), (1, inv(s)[r[i]])):
            if j:
                base[j - 1][i - 1] += sign
    assert pencil(base, 1) == reduced(s, r)
    full = smith(reduced(s, r)) if t > 1 else []
    sym = smith(pencil(d, 1)) if d else []
    assert full == [1] * (2 * (a - 1)) + sym
    assert det(pencil(d, -1)) == xdet * xdet
    for z in range(-1, t - 1):
        ddet = det(pencil(d, z))
        assert det(pencil(base, z)) == (-z) ** (a - 1) * ddet
        assert ddet % xdet == 0 if xdet else ddet == 0
    stats["tests"] += 1
    stats["singular"] += int(not xdet)
    stats["nonunit"] += int(xdet > 1)


def main():
    stats = Counter()
    for t in (1, 3, 5, 7):
        T = tuple((i + 1) % t for i in range(t))
        for s in permutations(range(t)):
            verify(s, mul(s, T), stats)
    rng = Random(338)
    for t in (9, 11, 13):
        T = tuple((i + 1) % t for i in range(t))
        for _ in range(1000):
            s = tuple(rng.sample(range(t), t))
            verify(s, mul(s, T), stats)
    print(stats)


if __name__ == "__main__":
    main()
