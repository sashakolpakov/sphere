"""Verify the interleaving, its inverse, and duplication of one residue.

Use all ordered noncrossing coefficient pairs in the printed ranges.
Compare cyclic words, including multiplicity, without solving any groups.
"""

from functools import cache
from itertools import permutations, product
from math import comb


def cycles(p):
    seen = set()
    out = []
    for i in range(len(p)):
        if i in seen:
            continue
        row = []
        while i not in seen:
            seen.add(i)
            row.append(i)
            i = p[i]
        assert i == row[0]
        out.append(tuple(row))
    return tuple(out)


def from_cycles(rows):
    p = [-1] * sum(map(len, rows))
    for row in rows:
        for i, j in zip(row, row[1:] + row[:1]):
            p[i] = j
    assert sorted(p) == list(range(len(p)))
    return tuple(p)


def inv(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def mul(p, q, *rest):
    for r in (q, *rest):
        p = tuple(p[i] for i in r)
    return p


def clock(n):
    return tuple((i + 1) % n for i in range(n))


def length(p):
    return len(p) - len(cycles(p))


def prefix(p, q):
    return length(p) + length(mul(inv(p), q)) == length(q)


def split(k, d):
    if d == 1:
        yield (k,)
        return
    for i in range(k + 1):
        for rest in split(k - i, d - 1):
            yield (i,) + rest


@cache
def uniform(d, k):
    if k == 0:
        return ((),)
    out = []
    for gaps in split(k - 1, d):
        for inner in product(*(uniform(d, r) for r in gaps)):
            row, p = [], []
            for part in inner:
                row.append(len(p))
                p.append(-1)
                base = len(p)
                p.extend(base + i for i in part)
            for i, j in zip(row, row[1:] + row[:1]):
                p[i] = j
            assert prefix(tuple(p), clock(d * k))
            out.append(tuple(p))
    assert len(set(out)) == len(out) == comb(d * k, k) // ((d - 1) * k + 1)
    return tuple(out)


def prefixes(q):
    rows = cycles(q)
    for images in product(*(permutations(row) for row in rows)):
        p = [-1] * len(q)
        for row, image in zip(rows, images):
            for i, j in zip(row, image):
                p[i] = j
        if prefix(tuple(p), q):
            yield tuple(p)


def double(p, d):
    di = inv(d)
    return tuple(x for i in range(len(p)) for x in (2 * di[i] + 1, 2 * p[d[i]]))


def halve(t):
    n = len(t)
    assert all(i % 2 != t[i] % 2 for i in range(n))
    p = tuple(t[t[i]] // 2 for i in range(0, n, 2))
    d = tuple(i // 2 for i in inv(t)[1::2])
    assert prefix(p, clock(n // 2))
    assert prefix(d, mul(inv(p), clock(n // 2)))
    assert double(p, d) == t
    return p, d


def lift(lam, d, dp):
    odd = mul(inv(d), lam, dp)
    return tuple(x for i, j in zip(lam, odd) for x in (2 * i, 2 * j + 1))


def registrations(p, pp, all_shifts):
    target, source = cycles(p), cycles(pp)
    for perm in permutations(target):
        choices = [
            range(len(a)) if all_shifts else [(a[0] - b[0]) % len(a)]
            for a, b in zip(source, perm)
        ]
        for phase in product(*choices):
            lam = [-1] * len(p)
            for left, right, j in zip(source, perm, phase):
                for x, y in zip(left, right[j:] + right[:j]):
                    lam[x] = y
            lam = tuple(lam)
            assert mul(lam, pp) == mul(p, lam)
            yield lam


def block_names(p):
    return {i: row[0] for row in cycles(p) for i in row}


def words(lam, s):
    out = []
    for row in cycles(lam):
        w = tuple(s[i] for i in row)
        out.append(min(w[j:] + w[:j] for j in range(len(w))))
    return sorted(out)


def check_character(lam, p, a, *extra):
    s = block_names(p)
    image = {}
    for i, j in enumerate(lam):
        diff = (j - i) % a
        assert image.setdefault(s[j], diff) == diff
    for q in (lam, *extra):
        assert all(sum(image[x] for x in w) % a == 0 for w in words(q, s))
    return any(image.values())


def check_uniform(d, k):
    small, large = uniform(d, k), uniform(2 * d, k)
    coefficients = {(p, u) for p in small for u in prefixes(mul(inv(p), clock(d * k)))}
    assert {halve(t) for t in large} == coefficients
    count = twisted = 0
    for (p, u), (pp, v) in product(coefficients, repeat=2):
        t, tp = double(p, u), double(pp, v)
        named = block_names(p)
        labels = {j: named[i] for i in named for j in (2 * i, 2 * inv(u)[i] + 1)}
        assert all(labels[i] == labels[t[i]] for i in range(len(t)))
        seen = set()
        for lam in registrations(p, pp, True):
            second = mul(lam, v, inv(u))
            check_character(lam, p, d, second)
            lifted = lift(lam, u, v)
            assert mul(lifted, tp) == mul(t, lifted)
            assert words(lifted, labels) == sorted(
                words(lam, named) + words(second, named)
            )
            seen.add(lifted)
            count += 1
        if d * k <= 8:
            for q in registrations(t, tp, True):
                if check_character(q, t, 2):
                    assert q not in seen
                    twisted += 1
                else:
                    assert q == lift(tuple(i // 2 for i in q[::2]), u, v)
                    seen.remove(q)
            assert not seen
    print(
        f"d={d} k={k} coefficients={len(large)} lifts={count} parity failures={twisted}"
    )


def slot(i):
    return 4 * (i // 3) + (0, 2, 3)[i % 3]


def quadruple(p):
    rows = []
    for row in cycles(p):
        j = next(j for j, i in enumerate(row) if i % 3 == 0)
        a, b, c = (slot(i) for i in row[j:] + row[:j])
        rows.append((a, a + 1, b, c))
    t = from_cycles(rows)
    assert prefix(t, clock(len(t)))
    return t


def duplicate(lam):
    out = [-1] * (4 * len(lam) // 3)
    for i, j in enumerate(lam):
        out[slot(i)] = slot(j)
        if i % 3 == 0:
            out[slot(i) + 1] = slot(j) + 1
    return tuple(out)


def triples(k):
    count = 0
    for p, pp in product(uniform(3, k), repeat=2):
        t, tp = quadruple(p), quadruple(pp)
        a, u = halve(t)
        ap, v = halve(tp)
        named = block_names(p)
        labels = {slot(i): named[i] for i in named}
        labels.update({slot(i) + 1: named[i] for i in named if i % 3 == 0})
        seen = set()
        for lam in registrations(p, pp, False):
            assert not check_character(lam, p, 3)
            q = duplicate(lam)
            assert mul(q, tp) == mul(t, q)
            assert not check_character(q, t, 4)
            zero = tuple(j // 3 for j in lam[::3])
            names = {i: named[3 * i] for i in range(k)}
            assert words(q, labels) == sorted(words(lam, named) + words(zero, names))
            h = tuple(j // 2 for j in q[::2])
            assert mul(h, ap) == mul(a, h)
            assert lift(h, u, v) == q
            assert h not in seen
            seen.add(h)
            count += 1
        assert seen == set(registrations(a, ap, False))
    print(f"k={k} triple registrations={count}")


if __name__ == "__main__":
    for d, k_max in ((1, 3), (2, 3), (3, 2), (4, 2)):
        for k in range(1, k_max + 1):
            check_uniform(d, k)
    for k in range(1, 4):
        triples(k)
