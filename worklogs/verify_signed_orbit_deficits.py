"""Check the binary orbit inequality on mixed signed permutations."""

from math import gcd

from verify_flag_three_strips import count, cycles, inv, mul, parts
from verify_simultaneous_forest import rank
from verify_three_strip_appendix import pairings


def check(p):
    m = len(p)
    f = tuple(i if i == m - 1 else i ^ 1 for i in range(m))
    L = tuple(0 if not i else 1 + ((i - 1) ^ 1) for i in range(m))
    D = mul(inv(p), inv(p), inv(p), L)
    g = mul(inv(D), f, D)
    S = mul(inv(p), f)
    bar = tuple((p[i] - 1) // 2 for i in range(1, m, 2))
    score = 0
    pc = list(cycles(p))
    dc = list(cycles(D))
    for c in cycles(bar):
        a = len(c)
        b = gcd(a, 3)
        u = {j for i in c for j in [2 * i + 1, 2 * i + 2]}
        eta = 2 - sum(z[0] in u for z in pc)
        delta = (a // b + eta) % 2
        assert eta in [0, 1] and sum(z[0] in u for z in dc) == b * (2 - delta)
        val = 2 - eta + b * (2 - delta) - a - 2 * (eta * delta == 0)
        if a <= 6:
            assert val == 2 * ((0, 0, 0, -1, -2, 0), (0, 0, 1, -1, -2, -1))[eta][a - 1]
        score += val

    if 2 * count(S) + count(mul(f, g)) != m + 2:
        return None
    u = len(parts(f, p))
    v = len(parts(f, D))
    z = len(parts(D, mul(f, D, f)))
    gp = m + 2 * u - count(f) - count(p) - count(S)
    gd = m + 2 * z - 2 * count(D) - count(mul(f, g))
    delta = 2 * v - 1 - z
    assert min(gp, gd, delta) >= 0 and gp % 2 == gd % 2 == 0

    def labels(comps):
        return [1 << next(j for j, c in enumerate(comps) if i in c) for i in range(m)]

    def test(X, Z):
        x = labels(X)
        t = labels(Z)
        pred = inv(p)
        y = [
            x[i] ^ x[p[i]] ^ (t[pred[pred[L[i]]]] << len(X)) ^ x[pred[L[i]]]
            for i in range(m)
        ]
        rows = [x[-1], y[0]] + [y[i] ^ y[i + 1] for i in range(1, m, 2)]
        return len(X) + len(Z) - rank(rows)

    H = test(list(parts(f, g)), list(cycles(S)))
    h = test(list(parts(f, D)), list(parts(f, p)))
    assert 2 * H >= 2 * h >= gp + gd // 2 + delta + score
    return H, score


if __name__ == "__main__":
    seen = set()
    for n in (1, 3, 5, 7, 9):
        for p in pairings(n):
            if out := check(p):
                seen.add(out)
    for d in (5, 6, 7):
        for flip in range(2):
            p = [0]
            for i in range(d):
                j = 1 + 2 * ((i + 1) % d)
                p.extend([j + 1, j] if flip and i == 0 else [j, j + 1])
            check(tuple(p))
    assert any(h == 0 for h, s in seen)
    assert any(s > 0 for h, s in seen)
    print("Verified signs, orbit defects and comparison with binary rank.")
