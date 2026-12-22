"""Algebra checks for the signed colour representation and its coefficient tests."""

from collections import Counter, defaultdict
from itertools import permutations, product
from math import comb, factorial, prod

from verify_positive_cube_fibres import cert, trans
from verify_residue_complements import cycles, inv, mul


def parts(n, start=1):
    if n == 0:
        yield ()
    for i in range(start, n + 1):
        for tail in parts(n - i, i):
            yield (i,) + tail


def entry(parts, lengths):
    goal = tuple(
        y for m, r in sorted(Counter(lengths).items()) for y in (r, (m - 1) * r)
    )
    values = {(0,) * len(goal): 1}
    for m in parts:
        new = defaultdict(int)
        for v, weight in values.items():
            for i in range(0, len(v), 2):
                for t in range(1, m + 1):
                    if v[i] + t > goal[i] or v[i + 1] + m - t > goal[i + 1]:
                        continue
                    key = v[:i] + (v[i] + t, v[i + 1] + m - t) + v[i + 2 :]
                    new[key] += weight * (-1) ** (t - 1) * comb(m, t)
        values = new
    return values.get(goal, 0)


def triangular(n):
    types = sorted(parts(n), key=lambda a: (len(a), -sum(i * i for i in a)))
    for i, row in enumerate(types):
        assert entry(row, row) == prod(m**t for m, t in Counter(row).items())
        for col in types[i + 1 :]:
            assert not entry(col, row)
    return len(types)


def action(q, v):
    neg = [q[i] for i, x in enumerate(v) if x % 2]
    s = (-1) ** sum(x > y for i, y in enumerate(neg) for x in neg[:i])
    return s, tuple(v[i] for i in inv(q))


def trace(n):
    x, t = [2, 5], [3, 7]
    words = list(product(range(4), repeat=n))
    g = tuple((i + 1) % n for i in range(n))
    for q in permutations(range(n)):
        total = 0
        for v in words:
            sign, w = action(q, v)
            a, u = action(g, w)
            assert (a * sign, u) == action(mul(g, q), v)
            if v == w:
                total += sign * prod(
                    x[k // 2] if not k % 2 else t[k // 2] - x[k // 2] for k in v
                )
        assert total == prod(
            sum(a ** len(r) - (a - b) ** len(r) for a, b in zip(x, t, strict=True))
            for r in cycles(q)
        )
    return factorial(n) * len(words)


def relative():
    C = (6, 4, 5, 2, 3, 1, 0)
    D = (3, 5, 6, 0, 1, 2, 4)
    W = (5, 2, 3, 6, 4, 0, 1)
    V = (2, 3, 6, 4, 0, 1, 5)
    assert trans(C, D)
    assert sum(len(cycles(x)) for x in (C, D, mul(C, D))) == 9
    for v in (W, V):
        assert mul(v, v, C, v) == D and cert(C, v)
    q = mul(inv(W), V)
    assert cycles(q) == (tuple(range(7)),)
    print("degree seven, relative cycle", cycles(q))


if __name__ == "__main__":
    print("triangular matrices", [(n, triangular(n)) for n in range(1, 12)])
    print("signed colour actions", sum(trace(n) for n in range(1, 6)))
    relative()
