"""Check both independent prefix transports and the labelled equation."""

from itertools import product
from random import Random

from verify_arbitrary_klein_powers import power, rotation
from verify_five_directed_returns import orbits, parts
from verify_imprimitive_klein_registrations import lift
from verify_klein_fifth_power import read, reduce_word
from verify_uniform_eight_cycle import cycles, inv, inverse, mul, perm, transitive


def prefix(order, rng):
    x = order
    for _ in range(rng.randrange(len(x))):
        block = rng.choice([b for b in parts(x) if len(b) > 1])
        pair = rng.sample(block, 2)
        x = mul(x, perm(len(x), pair))
    return x


def check(params, data, s, u, v, m):
    p, q, r, eps = params
    n = len(s)
    one = perm(n)
    for x in (u, v):
        assert cycles(x) + cycles(mul(inv(x), s)) == n + 1
    assert cycles(u) + cycles(v) + cycles(mul(inv(u), v)) == n + 2 * len(parts(u, v))
    word, names, h, a, z, f, t = data
    k = len(h) // 4
    ah = orbits(mul(h, a))
    assert ah[t] != ah[t + 1]
    hh, aa, zz = ([one] * len(h) for _ in range(3))
    hh[t] = s
    aa[t], aa[t + 1] = u, inv(u)
    zz[f], zz[f + 2] = v, inv(v)
    hh, aa, zz = lift(h, hh), lift(a, aa), lift(z, zz)
    assert transitive(hh, aa) and transitive(hh, zz)
    assert cycles(hh) == cycles(mul(hh, aa)) == cycles(mul(hh, zz)) == k * n + 1
    sub = {1: m, 2: v, 3: inv(u)}
    g = [one]
    for letter in word:
        g.append(mul(g[-1], power(sub[abs(letter)], -1 if letter > 0 else 1)))
    closed = g.pop() == one
    shift = lift(perm(len(h)), [g[names[i]] for i in range(len(h))])
    reg = mul(inv(shift), zz, shift)
    assert mul(hh, shift) == mul(shift, hh)
    assert (mul(aa, reg) == mul(reg, aa)) == closed
    left = [1] * ((p + q) * r + eps)
    qpath = [2] + [1] * r
    upath = [-3] + [1] * r
    right = qpath * q + upath * p
    assert reduce_word(inverse(qpath * q) + left + inverse(upath * p)) == word
    lhs, x = read(left, sub)
    rhs, y = read(right, sub)
    assert (lhs == rhs) == closed
    path = inverse(upath * p)
    # Check the original closure as paths with common initial sheet,
    # keeping open words freely reduced and using all m independent labels.
    out, labels = read(word, sub)
    end, tail = read(path, sub)
    other, other_tail = read(qpath * q, sub)
    for i in range(n):
        assert out[other[i]] == end[lhs[i]]
        assert labels[other[i]] == reduce_word(
            inverse(other_tail[i]) + x[i] + tail[lhs[i]]
        )
        assert reduce_word(y[i] + tail[rhs[i]]) == other_tail[i]
    return closed


def positive_lists(p, q, r, eps):
    assert r == 1 and eps == 1 - p - q
    w = [-1, -2] * q + [3] + [-1, 3] * (p - 1)
    return w, (
        [i for i, a in enumerate(w) if a == -1],
        [len(w), *range(1, 2 * q, 2)],
        [len(w) + 1, *range(len(w) - 1, 2 * q - 1, -2)],
    )


def positive(p, q, s, u, v, w):
    params = (p, q, 1, 1 - p - q)
    word, orders = positive_lists(*params)
    k = len(word) - 1
    n = 4 * k
    a = tuple(i ^ 1 for i in range(n))
    z = tuple(i ^ 2 for i in range(n))
    slots = [[] for _ in range(len(word))]
    refs = []
    start = 0
    for order in orders:
        if order[0] >= len(word):
            refs.append(start)
        for j, i in enumerate(order):
            ports = ([start - 3] if j else []) + ([start] if j + 1 < len(order) else [])
            if i < len(word):
                ends = (i, (i + 1) % len(word))
                src, dst = ends if word[i] > 0 else ends[::-1]
                slots[src].append(ports)
                slots[dst].append([x + 2 for x in reversed(ports)])
            if j + 1 < len(order):
                start += 4
    assert start == n
    f, t = refs
    turns = [x + y for x, y in slots]
    turns[0].extend([t + 2, t, f + 2, f])
    h = perm(n, *turns)
    assert transitive(h, a) and transitive(h, z)
    assert cycles(h) == cycles(mul(h, a)) == cycles(mul(h, z)) == len(word)
    names = {i: j for j, row in enumerate(turns) for i in row}
    data = word, names, h, a, z, f, t
    m = mul(w, inv(u))
    c = mul(inv(u), v)
    d = mul(inv(u), inv(c))
    assert mul(inv(c), inv(d), c) == v
    assert check(params, data, s, u, v, m) == (
        mul(power(w, p), power(mul(c, w), q - 1)) == d
    )
    # The first and last bare factors cancel as words.
    # Here U is letter -3, V is letter 2, so W=M U and C=U^-1 V.
    path = [-3, 1]
    cpath = [2, 3]
    lhs = reduce_word((path + cpath) * (q - 1) + path * p)
    rhs = reduce_word(inverse(cpath) + [3])
    assert read(lhs, {1: m, 2: v, 3: inv(u)})[0] == mul(
        power(w, p), power(mul(c, w), q - 1)
    )
    assert read(rhs, {1: m, 2: v, 3: inv(u)})[0] == d
    assert reduce_word(cpath + lhs + path) == reduce_word(([2, 1]) * q + path * p)
    assert reduce_word(cpath + rhs + path) == [1]


def main():
    rng = Random(288)
    for params in product((2, 3), (2, 3), (1, 2), (-1, 1)):
        p, q, _, eps = params
        data = rotation(*params)
        for n in (4, 9):
            s = perm(n, list(range(n)))
            assert check(params, data, s, s, s, power(s, (p + q) * eps))
            assert check(params, data, s, perm(n), perm(n), perm(n))
            check(
                params,
                data,
                s,
                prefix(s, rng),
                prefix(s, rng),
                tuple(rng.sample(range(n), n)),
            )
        if p == q == 3:
            s = perm(4, (0, 1, 2, 3))
            u, v = perm(4, (0, 1, 2)), perm(4, (0, 2, 3))
            assert transitive(u, v) and cycles(u) + cycles(v) < 5
            assert check(params, data, s, u, v, perm(4))
    for p, q in product((2, 3, 5), (2, 3, 6)):
        s = perm(7, list(range(7)))
        one = perm(7)
        positive(p, q, s, one, one, one)
        positive(
            p, q, s, prefix(s, rng), prefix(s, rng), tuple(rng.sample(range(7), 7))
        )
    print("Independent prefixes, two lift pairs, positive powers and labels verified.")


if __name__ == "__main__":
    main()
