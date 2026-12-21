"""Check the series/parallel graph, plane tests and two inverse S3 transports."""

from itertools import permutations, product
from random import Random

from verify_ternary_orders import interlace, orders, rank, tree
from verify_transport_folds import inverse, multiply, rows

S3 = tuple(permutations(range(3)))
UNIT = S3[0]


def word(seq):
    w = UNIT
    for a in seq:
        w = multiply(w, a)
    return w


def join(d, x, y):
    a, b = d[x], d[y]
    if a == b:
        return False
    d[:] = [a if v == b else v for v in d]
    return True


def partition(r, *moves):
    d = list(range(r))
    for p in moves:
        for x, y in enumerate(p):
            join(d, x, y)
    return tuple(d)


def equivalent(a, b):
    assert len(set(a)) == len(set(b)) == len(set(zip(a, b, strict=True)))


def graph(shape, bits, pi):
    """Build the network directly from the four terminals at each flip."""
    r = len(pi)
    gap = list(range(2 * r))
    flags = iter(bits)

    def walk(t, a):
        if t is None:
            return a + 1
        flip = next(flags)
        b = walk(t[0], a)
        c = walk(t[1], b)
        d = walk(t[2], c)
        if flip:
            assert join(gap, a, c)
            assert join(gap, b, d)
        return d

    assert walk(shape, 0) == 2 * r - 1
    h = tuple(gap)
    for i, j in enumerate(pi):
        join(gap, 2 * i, 2 * j)
        join(gap, (2 * i - 1) % (2 * r), 2 * j + 1)
    q = tuple(gap)
    t = list(range(2 * r))
    pinned = [i for i in range(r) if join(t, q[2 * i], q[2 * i - 1])]
    assert len(pinned) == len(set(q)) - 1
    return h, q, pinned


def solve(relations, base):
    """Solve y_a z = y_b or y_a = z y_b using the requested side."""
    y = {base: UNIT}
    for _ in range(len(relations) + 1):
        for a, b, z, left in relations:
            if a in y:
                v = multiply(inverse(z), y[a]) if left else multiply(y[a], z)
                assert y.setdefault(b, v) == v
            elif b in y:
                v = multiply(z, y[b]) if left else multiply(y[b], inverse(z))
                y[a] = v
    assert all(a in y and b in y for a, b, _, _ in relations)
    return y


def from_edges(h, pi, z):
    """Integrate normalized z on H, then use the first arrow at each site."""
    links = []
    for i, j in enumerate(pi):
        links += [
            (h[2 * i], h[2 * i - 1], z[i], True),
            (h[2 * j], h[2 * j + 1], z[i], True),
        ]
    vals = solve(links, h[0])
    return tuple(
        multiply(inverse(vals[h[2 * i]]), vals[h[2 * j]]) for i, j in enumerate(pi)
    )


def from_sites(h, pi, x, pinned):
    """Integrate x using both systems and impose the tree normalization."""
    links = []
    for i, j in enumerate(pi):
        links += [
            (h[2 * i], h[2 * j], x[i], False),
            (h[2 * i - 1], h[2 * j + 1], x[i], False),
        ]
    links += [(h[2 * i], h[2 * i - 1], UNIT, False) for i in pinned]
    vals = solve(links, h[0])
    return tuple(
        multiply(vals[h[2 * i]], inverse(vals[h[2 * i - 1]])) for i in range(len(pi))
    )


