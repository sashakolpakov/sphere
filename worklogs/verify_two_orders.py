"""Expose independent orders in the commuting rectangle."""

from itertools import permutations
from random import Random

from verify_one_rectangle import example, four, mul


def inv(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def count(p):
    seen = bytearray(len(p))
    out = 0
    for i in range(len(p)):
        if seen[i]:
            continue
        out += 1
        while not seen[i]:
            seen[i] = 1
            i = p[i]
    return out


def ok(p, q):
    seen = {0}
    stack = [0]
    while stack:
        i = stack.pop()
        for j in (p[i], q[i]):
            if j not in seen:
                seen.add(j)
                stack.append(j)
    return (
        len(seen) == len(p)
        and count(p) + count(q) + count(mul(inv(p), q)) == len(p) + 2
    )


def packet(orders):
    size = len(orders)
    d = 4 * size + 40
    r, t = d + 2 * size, d + size
    squares = [[i // d * t + i % d for i in q] for q in example(d)]

    def put(*slots):
        squares.append([u * t + v for u, v in slots])

    for u in range(d, r):
        c = 10 + 2 * (u - d)
        put((u, c), (d - 2, c), (d - 1, c + 1), (d - 2, c + 1))
    for idx, pos in enumerate(orders):
        j = d + 2 * pos
        put((j, d + idx), (j + 1, 4), (j, 5), (j + 1, 5))
    assert len(squares) == r + t - 2
    return four(r, t, squares), tuple(range(d, t))


def read(c, ports):
    ps = set(ports)
    start = ports[0]
    v = start
    letters = []
    while True:
        if v in ps:
            letters.append(ports.index(v))
        v = c[v]
        if v == start:
            return tuple(letters)


def check(orders):
    (s, p, x, y), ports = packet(orders)
    assert all(s[i] == x[i] == i for i in ports)
    assert ok(s, p) and ok(x, inv(y))
    assert read(mul(y, x), ports) == tuple(range(len(orders)))
    expected = inv(orders)
    j = expected.index(0)
    assert read(mul(p, s), ports) == expected[j:] + expected[:j]


def join(k):
    # One external square for each new vertex. Its first slot
    # is at the new vertex and the other three at the centre.
    dims = [3 * k] + [1] * k
    s, p, x, y = [], [], [], []
    ports = []
    for d in dims:
        perms, labels = packet(tuple(range(d)))
        off = len(s)
        for z, w in zip((s, p, x, y), perms, strict=True):
            z.extend(i + off for i in w)
        ports.append([off + i for i in labels])
    for j in range(k):
        a = ports[j + 1][0]
        b, c, d = ports[0][3 * j : 3 * j + 3]
        s[a], s[b], s[c], s[d] = b, a, d, c
        x[a], x[b], x[c], x[d] = c, d, a, b
    assert mul(s, x) == mul(x, s)
    assert mul(y, p) == mul(p, y)
    assert ok(s, p) and ok(x, inv(y)) and ok(x, mul(x, y))


if __name__ == "__main__":
    rng = Random(13)
    for d in range(1, 5):
        for order in permutations(range(d)):
            check(order)
    for d in (6, 8, 10, 20):
        order = list(range(d))
        rng.shuffle(order)
        check(tuple(order))
    for k in range(1, 6):
        join(k)
    print("Verified 37 independent orders and five commuting reinsertion tests.")
