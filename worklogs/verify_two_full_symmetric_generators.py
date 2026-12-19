"""Two symmetric generators, with an intrinsic cut in the unrooted order."""

from itertools import combinations, permutations
from math import factorial, isqrt, lcm
from random import Random

from verify_positive_rotation_padding import prefix
from verify_three_phase_planar_interpolations import (
    cycles,
    inverse,
    perm,
    product,
    schreier,
    tietze_trivial,
)
from verify_two_opposite_full_cycles import rows


def numerical(n):
    return tuple(range(1, n)) + (0,)


def segment(q, rotated=False):
    if rotated:
        assert q == 3
        rot = (1, 2, 0)
        return tuple(product(rot, g, inverse(rot)) for g in segment(3))
    if q == 1:
        return ((0,), (0,))
    assert q >= 3 and q % 2
    a = q // 2
    return (
        perm(q, tuple(range(a, -1, -1))),
        perm(q, *[(i, i + a + 1) for i in range(a)]),
    )


def concatenate(seq):
    u, v = [], []
    for x, y in seq:
        offset = len(u)
        u.extend(i + offset for i in x)
        v.extend(i + offset for i in y)
    return tuple(u), tuple(v)


def verify_action(u, v):
    p = numerical(len(u))
    k = product(u, v, p)
    assert len(cycles(k)) == 1
    assert prefix(u, inverse(p)) and prefix(u, product(k, inverse(p), inverse(k)))
    assert len(cycles(u)) == len(cycles(v))
    g, r = schreier([p, k, u], [[3], [-3, 2, -1], [3, 1], [3, 2, 1, -2]])
    tietze_trivial(g, r)
    return k


