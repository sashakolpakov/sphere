"""Verify the split modular block image and the free fibre reduction."""

from random import Random

from verify_residue_complements import cycles, inv, mul
from verify_twelve_block_modular_extensions import B0, Y0, Z0

TRIPLES = ((2, 6, 10), (0, 7, 11), (1, 8, 9), (3, 4, 5))


def coordinates():
    data = (
        (Z0, (1, 2, 0, 3), (0, 0, 0, 1), ()),
        (B0, (2, 3, 0, 1), (-1, 0, 1, 0), (0, 3, 5, 11, 8, 10)),
        (Y0, (1, 0, 3, 2), (0, 0, -1, 1), (6, 7)),
    )
    colors = (1, 1, 1, 0)
    for g, theta, s, minus in data:
        sums = []
        for i, block in enumerate(TRIPLES):
            assert all(
                g[x] == TRIPLES[theta[i]][(j + s[i]) % 3] for j, x in enumerate(block)
            )
            sums.append(
                (sum(a in minus for a in block) + colors[i] + colors[theta[i]]) % 2
            )
        assert len(set(sums)) == 1
    q = mul(Y0, Z0)
    assert all(
        q[q[q[x]]] == block[(j + int(i != 0)) % 3]
        for i, block in enumerate(TRIPLES)
        for j, x in enumerate(block)
    )
    mask = []
    for x in range(12):
        y = x
        sign = 0
        for _ in range(9):
            sign ^= Z0[y] in (6, 7)
            y = q[y]
        assert y == x
        if not sign:
            mask.append(x)
    assert mask == [2, 10]


def reduced(w):
    stack = []
    for x in w:
        if stack and stack[-1] == -x:
            stack.pop()
        elif stack and stack[-1] == x:
            stack.pop()
            if x != 1:
                stack.append(-x)
        else:
            stack.append(x)
    return stack


def back(w):
    return [x if x == 1 else -x for x in reversed(w)]


def free_words():
    b, z = [1], [2]
    y = b + z + b + back(z) + b
    a = z + b
    c = back(z) + b + z + b + z
    x = c + a
    s = c + 3 * a + c + 2 * back(a)
    assert reduced(3 * c) == []
    assert reduced(x) == reduced(back(y + z))
    assert reduced(s) == reduced(back(z) + 3 * (y + z) + z)
    d = [i * c + x + i * back(c) for i in range(3)]
    r = [
        d[i] + d[i - 1] + d[(i + 1) % 3] + back(d[i - 1]) + back(d[i]) for i in range(3)
    ]
    assert reduced(r[0] + c) == reduced(s)
    assert reduced(r[0] + r[1] + r[2]) == reduced(3 * s)


def conjugate(a, x):
    return mul(a, x, inv(a))


def images(x):
    return [conjugate(mul(x[i], x[i - 1]), x[(i + 1) % 3]) for i in range(3)]


def recover(p, r):
    x = [None] * 3
    for i in range(3):
        d = conjugate(inv(p), r[i])
        x[(i + 1) % 3] = d
        p = conjugate(d, p)
    return x


def test_recursion(x, rng):
    p = mul(x[0], x[2], x[1])
    r = images(x)
    assert recover(p, r) == x
    v = tuple(rng.sample(range(len(p)), len(p)))
    other = recover(v, r)
    q = mul(other[0], other[2], other[1])
    error = mul(inv(v), q)
    assert (images(other) == r) == all(mul(error, g) == mul(g, error) for g in other)
    if v == q:
        assert images(other) == r


def lift(perm, rng):
    """Independent arbitrary S3 labels on arrows."""
    return tuple(3 * j + x for j in perm for x in rng.sample(range(3), 3))


def chart(b, z, x):
    n = len(x[0])
    c = mul(inv(z), b, z, b, z)
    a = mul(z, b)
    t = mul(c, a)
    y = mul(b, z, b, inv(z), b)
    assert t == inv(mul(y, z))
    r = images(x)
    s = mul(inv(z), mul(y, z), mul(y, z), mul(y, z), z)

    def base(g):
        return tuple(g[2 * n + i] - 2 * n for i in range(n))

    for d in x:
        assert d == base(t)
        t = conjugate(c, t)
    assert base(mul(s, s, s)) == mul(*r)
    assert len(cycles(mul(y, z))) == sum(len(cycles(d)) for d in x) + len(
        cycles(mul(*r))
    )


def unrestricted(x):
    n = len(x[0])
    b = [None] * (12 * n)
    z = [None] * (12 * n)
    for m in range(3):
        a = TRIPLES[0][m]
        w = TRIPLES[2][(m - 1) % 3]
        for i, j in enumerate(x[-m]):
            b[a * n + i] = w * n + j
            b[w * n + j] = a * n + i
    for i, q in enumerate(B0):
        for j in range(n):
            if b[n * i + j] is None:
                b[n * i + j] = q * n + j
            z[n * i + j] = Z0[i] * n + j
    assert all(v // n == B0[i // n] for i, v in enumerate(b))
    chart(tuple(b), tuple(z), x)


def prescribed(f, c):
    n = len(f)
    one = tuple(range(n))
    a = mul(inv(f), c)
    b = [None] * (12 * n)
    z = tuple(n * q + i for q in Z0 for i in range(n))
    for i, p in zip((0, 1, 2, 4, 5, 8), (a, one, c, inv(c), f, f), strict=True):
        for j, h in enumerate(p):
            b[i * n + j] = B0[i] * n + h
            b[B0[i] * n + h] = i * n + j
    x = [one, conjugate(inv(a), c), conjugate(inv(a), inv(f))]
    chart(tuple(b), z, x)


def main():
    coordinates()
    free_words()
    rng = Random(3127)
    for n in range(1, 21):
        for _ in range(8):
            x = [tuple(rng.sample(range(n), n)) for _ in range(3)]
            unrestricted(x)
            prescribed(*x[:2])
            test_recursion(x, rng)
            test_recursion([lift(a, rng) for a in x], rng)
    print(
        "Checked block and sign shifts, free words, 160 unrestricted and 160 prescribed lifts, and the labelled recursion."
    )


if __name__ == "__main__":
    main()
