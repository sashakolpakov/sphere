"""Check arbitrary nondecreasing endpoints, the order of turns and their compression."""

from collections import defaultdict
from itertools import pairwise
from random import Random

from verify_positive_three_letter_return import cycles, inv, mul, orbits, perm
from verify_relative_power_words import power
from verify_signed_run_compression import Record


def short_test(h, t, a, b):
    n = len(h)
    U = mul(inv(t), h)
    H, T = power(h, a), power(t, b)
    rot = list(range(4 * n))
    for i in range(n):
        src = [j for j in range(n) if H[j] == i]
        dst = [j for j in range(n) if T[j] == i]
        row = (
            [2 * i]
            + [2 * n + 2 * j for j in sorted(src, key=a.__getitem__)]
            + [2 * n + 2 * j + 1 for j in sorted(dst, key=b.__getitem__, reverse=True)]
            + [2 * inv(U)[i] + 1]
        )
        for j, k in zip(row, row[1:] + row[:1], strict=True):
            rot[j] = k
    rot = tuple(rot)
    flip = tuple(i ^ 1 for i in range(4 * n))
    if len(list(orbits(rot, flip))) != 1:
        return False
    good = cycles(mul(rot, flip)) == n + 2
    if all(a[h[i]] == a[i] and b[t[i]] == b[i] for i in range(n)):
        V = mul(H, inv(T))
        assert good == (cycles(U) + cycles(V) + cycles(mul(U, V)) == n + 2)
    return good


def decode(r, n):
    defs = {c[0][0]: [x[0][0], y[0][0]] for x, y, c in r.defs}
    d = {i: [i] for i in range(n)}
    while defs:
        z = next(k for k, (x, y) in defs.items() if x in d and y in d)
        x, y = defs.pop(z)
        d[z] = d[x] + d[y]
    p = [{}, {}]
    lengths = [{}, {}]
    for pair in r.runs:
        for side, row in enumerate(pair):
            v = [j for x in row for j in d[x[0]]]
            for u, w in pairwise(v):
                assert p[side].setdefault(u, w) == w
            lengths[side][v[0]] = len(v) - 1
    for side, row in r.extra:
        x, y = row[0][0][0], row[2][0][0]
        if side:
            x, y = y, x
        assert x not in p[side]
        p[side][x] = y
    return tuple(tuple(z[i] for i in range(n)) for z in p + lengths)


def check(h, t, a, b):
    n = len(h)
    r = Record(n)
    r.runs = [[[], []] for _ in h]
    places = defaultdict(dict)
    holes = defaultdict(list)
    for side, (p, lens) in enumerate(((h, a), (t, b))):
        for i, l in enumerate(lens):
            assert l <= lens[p[i]] + 1
            j = i
            for k in range(l + 1):
                z = r.token(j)
                r.runs[i][side].append(z)
                places[side, j][k] = z
                j = p[j]
        for i in range(n):
            if 1 not in places[side, p[i]]:
                if side:
                    r.spur(1, p[i], i, holes)
                else:
                    r.spur(0, i, p[i], holes)
    pos = {}
    for i in range(n):
        for side in (0, 1):
            v = places[side, i]
            pos[side, i] = [v[j] for j in range(len(v))]
        r.rot[i] = (
            pos[0, i][::-1]
            + holes[i, 0, 0]
            + holes[i, 0, 1]
            + pos[1, i]
            + holes[i, 1, 1]
            + holes[i, 1, 0]
        )
    original = r.verify()
    cost = 0
    for side, (p, lens) in enumerate(((h, a), (t, b))):
        for cycle in orbits(p):
            offset = min(range(len(cycle)), key=lambda j: lens[cycle[j]])
            seq = cycle[offset:] + cycle[:offset]
            cost += lens[seq[0]]
            while seq:
                width = 1 + lens[seq[0]]
                block, seq = seq[:width], seq[width:]
                prefix = pos[side, block[0]]
                for j, i in enumerate(block[1:], 1):
                    later = pos[side, i][j:]
                    assert 1 <= len(later) <= len(prefix)
                    prefix = r.substitute(
                        list(zip(prefix[: len(later)], later, strict=True)), side
                    )
                suffix = pos[side, block[-1]][: len(block) - 1]
                for j in range(len(block) - 2, 0, -1):
                    suffix = r.substitute(
                        list(zip(pos[side, block[j]][:j], suffix[1:], strict=True)),
                        side,
                    )
    final = r.verify()
    assert sum(len(x) + len(y) for x, y in r.runs) <= 6 * n + cost
    assert final <= 18 * n + cost
    assert decode(r, n) == tuple(map(tuple, (h, t, a, b)))
    return original, final


def schedule(p, rng):
    z = [0] * len(p)
    for c in orbits(p):
        k = len(c)
        shift = rng.choice([0, 0, 1, k, 2 * k])
        ends = sorted(rng.randrange(k) for _ in c)
        offset = max(i - j for i, j in enumerate(ends))
        for i, j in enumerate(c):
            z[j] = ends[i] + offset - i + shift
    return z


def main():
    rng = Random(5841)
    seen = 0
    for n in (2, 3, 4, 5, 7, 11, 19):
        for _ in range(160):
            h, t = (tuple(rng.sample(range(n), n)) for _ in range(2))
            a, b = schedule(h, rng), schedule(t, rng)
            if short_test(h, t, a, b):
                seen += any(a[h[i]] != a[i] or b[t[i]] != b[i] for i in range(n))
                check(h, t, a, b)
        h = perm(n, tuple(range(n)))
        t = tuple(range(n))
        for a, b in (
            ([n - 1] * n, [0] * n),
            ([0] * n, [1] * n),
            ([n] * n, [n + 1] * n),
        ):
            assert short_test(h, t, a, b)
            check(h, t, a, b)
    assert seen > 30
    print(
        "Monotone endpoints, short rotation, full substitutions and inverse checked.",
        seen,
        "nonconstant tests.",
    )


if __name__ == "__main__":
    main()
