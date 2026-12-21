"""Verify the compressed matching pencil directly over the integers."""

from collections import Counter
from itertools import permutations

from verify_residue_complements import inv
from verify_simultaneous_forest import comp
from verify_three_forests import det, gram


def invol(n):
    def go(a, free):
        if not free:
            yield tuple(a)
            return
        i = min(free)
        for j in sorted(free):
            b = a[:]
            b[i], b[j] = j, i
            yield from go(b, free - {i, j})

    return go(list(range(n)), set(range(n)))


def test(b, z, stats):
    pairs = [(i, j) for i, j in enumerate(b) if i < j]
    y = comp(b, comp(z, comp(b, comp(inv(z), b))))

    def entry(p, e, f):
        i, j = pairs[e]
        k, l = pairs[f]
        return (p[i] == k) - (p[i] == l) - (p[j] == k) + (p[j] == l)

    m = len(pairs)
    r = range(m)
    if not m:
        return

    def pull(p, v):
        return [v[j] for j in p]

    def diff(p, v):
        return [x - y for x, y in zip(v, pull(p, v), strict=True)]

    for src in range(len(z)):
        f = [int(i == src) for i in range(len(z))]
        s = diff(b, f)
        lhs = [x - y for x, y in zip(s, diff(b, pull(z, s)), strict=True)]
        rhs = [
            x + y
            for x, y in zip(
                diff(b, diff(z, f)), pull(z, pull(b, diff(y, f))), strict=True
            )
        ]
        assert lhs == rhs
        assert [rhs[i] for i, _ in pairs] == [
            s[i] - sum(entry(z, a, c) * s[j] for c, (j, _) in enumerate(pairs))
            for a, (i, _) in enumerate(pairs)
        ]
    for d in [[1] * m, [i - 1 for i in r]]:
        matrix = [[(i == j) - entry(z, i, j) * d[j] for j in r] for i in r]
        form = [
            [
                (i == j)
                - entry(z, i, j) * d[j]
                - d[i] * entry(z, j, i)
                + d[i] * d[j] * (2 * (i == j) - entry(y, i, j))
                for j in r
            ]
            for i in r
        ]
        assert gram(matrix) == form and det(matrix) ** 2 == det(form)
        stats["pencils"] += 1
        stats["unimodular"] += abs(det(matrix)) == 1


if __name__ == "__main__":
    stats = Counter()
    for n in range(1, 6):
        for b in invol(n):
            for z in permutations(range(n)):
                test(b, z, stats)
    print(dict(stats))
