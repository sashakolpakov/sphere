"""Check odd-use witnesses, decoding through copies, and the two-use reduction."""

from itertools import combinations, permutations
from random import Random

from verify_simultaneous_forest import orbits, plane, rank, rows
from verify_stopping_h import wheel
from verify_ternary_cubic import inv, mul, perm


def trace(x, p, word):
    seen = []
    n = len(p)
    for k, z in enumerate(word):
        if isinstance(z, tuple):
            x = z[x]
        else:
            r, i = divmod(x, n)
            y = p[i] if z == 1 else inv(p)[i]
            arrow = i if z == 1 else y
            seen.append((k, r, arrow))
            x = n * r + y
    return x, seen


def swaps():
    # A position-dependent shuffle gives a nonempty set of odd rows.
    d, t = 5, 4
    n = d * t
    ring = perm(n, tuple(range(n)))
    j = perm(n, (0, 3))
    word = [1, j, -1, j] * 6 + [ring, -1, inv(ring), ring, 1, inv(ring)]
    # Two transpositions multiply to order 1,2 or 3.
    for p in permutations(range(d)):
        for x in range(n):
            assert trace(x, p, word)[0] == x
    # A second word closes at the reference, but can fail on a swap.
    word = [ring, 1, 1, 1, inv(ring)]
    total = 0
    for p in permutations(range(d)):
        paths = [trace(i, p, word) for i in range(n)]
        if any(i != y for i, (y, _) in enumerate(paths)):
            continue
        witnesses = {}
        for i, (_, steps) in enumerate(paths):
            for x in range(d):
                key = tuple((k, r) for k, r, a in steps if a == x)
                if len(key) % 2:
                    witnesses.setdefault(key, []).append(
                        (x, i, {a for _, _, a in steps})
                    )
        for group in witnesses.values():
            for (x, i, s), (y, j, taken) in combinations(group, 2):
                if x in taken or y in s:
                    continue
                pp = mul(p, perm(d, (x, y)))
                assert trace(i, pp, word)[0] == j
                assert trace(j, pp, word)[0] == i
                total += 1
    assert total > 0
    return total


def decode(start, d, word, steps):
    # Pairing and copy positions are the only data kept from steps.
    pairs = {}
    for k, r, x in steps:
        pairs.setdefault(x, []).append((k, r))
    edges = {}

    def link(i, j, f, g):
        edges.setdefault(i, []).append((j, f))
        edges.setdefault(j, []).append((i, g))

    for k, z in enumerate(word):
        if isinstance(z, tuple):
            link(k, k + 1, z.__getitem__, inv(z).__getitem__)
    for uses in pairs.values():
        assert len(uses) % 2 == 0
        for (i, a), (j, b) in zip(uses[::2], uses[1::2], strict=True):
            for reverse in (False, True):
                x = i + ((word[i] < 0) ^ reverse)
                y = j + ((word[j] < 0) ^ reverse)
                link(
                    x, y, lambda v, c=d * (b - a): v + c, lambda v, c=d * (a - b): v + c
                )
    # Components not meeting the starting endpoint need no reading.
    x, i, prev = start, 0, -1
    while i < len(word):
        opts = [(j, f) for j, f in edges[i] if j != prev]
        assert len(opts) == 1
        j, f = opts[0]
        x, i, prev = f(x), j, i
    return x


def routing():
    rng = Random(217)
    cross = 0
    for d, t in ((2, 3), (4, 2), (5, 6)):
        n = t * d
        for _ in range(80):
            p = tuple(rng.sample(range(d), d))
            word = [
                z
                for _ in range(6)
                for z in (rng.choice((-1, 1)), tuple(rng.sample(range(n), n)))
            ]
            for i in range(n):
                y, steps = trace(i, p, word)
                if any(sum(x == j for _, _, x in steps) % 2 for j in range(d)):
                    continue
                assert decode(i, d, word, steps) == y
                cross += len({r for _, r, _ in steps}) > 1
    assert cross
    return cross


def summands(*maps):
    m = len(maps[0])
    return tuple(i * m + x for i, f in enumerate(maps) for x in f)


def verify_join():
    p, r, q = wheel(3)
    m = len(p)
    u = perm(m, (2, 7, 6, 11, 10, 3))
    v = perm(m, (2, 7, 5, 6, 9, 4, 10, 8, 3))
    id0 = tuple(range(m))
    for d in (2, 3, 4, 5):
        pp = mul(summands(*([p] * d)), perm(m * d, tuple(range(0, m * d, m))))
        rr = mul(summands(*([r] * d)), perm(m * d, tuple(range(0, m * d, m))))
        qq = summands(*([q] * d))
        aa = summands(u, *([id0] * (d - 1)))
        bb = summands(v, *([id0] * (d - 1)))
        seen = set()
        for g in permutations(range(d)):
            t = tuple(m * i + j for i in g for j in range(m))
            a = mul(inv(t), aa, t)
            b = mul(inv(t), bb, t)
            assert mul(a, pp) == mul(pp, a) and mul(b, rr) == mul(rr, b)
            out = mul(a, qq, inv(a))
            assert out == mul(b, qq, inv(b))
            for x, y in combinations((pp, rr, out), 2):
                assert plane(x, y) and len(set(orbits(x, y))) == 1
            mat = rows(pp) + rows(rr) + rows(out)
            assert len(mat) == rank(mat) + 2
            seen.add(out)
        assert len(seen) == d
    return True


if __name__ == "__main__":
    print(
        "Swapped tracks, cross-copy paths, joined tables:",
        swaps(),
        routing(),
        verify_join(),
    )