def sizes(d):
    h = 1
    while True:
        h += 1
        primes = []
        prod = 1
        t = 4 * h
        while prod <= d**10:
            t += 1
            if all(t % i for i in range(2, isqrt(t) + 1)):
                primes.append(t)
                prod *= t
        m = ((d + 5 * t + 12 * h + 12 + 29 + 5) // 6) * 6
        if 2**h > m:
            return primes, m - 12 - 8 * h, h


def tag(i, j, h):
    def bits(y):
        return [(3, 1) if bit == "0" else (1, 3) for bit in f"{y:0{h}b}"]

    return [1] * 6 + [3] + [l for pair in bits(i) + bits(j) for l in pair] + [3]


def scan(difference, h, circle):
    mask = "".join("0" if i == j else "1" for i, j in enumerate(difference))
    length = 12 + 8 * h
    if circle:
        mask += mask[: length - 1]
    out = []
    for i in range(len(mask) - length + 1):
        code = mask[i : i + length]
        if not (code.startswith("000000111") and code.endswith("111")):
            continue
        positions = [code[j : j + 4] for j in range(9, 9 + 8 * h, 4)]
        if not all(x in ["1110", "0111"] for x in positions):
            continue
        binary = "".join("0" if x == "1110" else "1" for x in positions)
        out.append((i, int(binary[:h], 2), int(binary[h:], 2)))
    return out


def fixed(g):
    return sum(i == j for i, j in enumerate(g))


def signal(u, v):
    p = numerical(len(u))
    f = product(inverse(v), u, v)
    return (
        (fixed(product(u, u)) - fixed(product(v, v))) % 5,
        (fixed(product(p, u)) - fixed(product(p, f))) % 3,
        len(cycles(u)) % 2,
    )


def signal_body(base, h):
    fields = tag(0, 0, h)
    dummy = [segment(t) for t in fields[7 : 7 + 2 * h] + fields]
    for fives in range(5):
        a = [segment(5)] * fives + [segment(1)] * (20 - 5 * fives)
        for rotated in range(3):
            b = [segment(3, i < rotated) for i in range(2)]
            for last in [[segment(3)], [segment(1)] * 3]:
                body = base + a + b + last
                if signal(*concatenate(body + dummy)) == (1, 1, 0):
                    return concatenate(body)
    raise AssertionError("no valid choice at the 29 signal sites")


def promote(u, v):
    d = len(u)
    primes, b, h = sizes(d)
    old = product(u, v)
    q = next(
        p
        for p in primes
        if 10 * sum(len(row) for row in cycles(old) if len(row) % p == 0) < d
    )
    assert b - d - q - 4 * h >= 29
    first = signal_body(
        [(u, v), segment(q)] + [segment(1)] * (b - d - q - 4 * h - 29), h
    )
    given = product(*first)
    m = b + 12 + 8 * h
    assert m % 6 == 0 and b - 4 * h >= m // 2
    for code in range(2**h):
        segs = tag(code, 0, h)[7 : 7 + 2 * h]
        tail = concatenate(map(segment, segs))
        targets = [b - 4 * h + z for z in product(*tail)]
        if all(
            any((x - given[i + b - 4 * h - l]) % l for i, x in enumerate(targets))
            for l in range(q, 1 + m // 2)
            if m % l == 0
        ):
            body = concatenate([first, tail])
            break
    else:
        raise AssertionError("no primitivity code")
    markers = scan(product(*body), h, False)
    i = next(r for r in range(1 << h) if all(r != a for _, a, _ in markers))
    j = i
    for _, _, other in markers:
        j ^= other
    x, y = concatenate([body] + [segment(t) for t in tag(i, j, h)])
    assert len(x) == b + 12 + 8 * h and len(x) % 2 == 0
    assert signal(x, y) == (1, 1, 0)
    return x, y, q


def recover(k, d):
    _, _, h = sizes(d)
    m = len(k)
    markers = scan(product(k, inverse(numerical(m))), h, True)
    j = 0
    for _, _, other in markers:
        j ^= other
    (start,) = [(i + 12 + 8 * h) % m for i, a, _ in markers if a == j]
    origin = [(start + i) % m for i in range(d)]

    def first(x):
        x = k[x]
        while x not in origin:
            x = k[x]
        return origin.index(x)

    return tuple(first(x) for x in origin)


def verify_factors(p, k, u):
    m = len(u)
    a = rows(p, k, u)
    assert all(len(cycles(c)) == 1 for c in (p, k))
    assert prefix(u, inverse(p)) and prefix(u, product(k, inverse(p), inverse(k)))
    types = {}
    for c, expected in zip(a, [(-1, 1), (1, 1), (-1, -1), (1, -1)], strict=True):
        assert (
            tuple(
                (-1) ** (m - len(cycles(tuple(x % m for x in c[start : start + m]))))
                for start in (0, m)
            )
            == expected
        )
    for white in (False, True):
        for i, j in combinations(range(4), 2):
            w = product(inverse(a[i]), a[j]) if white else product(a[i], inverse(a[j]))
            w2 = product(w, w)
            for bank in (0, 1):
                line = tuple(x - bank * m for x in w2[bank * m : (bank + 1) * m])
                assert set(line) == set(range(m))
                types[white, i, j, bank] = (len(cycles(line)), fixed(line))

    passed = []
    for order in permutations(range(4)):
        white = sum(order[i] > order[j] for i, j in combinations(range(4), 2)) % 2
        for bank in (0, 1):

            def test(i, j, other=0, order=order, white=white, bank=bank):
                x, y = sorted([order[i], order[j]])
                return types[white, x, y, bank ^ other]

            if test(0, 1)[0] != 2 or test(2, 3)[0] != 2:
                continue
            if test(0, 3)[0] != m or test(1, 2)[0] != m:
                continue
            if (test(1, 3)[1] - test(0, 2)[1]) % 3 != 1:
                continue
            if (test(0, 1, 1)[1] - test(2, 3, 1)[1]) % 5 != 1:
                continue
            passed.append((order, bank))
    assert passed == [((0, 1, 2, 3), 0)]


def verify_image(k, d, q):
    m = len(k)
    delta = product(k, inverse(numerical(m)))
    assert len(cycles(k)) == 1 and len(cycles(numerical(m))) == 1
    assert all(
        any((delta[i] - delta[i - l]) % l for i in range(m))
        for l in range(2, 1 + m // 2)
        if m % l == 0
    )
    o = lcm(*(len(c) for c in cycles(delta) if len(c) % q))
    moved = sum(len(c) for c in cycles(delta) if o % len(c))
    assert q <= moved and moved * 5 < m
    assert all(4 * r * r - 6 * r - (r - 3) * m < 0 for r in range(4, m // 5 + 1))
    assert all(
        factorial(m - 2) > 2 ** (r - 1) * factorial(r) * factorial(m - 2 * r)
        for r in range(2, m // 2 + 1)
    )


if __name__ == "__main__":
    rng = Random(1831)
    for q in (1, 3, 5, 7, 9, 17):
        verify_action(*segment(q))
    bits = next(h for h in range(5, 20) if sizes(3 * (12 + 8 * h))[2] == h)
    for lengths in [
        [1, 1],
        [5, 7, 3],
        [1, 3, 1, 3, 5],
        [3, 3, 7, 9, 1],
        tag(0, 9, bits) + tag(3, 2, bits) + tag(3, 2, bits),
    ]:
        u, v = concatenate(map(segment, lengths))
        d = len(u)
        old = product(u, v, numerical(d))
        x, y, q = promote(u, v)
        if d > 100:
            assert len(scan(product(u, v), sizes(d)[2], False)) == 3
        k = product(x, y, numerical(len(x)))
        verify_image(k, d, q)
        verify_factors(numerical(len(k)), k, x)
        if d == 2:
            assert k == verify_action(x, y)
        m = len(k)
        for offset in [0, m - 1, rng.randrange(m), d + q]:
            rotation = tuple((i + offset) % m for i in range(m))
            assert recover(product(inverse(rotation), k, rotation), d) == old
    print(
        "Verified small support, full-cycle tests, primitivity, 48 block signatures and inverse with old markers."
    )
