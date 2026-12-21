"""Binary cycle expansion in Z^2 * Z^2, with one lattice word per orbit."""

from random import Random

from verify_cubic_repair_budget import count, parts
from verify_ternary_cubic import cycles, mul


def basis(vectors):
    pivots = {}
    for x in vectors:
        while x and x.bit_length() in pivots:
            x ^= pivots[x.bit_length()]
        if x:
            pivots[x.bit_length()] = x
    return list(pivots.values())


def kernel(columns):
    pivots, preimages = {}, {}
    out = []
    for i, v in enumerate(columns):
        w = 1 << i
        while v and v.bit_length() in pivots:
            h = v.bit_length()
            v ^= pivots[h]
            w ^= preimages[h]
        if v:
            pivots[v.bit_length()] = v
            preimages[v.bit_length()] = w
        else:
            out.append(w)
    return out


def bits(x):
    while x:
        t = x & -x
        yield t.bit_length() - 1
        x ^= t


def at(cols, x):
    v = 0
    for i in bits(x):
        v ^= cols[i]
    return v


def arrow(i, j, n):
    return 1 << (i + n * j)


def returns(f, h):
    n = len(f)
    for j, p in enumerate((f, h)):
        for row in cycles(p):
            yield sum(arrow(i, j, n) for i in row)
    for row in cycles(mul(f, h)):
        yield sum(arrow(i, 1, n) + arrow(h[i], 0, n) for i in row)


def lattice_relations(p, q, j, words):
    n = len(p)
    assert mul(p, q) == mul(q, p)
    for i in range(n):
        yield (
            arrow(i, j, n)
            ^ arrow(q[i], j, n)
            ^ arrow(i, j + 1, n)
            ^ arrow(p[i], j + 1, n)
        )
    for start, u, v in words:
        i = start
        w = 0
        for name, step, k in ((j, p, u), (j + 1, q, v)):
            for _ in range(abs(k)):
                if k < 0:
                    i = step.index(i)
                w ^= arrow(i, name, n)
                if k > 0:
                    i = step[i]
        assert i == start
        yield w


def mixed(x, y):
    a, A, wx = x
    b, B, wy = y
    n = len(a)
    assert len(set(parts(a, A, b, B))) == 1
    f, h = mul(B, a), mul(A, b)
    rels = list(lattice_relations(a, A, 0, wx)) + list(lattice_relations(b, B, 2, wy))
    expanded = [arrow(i, 0, n) ^ arrow(a[i], 3, n) for i in range(n)]
    expanded += [arrow(i, 2, n) ^ arrow(b[i], 1, n) for i in range(n)]
    return f, h, rels, expanded


def measure(x, y):
    f, h, rels, expanded = mixed(x, y)
    n = len(f)
    d = len(set(parts(f, h)))
    twice = n + 2 * d - count(f) - count(h) - count(mul(f, h))
    assert twice >= 0 and twice % 2 == 0
    v = kernel([(1 << i) ^ (1 << p[i]) for p in (f, h) for i in range(n)])
    w = list(returns(f, h))
    assert len(v) == n + d and len(basis(w)) == len(v) - twice
    assert len(basis(rels)) == 2 * n

    def dimension(rows):
        return 3 * n + 1 - len(basis(rels + [at(expanded, r) for r in rows]))

    beta, after = dimension(w), dimension(v)
    k = [u for value in kernel(expanded + rels) if (u := value & ((1 << (2 * n)) - 1))]

    def pairing(s, t):
        z = (s & ((1 << n) - 1)) ^ sum(1 << h[i] for i in bits(s >> n))
        a = t & ((1 << n) - 1)
        change = a ^ sum(1 << f[i] for i in bits(a))
        return (z & change).bit_count() % 2

    k = basis(k)
    assert len(k) == after + d - 1
    assert not any(pairing(i, j) for i in k for j in k)
    assert not any(pairing(i, j) for i in w for j in v)
    assert (
        len(basis(sum(pairing(i, j) << l for l, j in enumerate(v)) for i in v)) == twice
    )
    r = len(basis(w + k)) - len(basis(w))
    assert twice // 2 <= beta - after == twice - r <= twice
    return twice, r, beta, after, d


def bank(n, rng):
    p, q, words = [None] * n, [None] * n, []
    left = list(range(n))
    rng.shuffle(left)
    while left:
        t = rng.randint(1, len(left))
        m = rng.choice([d for d in range(1, t + 1) if t % d == 0])
        k = t // m
        r = rng.randrange(m)
        a = left[-t:]
        del left[-t:]
        for i, z in enumerate(a):
            p[z] = a[i - i % m + (i + 1) % m]
            q[z] = a[i + m] if i + m < t else a[(i - r) % m]
        b, c = rng.choice(((1, 0), (0, 1), (1, 1), (-1, 2), (3, -5)))
        words.append((a[0], m * b + r * c, k * c))
    return tuple(p), tuple(q), words


def main():
    for g in range(1, 10):
        n = 2 * g + 1
        p = tuple(range(1, n)) + (0,)
        e = tuple(range(n))
        for a in range(g + 1):
            keep = [0, 1] * a + [0] * (n - 2 * a)
            x = p, p, [(0, 1, -1)]
            y = e, e, [(i, k, 1 - k) for i, k in enumerate(keep)]
            assert measure(x, y) == (2 * g, a, 2 * g, a, 1)
    rng = Random(3581)
    saw = set()
    for n in (1, 2, 3, 4, 5, 6, 8, 9, 12, 16, 24):
        for _ in range(140):
            x, y = bank(n, rng), bank(n, rng)
            if len(set(parts(*x[:2], *y[:2]))) > 1:
                continue
            twice, r, _beta, _after, d = measure(x, y)
            if twice:
                saw.add("bottom" if 2 * r == twice else "top" if r == 0 else "middle")
            if d > 1:
                saw.add("disconnected")
    print("Binary quotient differences checked:", sorted(saw))
    assert {"bottom", "top", "disconnected"} <= saw


if __name__ == "__main__":
    main()
