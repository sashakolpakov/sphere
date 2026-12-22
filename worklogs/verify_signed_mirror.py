"""Check two common rotations, reflected rank and signed rows."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_modular_faces import check
from verify_registration_blocks import rank
from verify_two_hub_rotations import c, inv, mul, o, orbs
from verify_universal_six_pair_line import reduce_word


def purity(x, z):
    fixed = []
    unit = {a: 0 if a == i else 1 << min(i, a) for i, a in enumerate(x)}
    # The independent Z arrows first carry formal binary labels.
    for orb in orbs(z):
        fixed.append(sum(1 << (len(z) + i) for i in orb))
    f = mul(x, z, x, inv(z), x, z)
    rows = []
    for orb in orbs(f):
        i = orb[0]
        acc = 0
        zm = inv(z)
        for _ in orb:
            for op in "zxixzx":
                if op == "z":
                    acc ^= 1 << (len(z) + i)
                    i = z[i]
                elif op == "i":
                    i = zm[i]
                    acc ^= 1 << (len(z) + i)
                else:
                    acc ^= unit[i]
                    i = x[i]
        assert i == orb[0]
        rows.append(acc)
    return rank(fixed + rows) - len(fixed)


def read(s, rng, stats):
    k = len(s)
    n = 2 * k + 1
    x = tuple(-j % n for j in range(n))
    y = tuple((-1 - j) % n for j in range(n))
    t = mul(x, y)
    P = tuple(i % n for i in (*s, 0, *(-v for v in reversed(s))))
    z = mul(x, inv(P))
    f = mul(y, z)
    a, b = mul(x, z, x), mul(y, x, y)
    cc = mul(x, b, x)
    assert mul(cc, y) == mul(t, t, t)
    assert mul(b, a) == f
    assert mul(y, b, f) == mul(b, f, y, b, y)
    addr = [0, *range(1, k + 1), *range(-k, 0)]
    for i in range(n):
        j = f[i]
        l = (j + 2) % n
        row = reduce_word(tuple(u for u in (addr[z[i]], addr[a[i]], -addr[i]) if u))
        if l == k + 1:
            assert not row
            continue
        sign = 1
        if not 1 <= l <= k:
            l = (1 - l) % n
            sign = -1
        if sign > 0:
            want = (1 - l, -l, -s[l - 1])
        else:
            want = (l, l - 1, s[l - 1])
        assert row == reduce_word(tuple(u for u in want if u))
    if c(f) + c(z) != k + 2:
        return
    u = [0, *[1 << i for i in range(k)]]
    if rank(u[j - 1] ^ u[j] ^ u[abs(s[j - 1])] for j in range(1, k + 1)) != k:
        return
    stats["binary passes"] += 1
    assert purity(x, z) == purity(x, inv(z)) == c(f) - 1
    assert o(y, z) == o(b, a) == o(cc, z) == 1
    stats["cycle count", c(mul(cc, y))] += 1
    assert c(mul(cc, y)) in (1, 3)
    owner = [rng.randrange(3) for _ in range(n)]
    for j in orbs(y):
        for i in j:
            owner[i] = owner[j[0]]
    check(y, b, f, owner, rng, stats)


def main():
    rng = Random(394757)
    stats = Counter()
    for k in range(1, 6):
        for p in permutations(range(1, k + 1)):
            for signs in product([1, -1], repeat=k):
                read(tuple(x * y for x, y in zip(p, signs, strict=True)), rng, stats)
    assert stats["cycle count", 1] and stats["cycle count", 3]
    print(stats)


if __name__ == "__main__":
    main()
