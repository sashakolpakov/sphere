"""Compare the two restorations on all types of runs."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_order_three_twisted_square import defect
from verify_restored_targets import complete, induced, reduce_word, rel
from verify_two_hub_rotations import c, inv, mul, o


def restore(t, z, pins):
    tp, zp = list(t), list(z)
    for j in sorted(pins):
        a = len(tp)
        tp.extend([a + 1, a])
        zp.extend([z[j], a + 1])
        zp[j] = a
    return tuple(tp), tuple(zp)


def coeff(t, z):
    d = mul(t, z, inv(t), inv(t))
    return d, mul(z, d)


def check(t, z, p, stats):
    n = len(z)
    d, _ = coeff(t, z)
    tp, zp = restore(t, z, p)
    dp, wp = coeff(tp, zp)
    tt, zt, _ = complete(t, z, p)
    dt, wt = coeff(tt, zt)
    assert induced(dp, n) == d and induced(zp, n) == z
    assert c(zp) == c(z) + len(p) and c(dp) == c(d)
    assert induced(wp, n) == induced(wt, n)
    assert c(wp) == c(wt) and o(zp, dp) == o(zt, dt)
    assert defect(inv(dp), zp) == defect(inv(dt), zt)
    img = list(range(1, n + 1))
    ext = rel(tp, zp)
    for j in sorted(p):
        a = len(img) + 1
        b = a + 1
        assert ext[b - 1] == (b, a, -b) and ext[a - 1] == (a, b, -z[j] - 1)
        img.extend([0, z[j] + 1])
    res = [
        reduce_word((1 if i > 0 else -1) * img[abs(i) - 1] for i in row) for row in ext
    ]
    assert res == list(map(reduce_word, rel(t, z, p))) + [()] * (2 * len(p))
    stats["verified"] += 1
    stats["transitive after joining"] += o(zp, dp) == 1 and o(z, d) > 1


if __name__ == "__main__":
    stats = Counter()
    for n in range(1, 5):
        for t in permutations(range(n)):
            for z in permutations(range(n)):
                for b in range(1 << n):
                    check(t, z, {i for i in range(n) if b >> i & 1}, stats)
    rng = Random(61651)
    for n in (6, 7, 12, 19, 30):
        for _ in range(80):
            t, z = [tuple(rng.sample(range(n), n)) for _ in range(2)]
            check(t, z, {i for i in range(n) if rng.randrange(2)}, stats)
    print(dict(stats))
