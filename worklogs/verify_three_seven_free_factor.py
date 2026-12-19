"""Trace the variable-length flag returns and check the free-product readout."""

from itertools import product
from random import Random

from verify_five_letter_central_quotient import basis, xor_row


def reduced(letters):
    # The final symbol, 0, is the involution; +/-i are free letters.
    out = []
    for letter in letters:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return out


def verify(m, seed):
    rng = Random(seed)
    points = list(product(range(m), (0, 1), (0, 1)))
    ids = {p: i for i, p in enumerate(points)}
    sign = lambda p: (p[1] + p[2]) % 2

    def half(i):
        return (i + m // 2) % m

    def t(p):
        i, s, l = p
        return i, 1 - s, l

    def a(p):
        i, s, l = p
        return i, s, 1 - l

    def e(p):
        i, s, l = p
        return half(i), s, 1 - l

    def v(p):
        i, s, l = p
        return (i + (1 if s else -1)) % m, 1 - s, l

    def cube(p, generators):
        vertices = [p]
        for advance in generators:
            vertices += [advance(z) for z in vertices]
        assert len(set(vertices)) == 8
        return vertices

    def charts(generators):
        unused = set(points)
        out = []
        while unused:
            orbit = cube(min(unused), generators)
            unused.difference_update(orbit)
            out.append(orbit)
        return out

    permutation = {}
    source = charts((t, a, e))
    target = charts((a, e, v))
    rng.shuffle(target)
    for before, after in zip(source, target, strict=True):
        first = rng.choice([z for z in after if sign(z) == sign(before[0])])
        permutation.update(zip(before, cube(first, (a, e, v)), strict=True))
    for p in points:
        assert sign(p) == sign(permutation[p])
        for original, image in ((t, a), (a, e), (e, v)):
            assert permutation[original(p)] == image(permutation[p])

    # Physical ports are (numerical node, lane). Positive b values are read
    # from S to C. The stored orientation lets us compare full signed words.
    match = {}
    letter = {}
    for p, q in permutation.items():
        i, s, l = p
        j, r, h = q
        src = 4 * i + (1, 2)[s], l
        dst = 4 * j + (0, 3)[r], h
        match[src], match[dst] = dst, src
        letter[src], letter[dst] = ids[p] + 1, -ids[p] - 1

    def direction(p):
        return 1 if p[0] % 4 < 2 else -1

    def trace(p):
        at, slot = p, 0
        word = []
        while len(word) <= 4:
            word.append(letter[at])
            q = match[at]
            outgoing = {
                0: direction(q),
                direction(at): 0,
                -direction(at): -direction(q),
            }[slot]
            if outgoing == 0:
                assert q == (p[0], 1 - p[1])
                return word
            at, slot = ((q[0] + outgoing) % (4 * m), q[1]), -outgoing
        raise AssertionError("a return exceeded the specified length")

    raw = []
    for p in points:
        i, s, l = p
        j, r, h = permutation[p]
        f = lambda z: 1 + ids[z]
        short = trace((4 * j + (0, 3)[r], h))
        long = trace((4 * i + (1, 2)[s], l))
        assert short == [-f(p), f(t(p))]
        assert long == [f(p), f(permutation[p]), -f(permutation[a(p)]), -f(a(p))]
        raw.extend((short, long))

    def expand(index):
        i, _, l = points[abs(index) - 1]
        value = [i % (m // 2) + 1]
        if i >= m // 2:
            value = [0, *value, 0]
        if l:
            value.append(0)
        return value if index > 0 else [-x for x in reversed(value)]

    assert all(not reduced(x for i in word for x in expand(i)) for word in raw)
    rows = [xor_row(*(abs(i) - 1 for i in word)) for word in raw]
    assert len(points) - len(basis(rows)) == m // 2 + 1
    # Adding the a-equalities and e-comparisons should leave one binary generator.
    for p in points:
        rows.append(xor_row(ids[p], ids[a(p)]))
        rows.append(
            xor_row(ids[p], ids[permutation[p]], ids[e(p)], ids[permutation[e(p)]])
        )
    assert len(points) - len(basis(rows)) == 1


if __name__ == "__main__":
    for m in (2, 4, 8, 16, 30):
        for seed in (19, 67, 131):
            verify(m, seed)
        print(
            f"{4 * m} numerical sites, three cube registrations; free rank {m // 2} plus C2"
        )
