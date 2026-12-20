"""Check the one-registration reduction, using right actions."""

from itertools import permutations, product
from random import Random

from verify_alternating_transport_products import connectivity, many
from verify_residue_complements import cycles, inv


def plane(p, q):
    return len(cycles(p)) + len(cycles(q)) + len(cycles(many([p, q]))) == len(
        p
    ) + 2 and connectivity([p, q])


def table(p, q, t, h):
    n = len(p)
    a = tuple(n + j for j in t) + tuple(range(n))
    w = p + tuple(n + j for j in inv(q))
    f = many([inv(w), a, w, inv(a)])
    assert f[:n] == many([inv(p), t, inv(q), inv(t)])
    assert f[n:] == tuple(n + j for j in many([q, p]))
    o = 2 * n
    return a + (o,), w[:h] + (o,) + w[h + 1 :] + (w[h],)


def shorten(a, w):
    (o,) = (i for i, j in enumerate(a) if i == j)
    h = inv(w)[o]
    v = list(w)
    v[h] = w[o]
    ia = inv(a)
    names = {h}
    while True:
        grown = (
            names
            | {v[i] for i in names}
            | {a[a[i]] for i in names}
            | {a[v[ia[i]]] for i in names}
        )
        if grown == names:
            break
        names = grown
    u = sorted(names)
    assert names.isdisjoint(ia[i] for i in u) and 2 * len(u) + 1 == len(w)
    p = tuple(u.index(v[i]) for i in u)
    q = inv(tuple(u.index(a[v[ia[i]]]) for i in u))
    t = tuple(u.index(a[a[i]]) for i in u)
    return u, p, q, t, u.index(h)


def cyclic(row):
    return min(row[j:] + row[:j] for j in range(len(row)))


def words(p, q, t, h):
    letters = {}
    n = len(p)
    for j, c in enumerate(cycles(p), 1):
        letters.update((i, -j) for i in c)
    for j, c in enumerate(cycles(q), len(cycles(p)) + 1):
        letters.update((i + n, j) for i in c)
    letters[2 * n] = letters[h]
    s = [tuple(x for i in c for x in (letters[i + n], letters[i])) for c in cycles(t)]
    s.append((letters[h],))
    d = {i: j for j, c in enumerate(cycles(t), 1) for i in c}
    rows = [tuple(d[i] for i in c) for c in cycles(p) if h not in c]
    rows.extend(tuple(-d[i] for i in c) for c in cycles(q))
    missing = next(tuple(d[i] for i in c) for c in cycles(p) if h in c)
    return letters, s, d, rows, missing


def nonsingular(rows):
    n = len(rows)
    m = [[row.count(i) - row.count(-i) for i in range(1, n + 1)] for row in rows]
    for i in range(n):
        k = next((k for k in range(i, n) if m[k][i]), None)
        if k is None:
            return False
        m[i], m[k] = m[k], m[i]
        for j in range(i + 1, n):
            m[j] = [m[i][i] * x - m[j][i] * y for x, y in zip(m[j], m[i], strict=True)]
    return True


def test_s3(s, d, missing):
    identity = (0, 1, 2)

    def count(rows):
        total = noncommuting = 0
        for xs in product(permutations(identity), repeat=len(d)):
            xs = [*xs]
            if rows is s:
                xs.insert(abs(s[-1][0]) - 1, identity)
            values = [identity, *xs, *map(inv, reversed(xs))]
            if all(many([values[i] for i in row]) == identity for row in rows):
                total += 1
                if rows is d:
                    assert many([values[i] for i in missing]) == identity
                noncommuting += any(
                    many([x, y]) != many([y, x]) for x in xs for y in xs
                )
        return total, noncommuting

    left, right = count(s), count(d)
    if nonsingular(d):
        assert left == right
    return left, right