def series(shape, bits, pi, z):
    flags = iter(bits)
    rev = inverse(pi)
    seq = iter(
        z[rev[d // 2]] if d % 2 else inverse(z[d // 2]) for d in range(1, 2 * len(pi))
    )

    def visit(t):
        if t is None:
            return next(seq)
        flip = next(flags)
        a, b, c = (visit(s) for s in t)
        if flip:
            if a != c or a != inverse(b):
                raise ValueError
            return a
        return word((a, b, c))

    try:
        return visit(shape) == z[0]
    except ValueError:
        return False


def check(shape, bits, pi, exact=False):
    r = len(pi)
    h, q, pinned = graph(shape, bits, pi)
    _, _, _, a, b, pair, letters, _ = orders(shape, bits, pi)
    t = tuple(range(1, r)) + (0,)
    u = inverse(tuple(x // 2 for x in b[::2]))
    v = tuple(x // 2 for x in b[1::2])
    ell = multiply(v, inverse(t))
    assert len(rows(u)) == len(rows(ell)) == r - sum(bits)
    assert len(rows(v)) == len(rows(multiply(u, inverse(t)))) == 1 + sum(bits)
    equivalent(h[::2], partition(r, u))
    equivalent(h[-1:] + h[1:-1:2], partition(r, ell))

    p = (pi, multiply(t, pi), multiply(u, pi), multiply(v, pi))
    equivalent(q[::2], partition(r, p[0], p[2]))
    equivalent(q[-1:] + q[1:-1:2], partition(r, p[1], p[3]))
    cs = [len(rows(x)) for x in p]
    tests = {}
    dep = []
    for i, j in product((0, 1), (2, 3)):
        o = partition(r, p[i], p[j])
        delta = len(rows(multiply(p[j], inverse(p[i]))))
        tests[i, j] = cs[i] + cs[j] + delta == r + 2 * len(set(o))
        for g in set(o):
            dep.append(
                sum(
                    1 << (sum(cs[:k]) + l)
                    for k in (i, j)
                    for l, row in enumerate(rows(p[k]))
                    if o[row[0]] == g
                )
            )
    assert rank(dep) == len(dep) - 1
    assert sum(cs) <= r - 1 + len(dep)
    binary = rank([sum(1 << k for k in row) for x in p for row in rows(x)])
    ka, kb = (interlace(d, pair, letters) for d in (a, b))
    excess = r - len(pinned)
    for node in set(q):
        cut = sum(1 << i for i in range(r) if node in (q[2 * i], q[2 * i - 1]))
        assert all((cut & row).bit_count() % 2 == 0 for row in ka + kb)
    if binary == r:
        assert all(tests.values())
        assert rank(ka) + rank(kb) <= excess
    if excess == 0:
        assert binary == r
    if not exact:
        return None
    assert tests[0, 2] and tests[1, 3]
    direct = set()
    projected = set()
    for x in product(S3, repeat=r):
        if all(word(x[i] for i in row) == UNIT for y in p for row in rows(y)):
            z = from_sites(h, pi, x, pinned)
            assert all(z[i] == UNIT for i in pinned)
            assert series(shape, bits, pi, z)
            direct.add((x, z))
    for zz in product(S3, repeat=excess):
        it = iter(zz)
        z = tuple(UNIT if i in pinned else next(it) for i in range(r))
        if series(shape, bits, pi, z):
            projected.add((from_edges(h, pi, z), z))
    assert direct == projected
    noncomm = any(
        multiply(a, b) != multiply(b, a) for x, _ in direct for a in x for b in x
    )
    print("r, pinned, S3 solutions, noncommuting", r, len(pinned), len(direct), noncomm)
    return noncomm


def main():
    node = (None, None, None)
    check((node, node, None), (0, 0, 0), (0, 1, 2, 3), True)
    assert check((node, node, node), (0, 0, 0, 0), (1, 2, 3, 4, 0), True)
    check((node, node, (None, node, None)), (1, 0, 0, 1, 0), (2, 0, 1, 3, 4, 5), True)
    check(
        ((None, None, (node, None, node)), None, None),
        (1, 1, 0, 1, 0),
        (3, 2, 1, 4, 5, 0),
        True,
    )
    rng = Random(319)
    for r in (4, 7, 13, 23):
        for _ in range(10):
            shape = tree(r - 1, rng)
            bits = [rng.randrange(2) for _ in range(r - 1)]
            check(shape, bits, tuple(rng.sample(range(r), r)))
    print("Gap quotients, cross-pair dependencies and cut spaces verified")


if __name__ == "__main__":
    main()
