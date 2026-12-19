"""Verify the reduction, integral identity and leaf closure for test I."""

from itertools import combinations
from random import Random

from verify_five_directed_returns import inv, mul, parts, perm, plane, transitive
from verify_nine_k33_returns import cyclic_word
from verify_two_block_five_returns import nullity, relations
from verify_uniform_eight_cycle import inverse as backwards
from verify_universal_slot_lifts import PAIR, advance

# Contract P from layers 1,2 and retain alpha as generator 4.
SMALL = [
    (1,),
    (3, 4),
    (2,),
    (2, -4),
    (1, -4),
    (3,),
    (2, 3),
    (1, 2, -4),
    (3, 1),
]


def reduction(triple):
    a, b, c = triple
    d = len(a)
    one = perm(d)
    small = (a, b, c, one)
    raw = advance([one] * 3), advance([inv(a), inv(c), inv(b)])
    assert transitive(*raw)
    original = relations(raw, PAIR[3])
    reduced = relations(small, SMALL)

    # Index each positive packet arrow by its signed path on the sites.
    paths = [(4,), (), (), (-1, 4), (-4, -3), (-2,)]
    images = {}
    for k, word in enumerate(paths):
        for i in range(d):
            j, path = i, []
            for step in word:
                g = small[abs(step) - 1]
                if step < 0:
                    j = inv(g)[j]
                path.append(((abs(step) - 1) * d + j + 1) * (1 if step > 0 else -1))
                if step > 0:
                    j = g[j]
            assert j == raw[k // 3][(k % 3) * d + i] % d
            label = k * d + i + 1
            images[label] = path
            images[-label] = backwards(path)
    expanded = [cyclic_word(t for i in w for t in images[i]) for w in original]
    assert sorted(expanded) == sorted(cyclic_word(w) for w in reduced)
    defect = nullity(raw, original)
    assert defect == nullity(small, reduced)
    return defect


def free_words(triple):
    # Formal labels in the free group on the unpinned h and f variables.
    a, b, c = triple
    d = len(a)
    h, f = {}, {}
    for t, (g, row) in enumerate(((a, h), (c, f))):
        for j, orbit in enumerate(parts(g)):
            for i in orbit:
                row[i] = [] if not j else [t * d + j]
    z = [h[i] + backwards(f[i]) for i in range(d)]
    delta = [z[i] + backwards(z[inv(b)[i]]) for i in range(d)]
    alpha = [backwards(h[i]) + backwards(delta[i]) + h[i] for i in range(d)]
    labels = [[] for _ in a] + [backwards(f[i]) + f[b[i]] for i in range(d)]
    labels += [[] for _ in a] + alpha

    def substitute(word):
        return cyclic_word(
            t
            for i in word
            for t in (labels[i - 1] if i > 0 else backwards(labels[-i - 1]))
        )

    actual = [substitute(w) for w in relations((a, b, c, perm(d)), SMALL)]
    expected = [cyclic_word(t for i in o for t in delta[i]) for o in parts(a)]
    expected += [
        cyclic_word(t for i in o for t in backwards(z[i]) + backwards(delta[i]) + z[i])
        for o in parts(c)
    ]
    assert sorted(filter(bool, actual)) == sorted(filter(bool, expected))
    for o in parts(b):
        assert not cyclic_word(t for i in reversed(o) for t in delta[i])


def det(matrix):
    a = [row[:] for row in matrix]
    n = len(a)
    if not n:
        return 1
    den = sign = 1
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                q = a[k][k] * a[i][j] - a[i][k] * a[k][j]
                assert q % den == 0
                a[i][j] = q // den
        den = a[k][k]
    return sign * a[-1][-1]


def integral(triple, defect):
    a, b, c = triple
    u = [
        [sign * int(i in o) for i in range(len(a))]
        for g, sign in ((a, 1), (c, -1))
        for o in parts(g)[1:]
    ]
    v = [[int(i in o) for i in range(len(a))] for o in parts(b)]
    matrix = [
        [sum(x[b[i]] * (y[b[i]] - y[i]) for i in range(len(a))) for y in u] for x in u
    ]
    value = det(matrix)
    if len(u + v) == len(a):
        assert value == det(u + v) ** 2
    pivots = {}
    for row in matrix:
        bits = sum((x & 1) << i for i, x in enumerate(row))
        while bits:
            k = bits.bit_length()
            if k not in pivots:
                pivots[k] = bits
                break
            bits ^= pivots[k]
    assert len(matrix) - len(pivots) == defect
    return value


def peeling(triple):
    rows = [set(o) for g in triple for o in parts(g)]
    order = []
    while True:
        i = next((min(o) for o in rows if len(o) == 1), None)
        if i is None:
            return order
        order.append(i)
        for o in rows:
            o.discard(i)


def closure(triple, root, rng):
    d = len(triple[0])
    # Give the three charts unrelated slot names.
    pairs = list(combinations(range(3), 2))
    names = {p: tuple(rng.sample(range(d), d)) for p in pairs}
    charts = {p: {t: mul(names[p], triple[t], inv(names[p])) for t in p} for p in pairs}
    other = {
        (p, t): next(q for q in pairs if q != p and t in q) for p in pairs for t in p
    }
    match = {}

    def align(t, p, i, q, j):
        assert q == other[p, t]
        if (t, p, i) in match:
            assert match[t, p, i] == j
            return
        start, end = i, j
        while True:
            assert (t, q, j) not in match
            match[t, p, i] = j
            match[t, q, j] = i
            i, j = charts[p][t][i], charts[q][t][j]
            if i == start:
                assert j == end
                break

    for t in (0, 1):
        p = pairs[0]
        q = other[p, t]
        align(t, p, names[p][root], q, names[q][root])
    while True:
        old = len(match)
        for p in pairs:
            x, y = p
            t = 3 - x - y
            for i in range(d):
                if (x, p, i) in match and (y, p, i) in match:
                    align(t, other[p, x], match[x, p, i], other[p, y], match[y, p, i])
        if len(match) == old:
            break
    for p in pairs:
        for t in p:
            for i in range(d):
                assert match[t, p, names[p][i]] == names[other[p, t]][i]


def verify(triple, rng):
    for x, y in combinations(triple, 2):
        assert transitive(x, y) and plane(x, inv(y))
    defect = reduction(triple)
    free_words(triple)
    value = integral(triple, defect)
    order = peeling(triple)
    if len(order) == len(triple[0]):
        assert sum(len(parts(g)) for g in triple) >= len(order) + 2
        if sum(len(parts(g)) for g in triple) == len(order) + 2:
            assert value == 1
            closure(triple, order[-1], rng)
    return value


def grow(triple, rng):
    # One new vertex, with a pair of opposite consecutive parallel slots
    # in the remaining chart. All three charts stay connected and plane.
    _, b, c = rng.sample(range(3), 3)
    i = rng.randrange(len(triple[0]))
    d = len(triple[0])
    out = [list(g) + [d] for g in triple]
    for t, j in ((b, i), (c, inv(triple[c])[i])):
        out[t][j], out[t][d] = d, out[t][j]
    return tuple(map(tuple, out))


def main():
    rng = Random(291)
    for _ in range(5):
        triple = (perm(1),) * 3
        for _ in range(20):
            assert verify(triple, rng) == 1
            assert len(peeling(triple)) == len(triple[0])
            triple = grow(triple, rng)

    for d in range(6, 34, 2):
        a = perm(d, *((i, i + 1) for i in range(0, d, 2)))
        b = perm(d, (0, 1, 2), tuple(range(3, d)))
        c = perm(d, *((i, (i + 1) % d) for i in range(1, d, 2)))
        triple = a, b, c
        assert not peeling(triple)
        assert verify(triple, rng) == 1

    cross = (
        perm(4, (0, 1), (2, 3)),
        perm(4, (0, 2), (1, 3)),
        perm(4, (0, 3), (1, 2)),
    )
    assert verify(cross, rng) == 4
    print("Signed returns, free words, determinant, peeling and registration passed.")


if __name__ == "__main__":
    main()