def check_tree(p, q, t):
    n = len(p)
    stars = p + tuple(n + i for i in q)
    pairing = tuple(n + i for i in t) + inv(t)
    for chosen in product(*cycles(t)):
        ends = set(chosen) | {pairing[i] for i in chosen}
        switched = tuple(pairing[i] if i in ends else i for i in range(2 * n))
        contour = cycles(many([switched, stars]))
        if len(contour) != 1:
            continue
        stack = []
        for i in contour[0]:
            if i in ends:
                continue
            if stack and stack[-1] == pairing[i]:
                stack.pop()
            else:
                stack.append(i)
        assert not stack
        return
    raise AssertionError("No spanning tree with one representative per class")


def check(p, q, t, h, rng, groups=False):
    n = len(p)
    assert plane(p, q) and plane(p, many([t, q, inv(t)]))
    assert len(cycles(p)) + len(cycles(q)) == len(cycles(t)) + 1
    a, w = table(p, q, t, h)
    assert len(cycles(a)) == len(cycles(w))
    assert plane(inv(w), many([a, w, inv(a)]))
    r = tuple(rng.sample(range(2 * n + 1), 2 * n + 1))
    names, pp, qq, tt, hh = shorten(many([inv(r), a, r]), many([inv(r), w, r]))
    g = tuple(names.index(r[i]) for i in range(n))
    assert hh == g[h]
    for before, after in zip((p, q, t), (pp, qq, tt), strict=True):
        assert many([before, g]) == many([g, after])

    labels, s, d, rows, missing = words(p, q, t, h)
    for c in cycles(w):
        assert len({labels[i] for i in c}) == 1
    assert sorted(map(cyclic, s)) == sorted(
        cyclic(tuple(labels[i] for i in c)) for c in cycles(a)
    )
    for c in cycles(a):
        if len(c) > 1:
            assert len({d[i % n] for i in c}) == 1
    read = []
    for c in cycles(w):
        if 2 * n not in c:
            if c[0] < n:
                read.append(tuple(d[i] for i in c))
            else:
                read.append(tuple(-d[i - n] for i in reversed(c)))
    assert sorted(map(cyclic, read)) == sorted(map(cyclic, rows))
    assert nonsingular(s) == nonsingular(rows)
    if nonsingular(s):
        check_tree(p, q, t)
        assert plane(inv(a), many([w, a, inv(w)]))
    if groups:
        return test_s3(s, rows, missing)


def representatives(n, cap=None):
    if not n:
        yield ()
        return
    for m in range(min(cap or n, n), 0, -1):
        for tail in representatives(n - m, m):
            yield tuple((i + 1) % m for i in range(m)) + tuple(i + m for i in tail)


def main():
    rng = Random(98625)
    checks = 0
    for n in range(1, 5):
        perms = list(permutations(range(n)))
        for p in representatives(n):
            for q in perms:
                if not plane(p, q):
                    continue
                for t in perms:
                    if len(cycles(p)) + len(cycles(q)) != len(cycles(t)) + 1:
                        continue
                    if plane(p, many([t, q, inv(t)])):
                        for h in range(n):
                            check(p, q, t, h, rng)
                            checks += 1
    print("Checked doubled rotations, groups of words and recovery:", checks)
    cases = [
        ((4, 1, 3, 2, 5, 0), (2, 3, 1, 5, 0, 4), (2, 0, 3, 1, 4, 5)),
        ((1, 6, 4, 2, 0, 5, 3), (4, 5, 3, 2, 0, 6, 1), (0, 6, 3, 4, 2, 5, 1)),
        ((2, 1, 4, 6, 0, 5, 7, 3), (4, 7, 5, 6, 2, 3, 0, 1), (5, 3, 2, 0, 4, 1, 6, 7)),
        (
            (6, 5, 3, 1, 8, 0, 7, 2, 4),
            (6, 2, 7, 4, 8, 5, 0, 1, 3),
            (7, 2, 5, 3, 4, 1, 8, 0, 6),
        ),
    ]
    expected = [(6, 0), (16, 6), (6, 0), (1, 0)]
    for test, counts in zip(cases, expected, strict=True):
        assert check(*test, 0, rng, True) == (counts, counts)
    print("S3 solutions and noncommuting solutions:", expected)


if __name__ == "__main__":
    main()
