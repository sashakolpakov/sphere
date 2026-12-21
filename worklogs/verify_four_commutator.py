"""Verify the four-permutation equation and reconstruct nonabelian solutions."""

from collections import defaultdict
from itertools import permutations, product
from random import Random

from verify_residue_complements import from_cycles
from verify_simultaneous_forest import cycles, inv, orbits, plane
from verify_ternary_cubic import mul
from verify_three_forests import det


def ok(p, q):
    return len(set(orbits(p, q))) == 1 and plane(p, q)


def samples(k):
    g = list(permutations(range(k)))
    left = defaultdict(list)
    right = defaultdict(list)
    for p in g:
        for q in g:
            if ok(p, q):
                for x in g:
                    left[mul(p, inv(x), inv(p), x)].append((p, q, x))
        # right side depends only on pi and Y
        for y in g:
            right[p, mul(inv(y), inv(p), y, p)].append(y)
    for rel, triples in left.items():
        for s, p, x in triples:
            for y in right[p, rel]:
                if ok(x, inv(y)):
                    yield s, p, x, y


def charts(s, p, x, y):
    I = range(len(s))
    a = from_cycles([tuple(range(4 * i, 4 * i + 4)) for i in I])
    c = from_cycles(
        [(4 * i + 1, 4 * s[i]) for i in I] + [(4 * i + 2, 4 * p[i] + 3) for i in I]
    )
    d = from_cycles(
        [(4 * i + 1, 4 * x[i]) for i in I] + [(4 * i + 3, 4 * y[i] + 2) for i in I]
    )
    return a, mul(a, d), c


def native(a, b, c):
    m = len(c) // 2
    r = cycles(a)[1:] + cycles(b)[1:]
    assert len(r) == m
    return [[int(i in t) - int(j in t) for t in r] for i, j in cycles(c)]


def difference(p, q):
    return [
        [int(i == a) - int(i == b) for a, b in zip(p, q, strict=True)]
        for i in range(len(p))
    ]


def matmul(a, b):
    return [
        [sum(u * v for u, v in zip(x, y, strict=True)) for y in zip(*b, strict=True)]
        for x in a
    ]


def plus(a, b):
    return [
        [u + v for u, v in zip(x, y, strict=True)] for x, y in zip(a, b, strict=True)
    ]


def intersection_rank(a, b):
    from fractions import Fraction

    basis = {}
    for s in cycles(a):
        row = [Fraction(len(set(s) & set(t))) for t in cycles(b)]
        for j, w in enumerate(row):
            if w:
                if j not in basis:
                    basis[j] = [v / w for v in row]
                    break
                for i, v in enumerate(basis[j]):
                    row[i] -= w * v
    return len(basis)


def bound(s, p, x, y):
    n = len(s)

    def c(a):
        return len(cycles(a))

    f = mul(s, inv(x), inv(s), x)
    r = c(mul(inv(s), p)) - 1
    h = c(mul(x, y)) - 1
    beta = c(f) + 1
    deficit = 0
    for a, b in ((s, x), (p, y)):
        o = len(set(orbits(a, b)))
        m = intersection_rank(a, b)
        beta -= o
        delta = (n - c(f)) // 2 - m + o
        assert delta >= 0
        deficit += delta
        if not (r + h):
            assert c(a) == c(b) == m
    assert beta >= 0 and beta + deficit <= r + h


def test(s, p, x, y):
    k = len(s)
    e = tuple(range(k))
    a, b, c = charts(s, p, x, y)
    o = mul(s, x, inv(s))
    h = mul(inv(p), y, p)
    v = mul(x, y)
    assert h == mul(y, inv(o), x)
    assert ok(a, b) and ok(a, c) and ok(b, c) == ok(o, v)
    if not ok(o, v):
        return False
    m = plus(
        matmul(difference(inv(s), e), difference(x, mul(inv(o), x))),
        matmul(difference(p, e), difference(h, e)),
    )
    assert all(sum(r) == 0 for r in m) and all(
        sum(col) == 0 for col in zip(*m, strict=True)
    )
    assert abs(det([r[1:] for r in m[1:]])) == abs(det(native(a, b, c)))
    if abs(det(native(a, b, c))) == 1:
        bound(s, p, x, y)
    return True


def reconstruct(s, p, x, y):
    k = len(s)
    I = range(k)
    group = list(permutations(range(3)))
    one = group[0]
    o = mul(s, x, inv(s))
    v = mul(x, y)
    h = mul(inv(p), y, p)
    w1 = inv(s)
    w2 = inv(o)
    # For every tuple on the reduced letters solve the native
    # first-order equations from the pinned vertex independently.
    good = 0
    for tail in product(group, repeat=k - 1):
        u = (one, *tail)
        left = [mul(inv(u[s[i]]), u[i]) for i in I]
        right = [mul(inv(u[p[i]]), u[i]) for i in I]
        z = [mul(left[w1[o[i]]], inv(left[w1[i]])) for i in I]
        predicts = all(z[w2[x[i]]] == mul(inv(right[i]), right[h[i]]) for i in I)
        # Directed edges between actual B letters from the two pair equations.
        b_labels = [None] * (4 * k)
        _, b, c = charts(s, p, x, y)
        edges = [[] for i in b]
        for i in range(len(b)):
            edges[i].append((b[i], one))
            edges[i].append((c[i], mul(inv(u[c[i] // 4]), u[i // 4])))
        b_labels[0] = one
        queue = [0]
        valid = True
        for i in queue:
            for j, factor in edges[i]:
                val = mul(factor, b_labels[i])
                if b_labels[j] is None:
                    b_labels[j] = val
                    queue.append(j)
                else:
                    valid &= val == b_labels[j]
        assert len(queue) == len(b) and predicts == valid
        if valid:
            good += 1
            assert all(
                b_labels[4 * v[i]] == b_labels[4 * i]
                and mul(z[i], b_labels[4 * i]) == b_labels[4 * o[i]]
                for i in I
            )
    return good


if __name__ == "__main__":
    rng = Random(57)
    witnessed = set()
    for k in range(1, 5):
        cases = list(samples(k))
        rng.shuffle(cases)
        budget = 12
        for a in cases[:450]:
            if test(*a) and budget:
                assert reconstruct(*a) > 0
                s, p, x, y = a
                witnessed.add(mul(s, x) == mul(x, s))
                budget -= 1
    assert witnessed == {False, True}
    print(
        "Verified integral cofactors and S3-valued lifts for commuting and noncommuting cases."
    )
