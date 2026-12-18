"""Exact multiplicity, free substitutions and direct first-return checks."""

import sys
from collections import Counter
from itertools import permutations
from math import comb, gcd, prod
from random import Random


def inv(p):
    a = [0] * len(p)
    for i, u in enumerate(p):
        a[u] = i
    return tuple(a)


def conj(p, b):
    u = inv(p)
    return tuple(u[b[j]] for j in p)


def orbits(*perms):
    s = set(range(len(perms[0])))
    while s:
        r = {s.pop()}
        q = list(r)
        while q:
            j = q.pop()
            for p in perms:
                k = p[j]
                if k in s:
                    s.remove(k)
                    r.add(k)
                    q.append(k)
        yield r


def ct(*p):
    return sum(1 for _ in orbits(*p))


def catalan(d):
    return comb(2 * d, d) // (d + 1)


def weight(b, x):
    return prod(catalan(len(c) // 2) for c in orbits(b, x))


def cycles(p):
    seen = set()
    for i in range(len(p)):
        if i not in seen:
            row = []
            while i not in seen:
                seen.add(i)
                row.append(i)
                i = p[i]
            yield row


def reduce_word(*words):
    stack = []
    for w in words:
        for t in w:
            if stack and t == -stack[-1]:
                stack.pop()
            else:
                stack.append(t)
    return tuple(stack)


def reverse(w):
    return tuple(-v for v in reversed(w))


def test_inverse(p, b, x):
    m = len(p)
    assert {frozenset(c) for c in orbits(b, p)} == {frozenset(c) for c in orbits(b, x)}
    labels = [None] * m
    for row in cycles(p):
        for i in row[:-1]:
            labels[i] = (1 + i,)
        labels[row[-1]] = reverse(tuple(1 + i for i in row[:-1]))
    w = [reduce_word(labels[j], reverse(labels[b[j]])) for j in p]
    t = [None] * m
    for c in orbits(x, b):
        first = min(c)
        q = [first]
        t[first] = ()
        while q:
            i = q.pop()
            for j, a in [(b[i], ()), (x[i], w[i])]:
                v = reduce_word(t[i], a)
                if t[j] is None:
                    t[j] = v
                    q.append(j)
                else:
                    assert t[j] == v
    for i, j in enumerate(p):
        assert reduce_word(reverse(t[i]), t[j]) == labels[j]


def test_forest(m):
    b = tuple((1 - i) % m for i in range(m))
    counts = Counter()
    for p in permutations(range(m)):
        if ct(p) + ct(b) != m + ct(p, b):
            continue
        x = conj(p, b)
        counts[x] += 1
        test_inverse(p, b, x)
    assert len(counts) == prod(range(m, 0, -2))
    assert all(v == weight(b, x) for x, v in counts.items())
    return sum(counts.values())


def bank(b, x, offset):
    signed = [0] * len(x)
    loops = []
    for i, j in enumerate(x):
        if i < j:
            offset += 1
            signed[i], signed[j] = offset, -offset
    for c in orbits(b, x):
        if len(c) % 2:
            continue
        start = i = min(c)
        row = []
        while True:
            row.append(signed[i])
            i = b[x[i]]
            if i == start:
                break
        loops.append(row)
    return signed, loops


def model(a, b, x, y):
    m = len(a)
    left, rows = bank(b, x, 0)
    right, extra = bank(a, y, m // 2)
    r = tuple(b[y[x[j]]] for j in a)
    for cycle in cycles(r):
        rows.append([v for i in cycle for v in (left[a[i]], right[x[a[i]]]) if v])
    return r, rows + extra


def direct(a, b, p, q):
    m = len(a)
    pi, qi = inv(p), inv(q)
    rows = [[1 + j for j in c] for c in cycles(p)]
    rows += [[m + 1 + j for j in c] for c in cycles(q)]
    r = []
    words = []
    for i in range(m):
        u = p[a[i]]
        j = pi[b[u]]
        h = qi[j]
        r.append(b[q[a[h]]])
        words.append([1 + u, -1 - b[u], -1 - m - j, 1 + m + q[a[h]]])
    for cycle in cycles(r):
        rows.append([v for i in cycle for v in words[i]])
    return tuple(r), rows


def beta(n, rows):
    basis = {}
    for word in rows:
        v = 0
        for a in word:
            v ^= 1 << (abs(a) - 1)
        while v:
            i = v.bit_length()
            if i not in basis:
                basis[i] = v
                break
            v ^= basis[i]
    return n - len(basis)


def test_raw(rng, m):
    a = tuple(-i % m for i in range(m))
    b = tuple((1 - i) % m for i in range(m))
    for _ in range(200):
        p, q = (tuple(rng.sample(range(m), m)) for _ in range(2))
        r, native = direct(a, b, p, q)
        betti = beta(2 * m, native)
        if ct(p) + ct(b) != m + ct(p, b) or ct(q) + ct(a) != m + ct(q, a):
            assert betti > 0
            continue
        x, y = conj(p, b), conj(inv(q), a)
        s, short = model(a, b, x, y)
        assert s == r and betti == beta(m - 1, short)
        assert sum(map(len, short)) <= 3 * (m - 1)


def test_identity(m, check_groups):
    a = tuple(-i % m for i in range(m))
    b = tuple((1 - i) % m for i in range(m))
    count = 0
    for r in range(m):
        x = tuple((r - i) % m for i in range(m))
        y = tuple((r + 1 - i) % m for i in range(m))
        ret, rows = model(a, b, x, y)
        assert ret == tuple(range(m))
        assert beta(m - 1, rows) == 0
        if ct(x, b) == ct(y, a) == 1:
            count += weight(b, x) * weight(a, y)
        if check_groups:
            from regina import engine as regina

            group = regina.GroupPresentation(m - 1, [])
            for word in rows:
                rel = regina.GroupExpression()
                for v in word:
                    rel.addTermLast(abs(v) - 1, 1 if v > 0 else -1)
                group.addRelation(rel)
            group.simplify()
            assert group.countGenerators() == 0
    assert count == catalan(m // 2) ** 2 * sum(
        gcd(m, r - 1) == gcd(m, r + 1) == 1 for r in range(m)
    )


if __name__ == "__main__":
    rng = Random(1739)
    print(
        "Free substitutions and Catalan counts", sum(test_forest(m) for m in [3, 5, 7])
    )
    for m in [3, 5, 7, 9]:
        test_raw(rng, m)
    for m in [3, 5, 7, 9, 15, 21, 35]:
        test_identity(m, "--regina" in sys.argv)
    print("Native and reduced ranks agree. Identity returns checked.")
