"""Check the double-star normalization by signed words and inverse markings."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_five_directed_returns import orbits, parts, plane
from verify_uniform_eight_cycle import inv, involutions, mul, perm, transitive


def faces(a, u, v):
    return u, v, mul(u, a), mul(v, a)


def allowed(a, u, v):
    n = len(a)
    d = mul(u, inv(v))
    return mul(a, a) == mul(d, d) == perm(n) and all(
        transitive(g, h) and plane(g, h)
        for g, h in [(a, u), (a, v), (u, v), (mul(u, a), mul(v, a))]
    )


def words(a, u, v, images=None):
    """Freely reduce, preserving every row in order of its least site."""
    back = inv(v)
    image = images or range(len(a))
    z = [1 + image[min(i, j)] for i, j in enumerate(a)]
    result = []
    for row in parts(mul(u, back)):
        w = []
        for i in row:
            for letter in (z[i], -z[back[i]]):
                if w and w[-1] == -letter:
                    w.pop()
                else:
                    w.append(letter)
        result.append(w)
    return result


def cofactor(a, u, v, o):
    """Find a determinant term of the minor of row and column containing o."""
    back = inv(v)
    rows = parts(mul(u, back))
    col = orbits(a)
    assert len(rows) == len(set(col.values()))
    edges = []
    pivots = {}
    for row in rows:
        if o in row:
            continue
        labels = {}
        for i in row:
            for j in (i, back[i]):
                t = col[j]
                if t != col[o]:
                    if t in labels:
                        del labels[t]
                    else:
                        labels[t] = j, i
        edges.append(labels)
        bits = sum(1 << t for t in labels)
        while bits and bits.bit_length() in pivots:
            bits ^= pivots[bits.bit_length()]
        if not bits:
            return None
        pivots[bits.bit_length()] = bits

    owner = {}

    def augment(k, seen):
        for t in edges[k]:
            if t not in seen:
                seen.add(t)
                if t not in owner or augment(owner[t], seen):
                    owner[t] = k
                    return True
        return False

    for k in range(len(edges)):
        assert augment(k, set())
    return [(o, o)] + [edges[k][t] for t, k in owner.items()]


def dummies(a, u, v, o, matched):
    n = len(a)
    back = inv(v)
    d = mul(u, back)
    host = list(range(n))
    assigned = []
    for k, (j, i) in enumerate(matched):
        q = n + len(host)
        r = q + 1
        host.extend([back[j], back[i]])
        x = j if a[j] == j else n + a[j]
        y = i if d[i] == i else n + d[i]
        if k:
            assigned.append((1, n + j, n + i))
        assigned.extend([(3, x, q), (1, q, r), (0, r, y)])
    extra = tuple(range(n, n + len(host)))

    def extend(g):
        h = list(g + extra)
        for p, i in zip(extra, host):
            h[i], h[p] = p, h[i]
        return tuple(h)

    table = a + extra, extend(u), extend(v)
    assert allowed(*table)
    z = [min(i, j) for i, j in enumerate(a)]
    assert words(*table, z + [z[i] for i in host]) == words(a, u, v) + [
        [] for _ in host
    ]
    for pos, g in [(1, a), (2, d)]:
        assert sorted(item[pos] for item in assigned) == sorted(
            [i for i, j in enumerate(g) if i == j] + [i for i in extra if i != n + o]
        )
    return table, assigned


def pair(table, assigned, rng, stats):
    plan = []
    for k, b in enumerate(faces(*table)):
        root = orbits(b)
        sources = set()
        targets = set()
        for kind, x, d in assigned:
            if kind == k:
                assert root[x] == root[d]
                sources.add(x)
                targets.add(d)
        for row in parts(b):
            slots = []
            for i in row:
                if i in sources:
                    slots.append((0, i))
                if b[i] in targets:
                    slots.append((1, b[i]))
                    stats["shared gaps"] += i in sources
            while slots:
                i = rng.choice(
                    [j for j, s in enumerate(slots) if slots[j - 1][0] != s[0]]
                )
                (_, x), (_, d) = sorted((slots[i - 1], slots[i]))
                plan.append((k, x, d))
                slots.pop(i)
                slots.pop(i - 1)
    assert len(plan) == len(assigned)
    rng.shuffle(plan)
    return plan


def split(table, k, x, d, stats):
    a, u, v = table
    b = faces(*table)[k]
    p = len(a)
    old = mul(u, inv(v))
    assert a[x] == x and old[d] == d and orbits(b)[x] == orbits(b)[d]
    stats["cuts"] += 1
    stats["adjacent cuts"] += b[x] == d
    stats["same site"] += x == d
    r = perm(p + 1, (p, x))
    left = perm(p + 1, (p, d))
    one = perm(p + 1)
    h = mul(a + (p,), r)
    s, t = [
        mul(left if k % 2 == j else one, g + (p,), r if k < 2 else one)
        for j, g in enumerate((u, v))
    ]
    assert mul(s, inv(t)) == mul(old + (p,), left)
    assert allowed(h, s, t)
    assert words(h, s, t) == words(*table)
    return h, s, t


def read(table, marks):
    """Use just six symbols per site, even after arbitrary simultaneous renaming."""
    a, u, v = table
    d = mul(u, inv(v))
    n = len(a)
    cuts = [(i, k) for i, k in enumerate(marks) if k >= 0]
    a0 = mul(a, perm(n, *((i, a[i]) for i, k in cuts)))
    right = perm(n, *((i, a[i]) for i, k in cuts if k < 2))
    result = [a0]
    for j, g in enumerate((u, v)):
        left = perm(n, *((i, d[i]) for i, k in cuts if k % 2 == j))
        result.append(mul(left, g, right))
    assert all(g[i] == i for i, _ in cuts for g in result)
    assert all(a0[i] == i for i, k in enumerate(marks) if k == -1)
    originals = [i for i, k in enumerate(marks) if k == -2]
    name = {i: j for j, i in enumerate(originals)}

    def skip(g, i):
        j = g[i]
        while j not in name:
            j = g[j]
        return name[j]

    return tuple(tuple(skip(g, i) for i in originals) for g in result)


def rename(table, order):
    return tuple(mul(inv(order), g, order) for g in table)


def test(original, rng, stats):
    n = len(original[0])
    o = rng.randrange(n)
    matched = cofactor(*original, o)
    if matched is None:
        return
    assert allowed(*original)
    stats["tables"] += 1
    stats["off-site pivots"] += sum(i != j for i, j in matched)
    table, assigned = dummies(*original, o, matched)
    marks = [-2] * n + [-1] * (len(table[0]) - n)
    for kind, x, d in pair(table, assigned, rng, stats):
        table = split(table, kind, x, d, stats)
        marks.append(kind)
    a, u, v = table
    f = sum(i == j for i, j in enumerate(original[0]))
    assert len(a) == 5 * n + 3 * f - 1 <= 8 * n - 1
    for g in (a, mul(u, inv(v))):
        assert [i for i, j in enumerate(g) if i == j] == [n + o]
    assert cofactor(*table, n + o) is not None
    order = tuple(rng.sample(range(len(a)), len(a)))
    inputs = tuple(i for i in order if i < n)
    assert read(rename(table, order), [marks[i] for i in order]) == rename(
        original, inputs
    )


def main():
    rng = Random(519)
    stats = Counter()
    for n in range(1, 6):
        for t in range(n // 2 + 1):
            a = perm(n, *((2 * i, 2 * i + 1) for i in range(t)))
            ds = [perm(n, *p) for p in involutions(list(range(n))) if len(p) == t]
            for u in permutations(range(n)):
                if transitive(a, u) and plane(a, u):
                    for d in ds:
                        v = mul(d, u)
                        if transitive(a, v) and plane(a, v):
                            test((a, u, v), rng, stats)
    # Independently exercise all four choices of the splitting permutation.
    for n in range(1, 5):
        b = perm(n, tuple(range(n)))
        for kind in range(4):
            for x in range(n):
                for d in range(n):
                    table = split((perm(n), b, b), kind, x, d, stats)
                    assert read(table, [-2] * n + [kind]) == (perm(n), b, b)
    assert min(stats.values()) > 0
    print(dict(stats))


if __name__ == "__main__":
    main()
